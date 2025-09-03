from langchain.document_loaders import PyPDFLoader

def load_pdf_from_url(url):
    loader = PyPDFLoader(url)
    return loader.load()

def load_pdf_from_file(file_path):
    loader = PyPDFLoader(file_path)
    return loader.load()
