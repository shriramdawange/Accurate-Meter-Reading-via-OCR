# Hackathon Quick Start Guide

## 🚀 Get Running in 5 Minutes

### Option 1: Docker (Recommended for Demo)
```bash
docker-compose up --build
```
Access API at `http://localhost:8000`

### Option 2: Local Python
```bash
pip install -r requirements.txt
python run_local.py
```

## 📸 Testing with Sample Images

### Using cURL
```bash
curl -X POST "http://localhost:8000/ocr/single" \
  -F "file=@your_meter_image.jpg" \
  | python -m json.tool
```

### Using Python
```bash
python test_api.py path/to/meter_image.jpg
```

### Using Browser
Visit `http://localhost:8000/docs` for interactive Swagger UI

## 🎯 Key Features to Demo

1. **Quality Checks**: Shows brightness, blur, glare detection
2. **5 Field Extraction**: Serial, kWh, kVAh, MD kW, Demand kVA
3. **Confidence Scores**: Per-field probability (0-1)
4. **Pass/Fail Logic**: Automatic validation with reasons
5. **Batch Processing**: Handle up to 100 images at once

## 🏆 Scoring Criteria Coverage

### Accuracy
- Regex patterns handle decimal placement
- Multiple pattern fallbacks per field
- Confidence thresholding (>0.7 for pass)

### Quality Correlation
- Per-field confidence from OCR engine
- Image quality flags (blur, brightness, glare)
- Overall quality assessment

### Performance
- Batch API endpoint for throughput
- Efficient preprocessing pipeline
- Temp file cleanup for memory management

## 🔧 Quick Customizations

### Adjust Confidence Threshold
Edit `app/field_extractor.py`:
```python
"status": "pass" if confidence > 0.7  # Change 0.7 to your threshold
```

### Add New Field Patterns
Edit `app/field_extractor.py` patterns dict:
```python
"new_field": [
    r"pattern1",
    r"pattern2"
]
```

### Tune Image Enhancement
Edit `app/preprocessing.py`:
```python
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))  # Adjust values
```

## 📊 Sample Response Walkthrough

```json
{
  "status": "pass",                    // Overall: pass/fail
  "quality_flags": {
    "brightness": 145.2,               // 0-255 scale
    "is_too_dark": false,
    "blur_score": 342.5,               // Higher = sharper
    "is_blurry": false,
    "has_glare": false,
    "overall_quality": "good"          // good/poor
  },
  "fields": {
    "meter_serial": {
      "value": "ABC123456",            // Extracted value
      "confidence": 0.95,              // 0-1 probability
      "status": "pass"                 // pass/fail
    }
    // ... 4 more fields
  },
  "validation": {
    "overall_status": "pass",
    "failed_fields": [],               // List of failed field names
    "reasons": []                      // Human-readable failure reasons
  }
}
```

## 🎤 Presentation Tips

1. **Start with health check**: Show API is running
2. **Demo single image**: Walk through full response
3. **Show quality flags**: Explain how it handles poor images
4. **Demo batch**: Show scalability
5. **Highlight privacy**: No cloud APIs, VPC-ready

## 🐛 Common Issues

### PaddleOCR Download Slow
Models download on first run (~100MB). Pre-download:
```bash
python -c "from paddleocr import PaddleOCR; PaddleOCR(lang='en')"
```

### Port Already in Use
Change port in `docker-compose.yml` or `run_local.py`

### Low Accuracy on Test Images
- Check image quality (blur, lighting)
- Adjust patterns in `field_extractor.py`
- Fine-tune preprocessing parameters

## 🚀 Next Steps for Judges

1. **Model Fine-tuning**: Train on actual meter dataset
2. **QC Dashboard**: Add web UI for batch review
3. **Export Features**: CSV/Excel report generation
4. **Monitoring**: Add Prometheus metrics
5. **Database**: Persist results for audit trail

## 📝 Submission Checklist

- [ ] README.md with clear instructions
- [ ] Working Docker setup
- [ ] Sample test images (if allowed)
- [ ] API documentation (Swagger auto-generated)
- [ ] Performance metrics on benchmark set
- [ ] Privacy compliance statement
- [ ] Architecture diagram (in README)

## 💡 Bonus Points

- Add GPU support flag (already in code, just set `use_gpu=True`)
- Implement result caching for duplicate images
- Add webhook notifications for batch completion
- Create simple HTML QC interface
- Add metrics endpoint for monitoring
