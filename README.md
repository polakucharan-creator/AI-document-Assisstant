# 🤖 AI Document Assistant using RAG, LangChain & FAISS

An AI-powered Document Question Answering System that allows users to upload PDF documents and ask questions in natural language. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from the document and generates accurate responses using the Groq Llama 3.3 LLM.

---

## 🚀 Features

- 📄 Upload PDF documents
- 🔍 Extract text from PDF
- ✂️ Intelligent text chunking
- 🧠 Generate semantic embeddings using Sentence Transformers
- 📚 Store embeddings using FAISS Vector Database
- 🔎 Retrieve relevant document chunks using semantic similarity search
- 🤖 Generate context-aware answers using Groq Llama 3.3
- 💬 Interactive Streamlit Web Interface
- 📑 View retrieved context for transparency

---

## 🛠️ Tech Stack

### Programming Language
- Python

### AI / LLM
- LangChain
- Groq API
- Llama 3.3 70B Versatile

### Embedding Model
- Sentence Transformers
- all-MiniLM-L6-v2

### Vector Database
- FAISS

### Frontend
- Streamlit

### PDF Processing
- PyMuPDF (fitz)

### Other Libraries
- NumPy
- Pickle

---

# 📂 Project Structure

```text
AI_Document_Assistant
│
├── app.py
├── streamlit_app.py
├── config.py
├── requirements.txt
├── README.md
│
├── documents/
│
├── loaders/
│   └── pdf_loader.py
│
├── chunking/
│   └── text_splitter.py
│
├── embeddings/
│   └── embedding_model.py
│
├── retriever/
│   └── retriever.py
│
├── vector_store/
│   ├── faiss_store.py
│   └── chunk_store.py
│
├── chains/
│   └── qa_chain.py
│
├── prompts/
│
└── tests/
```

---

# 🏗️ System Architecture

```text
                  User
                    │
                    ▼
              Upload PDF
                    │
                    ▼
             PDF Text Extraction
                    │
                    ▼
              Text Chunking
                    │
                    ▼
         Sentence Embeddings
                    │
                    ▼
              FAISS Index
                    │
                    ▼
          User asks Question
                    │
                    ▼
          Query Embedding
                    │
                    ▼
      Semantic Similarity Search
                    │
                    ▼
      Retrieve Relevant Chunks
                    │
                    ▼
      Prompt Construction
                    │
                    ▼
       Groq Llama 3.3 LLM
                    │
                    ▼
          AI Generated Answer
```

---

# ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI_Document_Assistant.git

cd AI_Document_Assistant
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure API Key

Create a `.env` file

```text
GROQ_API_KEY=your_groq_api_key
```

---

### Run Application

```bash
streamlit run streamlit_app.py
```

---

# 💻 How It Works

1. Upload a PDF document.
2. The application extracts text using PyMuPDF.
3. The extracted text is split into overlapping chunks.
4. Sentence Transformers generate vector embeddings.
5. Embeddings are stored in a FAISS vector index.
6. The user asks a question.
7. The question is converted into an embedding.
8. FAISS retrieves the most relevant chunks.
9. Retrieved chunks are inserted into a prompt.
10. Groq Llama 3.3 generates the final answer.

---

# 📸 Application Preview

### Upload PDF

- Upload any PDF document.

### Ask Questions

Example:

```
Who is the HR Manager?
```

### AI Answer

```
Priya Nair is the HR Manager.
```

### Retrieved Context

Users can expand the retrieved context to verify how the answer was generated.

---

# 🎯 Future Improvements

- ChatGPT-style conversation history
- Multiple PDF support
- Source page citations
- Sidebar settings
- Adjustable Top-K retrieval
- Multiple LLM support
- Dark/Light mode
- Cloud deployment
- Conversation export
- OCR support for scanned PDFs

---

# 📚 Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Embeddings
- Vector Databases
- FAISS Indexing
- Prompt Engineering
- Context Injection
- Large Language Models (LLMs)
- Streamlit UI Development
- Modular Python Architecture

---

# 👨‍💻 Author

**Polaku Charan**

B.Tech Artificial Intelligence & Machine Learning

Passionate about AI, Machine Learning, Generative AI, RAG Systems, LLM Applications, and Intelligent Automation.

---

# ⭐ If you found this project useful, consider giving it a star on GitHub!