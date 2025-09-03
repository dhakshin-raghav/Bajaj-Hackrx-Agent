import os
import tempfile
import requests
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain.chains import RetrievalQA
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="HackRx Insurance Policy Assistant", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    documents: str  # Remote URL
    questions: list[str]

class LocalQueryRequest(BaseModel):
    document_path: str  # Local file path
    questions: list[str]

def verify_token(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization.replace("Bearer ", "")
    if not token:
        raise HTTPException(status_code=401, detail="Invalid token")
    return token

def load_pdf_from_url(pdf_url: str):
    try:
        response = requests.get(pdf_url)
        response.raise_for_status()
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(response.content)
            temp_path = tmp.name
        loader = PyPDFLoader(temp_path)
        docs = loader.load()
        # Optional: remove the temp file after loading
        # os.remove(temp_path)
        return docs
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error downloading or parsing PDF: {str(e)}")

def build_chain_from_docs(docs):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L3-v2")
    db = FAISS.from_documents(docs, embeddings)
    retriever = db.as_retriever(search_kwargs={"k": 15})
    llm = GoogleGenerativeAI(model="gemini-2.0-flash-lite", api_key=os.getenv("GOOGLE_API_KEY"))
    return RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)

@app.get("/")
async def root():
    return {"message": "HackRx Insurance Policy Assistant API is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is ready to process requests"}

@app.post("/api/v1/hackrx/run")
async def run_query(request: QueryRequest, token: str = Depends(verify_token)):
    docs = load_pdf_from_url(request.documents)
    chain = build_chain_from_docs(docs)
    results = [chain.run(q) for q in request.questions]
    return {"answers": results}

@app.post("/api/v1/hackrx/local")
async def run_local_query(request: LocalQueryRequest):
    loader = PyPDFLoader(request.document_path)
    docs = loader.load()
    chain = build_chain_from_docs(docs)
    results = [chain.run(q) for q in request.questions]
    return {"answers": results}

if __name__ == "__main__":
    import uvicorn
    print("Starting HackRx Insurance Policy Assistant server...")
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
