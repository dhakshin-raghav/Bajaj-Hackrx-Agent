# HackRx Insurance Policy Assistant

A FastAPI application that processes PDF documents and answers questions using AI.

## Features

- PDF document parsing and text extraction
- Vector-based document search using FAISS
- AI-powered question answering using Google Gemini
- RESTful API endpoints for document processing

## API Endpoints

- `GET /` - Health check
- `GET /health` - API status
- `POST /api/v1/hackrx/run` - Process PDF from URL and answer questions
- `POST /api/v1/hackrx/local` - Process local PDF file and answer questions

## Deployment on Render

This application is configured for deployment on Render. The following files are included:

- `render.yaml` - Render service configuration
- `runtime.txt` - Python version specification
- `Procfile` - Process definition for Render

### Deployment Steps

1. Push your code to a Git repository (GitHub, GitLab, etc.)
2. Connect your repository to Render
3. Render will automatically detect the configuration and deploy your application
4. The application will be available at the provided Render URL

### Environment Variables

Make sure to set the following environment variables in your Render dashboard:

- `GOOGLE_API_KEY` - Your Google Gemini API key

### Local Development

To run the application locally:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000` 