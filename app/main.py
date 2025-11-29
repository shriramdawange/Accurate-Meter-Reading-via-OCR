from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import List
import shutil
import os
from pathlib import Path
from .ocr_engine import MeterOCREngine

app = FastAPI(
    title="Meter OCR API",
    description="Privacy-preserving OCR for smart meter reading extraction",
    version="1.0.0"
)

# Mount static files
static_dir = Path(__file__).parent.parent / "static"
static_dir.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Initialize OCR engine
ocr_engine = MeterOCREngine()

# Create temp directory
TEMP_DIR = Path("temp_uploads")
TEMP_DIR.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the web UI"""
    html_file = Path(__file__).parent.parent / "static" / "index.html"
    if html_file.exists():
        return html_file.read_text(encoding='utf-8')
    return """
    <html>
        <body>
            <h1>Meter OCR API</h1>
            <p>API is running. Visit <a href="/docs">/docs</a> for API documentation.</p>
        </body>
    </html>
    """

@app.get("/api")
def api_info():
    return {
        "message": "Meter OCR API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "single": "/ocr/single",
            "batch": "/ocr/batch"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "ocr_engine": "ready"}

@app.post("/ocr/single")
async def process_single_image(file: UploadFile = File(...)):
    """Process a single meter image"""
    if not file.content_type.startswith("image/"):
        raise HTTPException(400, "File must be an image")
    
    # Save uploaded file
    temp_path = TEMP_DIR / file.filename
    try:
        with temp_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Process
        result = ocr_engine.process_image(str(temp_path))
        result["filename"] = file.filename
        
        return JSONResponse(content=result)
    
    finally:
        # Cleanup
        if temp_path.exists():
            temp_path.unlink()

@app.post("/ocr/batch")
async def process_batch_images(files: List[UploadFile] = File(...)):
    """Process multiple meter images"""
    if len(files) > 100:
        raise HTTPException(400, "Maximum 100 images per batch")
    
    temp_paths = []
    try:
        # Save all files
        for file in files:
            if not file.content_type.startswith("image/"):
                continue
            temp_path = TEMP_DIR / file.filename
            with temp_path.open("wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            temp_paths.append(str(temp_path))
        
        # Process batch
        results = ocr_engine.process_batch(temp_paths)
        
        # Add filenames
        for i, result in enumerate(results):
            result["filename"] = files[i].filename
        
        return JSONResponse(content={"results": results, "total": len(results)})
    
    finally:
        # Cleanup
        for path in temp_paths:
            if os.path.exists(path):
                os.unlink(path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
