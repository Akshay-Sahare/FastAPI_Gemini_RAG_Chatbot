# 📄 Chat with Your PDF — FastAPI & Gemini RAG App

A full-stack Retrieval-Augmented Generation (RAG) web application decoupling a FastAPI backend AI engine from a Streamlit user interface to let users query PDF documents in plain language.

---

## 🌐 Live Demo

* **Live Web App (Streamlit):** [https://fastapigeminiragchatbot-wj5wulhhtem9fpkkblsd8z.streamlit.app/](https://fastapigeminiragchatbot-wj5wulhhtem9fpkkblsd8z.streamlit.app/)
* **Backend API (Render):** [https://onrender.com](https://onrender.com)
* **Interactive API Docs (Swagger UI):** [https://onrender.com](https://onrender.com)

---

## ✨ Key Features & Architecture

* **Decoupled Architecture:** FastAPI handles PDF parsing, text chunking, vector embeddings, and LLM calls, while Streamlit powers the client interface.
* **Grounded Responses:** Answers are restricted strictly to uploaded document content to prevent hallucinations.
* **Fast Vector Search:** Utilizes **FAISS** with Google embeddings for rapid similarity retrieval.

---

## 🛠 Tech Stack

* **Backend:** FastAPI, Uvicorn, Pydantic
* **Frontend:** Streamlit
* **AI & Orchestration:** LangChain, Google Gemini (`gemini-3.5-flash-lite`, `gemini-embedding-001`)
* **Vector DB & Parsing:** FAISS (`faiss-cpu`), PyPDF

---

## 📂 Project Structure

```text
FastAPI_Gemini_RAG_Chatbot/
├── backend.py          # FastAPI server (/upload and /ask endpoints)
├── rag_engine.py       # Core RAG pipeline and FAISS indexing
├── frontend.py         # Streamlit chat interface
├── requirements.txt    # Project dependencies
├── .gitignore          # Environment and index exclusions
└── README.md           # Documentation
```

---

## 🚀 Quick Start (Local Setup)

1. **Clone & Setup Environment:**
   ```bash
   git clone https://github.com
   cd FastAPI_Gemini_RAG_Chatbot
   python -m venv venv
   # Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
   pip install -r requirements.txt
   ```
2. **Configure API Key:** Create a `.env` file containing `GOOGLE_API_KEY="your_api_key"`.
3. **Run Servers (2 separate terminals):**
   * Backend: `uvicorn backend:app --reload`
   * Frontend: `streamlit run frontend.py`

   ```
2. **Configure API Key:** Create a `.env` file containing `GOOGLE_API_KEY="your_api_key"`.
3. **Run Servers (2 separate terminals):**
   * Backend: `uvicorn backend:app --reload`
   * Frontend: `streamlit run frontend.py`
