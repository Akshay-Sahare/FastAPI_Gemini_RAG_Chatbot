import streamlit as st
import requests

# Local FastAPI server URL
API_URL = "https://fastapi-gemini-rag-chatbot.onrender.com"



st.set_page_config(page_title="FastAPI + Gemini RAG", page_icon="📄")
st.title("📄 Chat with Your PDF")
st.caption("Powered by FastAPI, LangChain, FAISS & Google Gemini")

# Sidebar for PDF Upload
with st.sidebar:
    st.header("Upload Document")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    if uploaded_file and st.button("Process PDF", use_container_width=True):
        with st.spinner("Processing and indexing PDF..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            res = requests.post(f"{API_URL}/upload", files=files)
            if res.status_code == 200:
                st.success(res.json()["message"])
            else:
                st.error("Failed to process the PDF.")

# Main Chat Interface
user_question = st.chat_input("Ask a question about your PDF...")

if user_question:
    with st.chat_message("user"):
        st.write(user_question)
        
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            res = requests.post(f"{API_URL}/ask", json={"question": user_question})
            if res.status_code == 200:
                st.write(res.json()["answer"])
            else:
                st.error("Could not connect to the backend server.")
