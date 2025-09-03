# Local Document Endpoint Documentation

## New Endpoint: `/api/v1/hackrx/local`

This endpoint allows you to process local PDF documents and ask questions about them.

### Endpoint Details
- **URL**: `POST /api/v1/hackrx/local`
- **Authentication**: None required
- **Content-Type**: `application/json`

### Request Body
```json
{
    "document_path": "path/to/your/document.pdf",
    "questions": [
        "What is the policy coverage amount?",
        "What are the exclusions mentioned in the policy?",
        "What is the premium amount?"
    ]
}
```

### Parameters
- `document_path` (string): Path to the local PDF file
- `questions` (array): List of questions to ask about the document

### Response
```json
{
    "answers": [
        "Answer to question 1",
        "Answer to question 2",
        "Answer to question 3"
    ]
}
```

### Example Usage

#### PowerShell
```powershell
$requestBody = @{
    document_path = "./sample_document.pdf"
    questions = @(
        "What is the policy coverage amount?",
        "What are the exclusions mentioned in the policy?"
    )
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/hackrx/local" -Method POST -Body $requestBody -ContentType "application/json"
```

#### Python
```python
import requests

payload = {
    "document_path": "./sample_document.pdf",
    "questions": [
        "What is the policy coverage amount?",
        "What are the exclusions mentioned in the policy?"
    ]
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post("http://localhost:8000/api/v1/hackrx/local", json=payload, headers=headers)
result = response.json()
```

### Testing
- Use `test_local.ps1` for PowerShell testing
- Use `test_local.py` for Python testing

### Notes
- The PDF file must be accessible from the server
- The endpoint uses the same processing pipeline as the URL-based endpoint
- All questions are processed in a single batch for efficiency
- If information is not found in the document, "Not Found" will be returned for that question
- No authentication token is required for this endpoint 