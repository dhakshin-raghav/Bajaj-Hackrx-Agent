# HackRx Insurance Policy Assistant 💻

A Retrieval-Augmented Generation (RAG) API for answering insurance document and policy queries using Gemini LLM, FAISS-based semantic search, and multimodal document parsing (PDF, images, HTML, OCR).

---

## For Hosting Now We Used Hugging Face : 
    ```bash
    https://rivalcoder-issurance-agent-rag.hf.space/api/v1/hackrx/run
    ```

## Features

- **Upload or link to PDF, images, or HTML docs** for insurance policy retrieval.
- **Semantic search:** Finds the most relevant text chunks per user question using sentence-transformer embeddings and FAISS.
- **LLM-powered QA:** Uses Google's Gemini API for professional, precise, multilingual answers.
- **Batch processing:** Ask multiple questions in a single API call.
- **Multilingual output:** Answers are generated in the language of each specific question.
- **Contextual retrieval:** Supports extractive context from text, images (OCR), and even links within documents.
- **Caching** for parsed docs and embeddings for rapid repeated queries.
- **REST API with FastAPI** and OpenAPI schema support.

---

## Quick Start

### 1. Clone the Repository

```bash
git clone <your-project-repo-url>
cd <project-folder>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root folder and specify your Gemini API key(s):

```env
GOOGLE_API_KEY=your-gemini-key
```
or for multiple keys:

```env
GOOGLE_API_KEYS=key1,key2
```

### 4. Run the API

```bash
python app.py
```
The server will start on `http://0.0.0.0:7860` by default.

---

## API Usage

### Health Check

```http
GET /health
```

### Single or Batch Question Query (Remote PDF/Web URL)

```http
POST /api/v1/hackrx/run
Headers: Authorization: Bearer <YOUR_TOKEN>
Body (JSON):
{
"documents": "<document_url>",
"questions": ["Question1", "Question2"]
}
```

### Local PDF File Query

```http
POST /api/v1/hackrx/local
Body (JSON):
{
"document_path": "/path/to/your/file.pdf",
"questions": ["Question1", "Question2"]
}
```

### Clear Document Cache

```http
DELETE /api/v1/cache/clear?doc_id=<doc_id>&url=<doc_url>&doc_only=false
```

**Response Format**

```json
{
"answers": [
"Answer to question 1",
"Answer to question 2"
]
}
```

---

## Supported Document Types
- PDF (including scanned PDFs via OCR)
- Images (`jpg`, `png`, `bmp`, `gif`, `tiff`, `webp`)
- HTML/Webpages

---

## Configuration
- **Model & caching:** SentenceTransformers for embeddings, FAISS for fast similarity search.
- **LLM:** Google Gemini-2.5 via API.
- **OCR:** pytesseract for image/scanned PDFs.
- **Cache directory:** `.cache/` for models and parsed data.

---

## Example `.env`

```env
GOOGLE_API_KEY=your-google-gemini-key-here
GOOGLE_API_KEYS=your-key1,your-key2
```

---

## Troubleshooting
- For large documents or slow responses, check your API keys and server resources.
- `pytesseract` requires the Tesseract OCR binary installed in your system path.

---

## License
MIT (or specify your preferred license)

---

## Acknowledgements
- FastAPI
- SentenceTransformers
- Google Gemini
- FAISS
- PyMuPDF
- pytesseract

---

**Happy Hacking!**
