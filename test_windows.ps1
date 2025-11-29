# Windows PowerShell test script for Meter OCR API

Write-Host "Testing Meter OCR API..." -ForegroundColor Green

# Test 1: Health Check
Write-Host "`n1. Testing Health Endpoint..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/health" -Method Get
    Write-Host "✓ Health Check Passed" -ForegroundColor Green
    $response | ConvertTo-Json
} catch {
    Write-Host "✗ Health Check Failed: $_" -ForegroundColor Red
    exit 1
}

# Test 2: Root Endpoint
Write-Host "`n2. Testing Root Endpoint..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/" -Method Get
    Write-Host "✓ Root Endpoint Passed" -ForegroundColor Green
    $response | ConvertTo-Json
} catch {
    Write-Host "✗ Root Endpoint Failed: $_" -ForegroundColor Red
}

# Test 3: Single Image Upload (if image provided)
if ($args.Count -gt 0) {
    $imagePath = $args[0]
    if (Test-Path $imagePath) {
        Write-Host "`n3. Testing Single Image Upload..." -ForegroundColor Yellow
        try {
            $form = @{
                file = Get-Item -Path $imagePath
            }
            $response = Invoke-RestMethod -Uri "http://localhost:8000/ocr/single" -Method Post -Form $form
            Write-Host "✓ Image Processing Passed" -ForegroundColor Green
            $response | ConvertTo-Json -Depth 10
        } catch {
            Write-Host "✗ Image Processing Failed: $_" -ForegroundColor Red
        }
    } else {
        Write-Host "Image file not found: $imagePath" -ForegroundColor Red
    }
} else {
    Write-Host "`n3. Skipping image test (no image provided)" -ForegroundColor Gray
    Write-Host "   Usage: .\test_windows.ps1 path\to\image.jpg" -ForegroundColor Gray
}

Write-Host "`nAPI is running at http://localhost:8000" -ForegroundColor Cyan
Write-Host "Interactive docs at http://localhost:8000/docs" -ForegroundColor Cyan
