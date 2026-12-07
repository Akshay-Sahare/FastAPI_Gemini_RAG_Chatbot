import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from rag_engine import process_and_save_pdf, ask_from_pdf

app = FastAPI(title="Gemini RAG API")

class QueryRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"status": "FastAPI RAG Server is running!"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
        
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        message = process_and_save_pdf(temp_path)
        return {"message": message}
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.post("/ask")
async def ask_question(request: QueryRequest):
    answer = ask_from_pdf(request.question)
    return {"answer": answer}
