$headers = @{
    "Content-Type" = "application/json"
    "Accept" = "application/json"
    "Authorization" = "Bearer 15b857141658237cb4cd68e49b0398313e1d34af1ca36cada22c8000f2f96f97"
}

$body = @{
    documents = "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D"
    questions = @(
        "What is the grace period for premium payment under the National Parivar Mediclaim Plus Policy?",
        "What is the waiting period for pre-existing diseases (PED) to be covered?",
        "Does this policy cover maternity expenses, and what are the conditions?",
        "What is the waiting period for cataract surgery?",
        "Are the medical expenses for an organ donor covered under this policy?",
        "What is the No Claim Discount (NCD) offered in this policy?",
        "Is there a benefit for preventive health check-ups?",
        "How does the policy define a 'Hospital'?",
        "What is the extent of coverage for AYUSH treatments?",
        "Are there any sub-limits on room rent and ICU charges for Plan A?"
    )
} | ConvertTo-Json -Depth 10

Write-Host "Sending request to API..." -ForegroundColor Green

# Start timing
$startTime = Get-Date
Write-Host "Start time: $startTime" -ForegroundColor Cyan

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/v1/hackrx/run" -Method POST -Headers $headers -Body $body

# End timing
$endTime = Get-Date
$duration = $endTime - $startTime
$durationSeconds = $duration.TotalSeconds

Write-Host "End time: $endTime" -ForegroundColor Cyan
Write-Host "Total response time: $($durationSeconds.ToString('F2')) seconds" -ForegroundColor Yellow

Write-Host "`n=== API RESPONSE ===" -ForegroundColor Yellow
Write-Host "Total answers: $($response.answers.Count)" -ForegroundColor Cyan

for ($i = 0; $i -lt $response.answers.Count; $i++) {
    Write-Host "`n--- Question $($i + 1) ---" -ForegroundColor Magenta
    Write-Host "Q: $($body.questions[$i])" -ForegroundColor White
    Write-Host "A: $($response.answers[$i])" -ForegroundColor Green
    Write-Host "---" -ForegroundColor Magenta
}

# Also save to file for easier reading
$response | ConvertTo-Json -Depth 10 | Out-File -FilePath "api_response.json" -Encoding UTF8
Write-Host "`nFull response saved to api_response.json" -ForegroundColor Yellow 