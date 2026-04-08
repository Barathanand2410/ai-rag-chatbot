AI RAG Chatbot (Chat with PDF)

An intelligent Retrieval-Augmented Generation (RAG) chatbot that allows users to upload a PDF and ask questions based on its content.

Built using Streamlit, FAISS, Sentence Transformers, and Groq LLM.

🚀 Features
📄 Upload any PDF document
🔍 Extract and split text into chunks
🧠 Generate embeddings using Sentence Transformers
⚡ Fast similarity search with FAISS
💬 Chat interface with memory (Streamlit Chat UI)
🤖 Accurate answers using LLM (Groq - Llama 3)
🛠️ Tech Stack
Frontend/UI: Streamlit
Embeddings: sentence-transformers (all-MiniLM-L6-v2)
Vector DB: FAISS
LLM: Groq (Llama 3.1)
PDF Processing: PyPDF
📂 Project Structure
ai-rag-chatbot/
│── app.py
│── requirements.txt
│── .env
│── .gitignore
│── README.md
⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/Barathanand2410/ai-rag-chatbot.git
cd ai-rag-chatbot
2️⃣ Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
3️⃣ Install dependencies
pip install -r requirements.txt
🔐 Environment Variables

Create a .env file in the root directory:

GROQ_API_KEY=your_api_key_here

⚠️ Never commit this file to GitHub.

▶️ Run the App
streamlit run app.py
💡 How it Works
Upload PDF
Text is extracted and split into chunks
Each chunk is converted into embeddings
FAISS stores embeddings for fast retrieval
User query → converted to embedding
Top relevant chunks are retrieved
LLM generates answer based on context
🧠 Example Use Cases
📚 Study material Q&A
📄 Resume analysis
📊 Research paper summarization
🏢 Company document assistant
⚠️ Notes
Large PDFs may take time to process
Ensure API key is valid
Uses CPU by default (can upgrade to GPU)
📌 Future Improvements
Multi-PDF support
Persistent vector database
Chat history memory with context
UI improvements
Deployment (Streamlit Cloud / AWS)
🙌 Acknowledgements
Hugging Face Transformers
Sentence Transformers
FAISS
Groq API
👨‍💻 Author

Barath
AI Developer | LLM Enthusiast

⭐ Support

If you like this project, give it a ⭐ on GitHub!
