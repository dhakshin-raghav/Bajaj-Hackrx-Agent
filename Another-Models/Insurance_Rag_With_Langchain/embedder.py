from langchain.embeddings import HuggingFaceEmbeddings

def get_embeddings_model():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-MiniLM-L3-v2")
