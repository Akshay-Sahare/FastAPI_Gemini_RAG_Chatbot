import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

DB_PATH = "faiss_index"

def process_and_save_pdf(file_path: str):
    # 1. Load PDF and split into chunks
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)
    
    # 2. Generate Gemini Embeddings and save locally in FAISS
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = FAISS.from_documents(chunks, embeddings)
    vector_store.save_local(DB_PATH)
    return "PDF processed and indexed successfully!"

def ask_from_pdf(question: str):
    if not os.path.exists(DB_PATH):
        return "Please upload and process a PDF document first."
        
    # 1. Load the saved FAISS vector store
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # 2. Retrieve relevant chunks and combine context
    relevant_docs = retriever.invoke(question)
    context_text = "\n\n".join([doc.page_content for doc in relevant_docs])
    
    # 3. Generate grounded answer using Gemini
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)
    prompt = ChatPromptTemplate.from_template("""
    Answer the question accurately based strictly on the provided context. If the answer is not present in the context, state 'I could not find the answer in the provided document.'
    
    Context: {context}
    
    Question: {input}
    """)
    
    

    chain = prompt | llm
    response = chain.invoke({"context": context_text, "input": question})
    
    # Extract clean text if response.content returns a list
    if isinstance(response.content, list):
        return "".join(block["text"] for block in response.content if block.get("type") == "text")
    return response.content

