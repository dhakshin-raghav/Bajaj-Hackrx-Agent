from langchain.vectorstores import FAISS

def build_retriever(documents, embeddings):
    db = FAISS.from_documents(documents, embeddings)
    return db.as_retriever(search_kwargs={"k": 15})
