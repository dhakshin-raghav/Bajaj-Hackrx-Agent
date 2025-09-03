# Test script for local document endpoint
# Make sure you have a PDF file in the same directory or provide the full path

$apiUrl = "http://localhost:8000/api/v1/hackrx/local"

# Example request body
$requestBody = @{
    document_path = "./sample_document.pdf"  # Replace with your PDF file path
    questions = @(
        "What is the policy coverage amount?",
        "What are the exclusions mentioned in the policy?",
        "What is the premium amount?"
    )
} | ConvertTo-Json

# Make the API call
try {
    $response = Invoke-RestMethod -Uri $apiUrl -Method POST -Body $requestBody -ContentType "application/json"
    
    Write-Host "Response:"
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "Error: $($_.Exception.Message)"
    if ($_.Exception.Response) {
        $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
        $responseBody = $reader.ReadToEnd()
        Write-Host "Response body: $responseBody"
    }
} 