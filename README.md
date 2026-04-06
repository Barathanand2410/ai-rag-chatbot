AI RAG Chatbot (Chat with PDF)
Overview

This project is a Retrieval-Augmented Generation (RAG) based chatbot that allows users to upload a PDF and ask questions based on its content.

Features
Upload and process PDF documents
Automatic text extraction and chunking
Semantic search using embeddings
Fast retrieval using FAISS vector database
Context-aware answers using LLM
Tech Stack
Python
Streamlit
Sentence Transformers
FAISS
Groq API
How It Works
PDF is uploaded and converted to text
Text is split into chunks
Chunks are converted into embeddings
Stored in FAISS vector database
User query is embedded and matched
Relevant chunks are sent to LLM
LLM generates final answer
Run Locally
pip install -r requirements.txt
streamlit run app.py
Use Case

This system can be used for:

Document-based Q&A systems
Company knowledge assistants
Resume analyzers
Customer support bots
