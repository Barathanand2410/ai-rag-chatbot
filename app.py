import streamlit as st
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from groq import Groq

# Initialize
st.title("RAG Chatbot (Chat with PDF)")
client = Groq(api_key="YOUR_API_KEY")

model = SentenceTransformer("all-MiniLM-L6-v2")

def split_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    chunks = split_text(text)

    # Embeddings
    embeddings = model.encode(chunks)

    # FAISS
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

    st.success("Document processed successfully")

    # User question
    query = st.text_input("Ask a question from the document:")

    if query:
        query_embedding = model.encode([query])

        # Search
        k = 3
        distances, indices = index.search(np.array(query_embedding), k)

        relevant_chunks = [chunks[i] for i in indices[0]]

        context = "\n".join(relevant_chunks)

        prompt = f"""
        Answer the question based only on the context below.

        Context:
        {context}

        Question:
        {query}
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        answer = response.choices[0].message.content

        st.subheader("Answer:")
        st.write(answer)