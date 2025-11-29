# Meter OCR - Smart Meter Reading Extraction

Privacy-preserving OCR system for extracting meter readings from field photographs. Fully deployable in VPC using open-source components.

## Features

- **5 Field Extraction**: Meter Serial, kWh, kVAh, MD kW, Demand kVA
- **Quality Checks**: Brightness, blur, glare detection
- **Image Enhancement**: CLAHE, dewarping, perspective correction
- **Confidence Scoring**: Per-field probability scores
- **Pass/Fail Logic**: Automated validation with reasons
- **VPC-Ready**: No external API calls, fully containerized

## Quick Start

### 1. Build and Run with Docker

```bash
docker-compose up --build
```

API will be available at `http://localhost:8000`

### 2. Test the API

**Single Image:**
```bash
curl -X POST "http://localhost:8000/ocr/single" \
  -F "file=@path/to/meter_image.jpg"
```

**Batch Processing:**
```bash
curl -X POST "http://localhost:8000/ocr/batch" \
  -F "files=@image1.jpg" \
  -F "files=@image2.jpg"
```

### 3. Local Development

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Response Format

```json
{
  "status": "pass",
  "filename": "meter_001.jpg",
  "quality_flags": {
    "brightness": 145.2,
    "is_too_dark": false,
    "blur_score": 342.5,
    "is_blurry": false,
    "has_glare": false,
    "overall_quality": "good"
  },
  "fields": {
    "meter_serial": {
      "value": "ABC123456",
      "confidence": 0.95,
      "status": "pass"
    },
    "kwh": {
      "value": "12345.67",
      "confidence": 0.92,
      "status": "pass"
    },
    "kvah": {
      "value": "11234.56",
      "confidence": 0.89,
      "status": "pass"
    },
    "md_kw": {
      "value": "45.2",
      "confidence": 0.87,
      "status": "pass"
    },
    "demand_kva": {
      "value": "48.5",
      "confidence": 0.91,
      "status": "pass"
    }
  },
  "validation": {
    "overall_status": "pass",
    "failed_fields": [],
    "reasons": []
  }
}
```

## Architecture

```
┌─────────────┐
│   Image     │
└──────┬──────┘
       │
       v
┌─────────────────────┐
│  Preprocessing      │
│  - Quality Check    │
│  - Enhancement      │
│  - Dewarping        │
└──────┬──────────────┘
       │
       v
┌─────────────────────┐
│  PaddleOCR Engine   │
│  - Text Detection   │
│  - Recognition      │
└──────┬──────────────┘
       │
       v
┌─────────────────────┐
│  Field Extraction   │
│  - Pattern Matching │
│  - Confidence Score │
└──────┬──────────────┘
       │
       v
┌─────────────────────┐
│  Validation         │
│  - Pass/Fail Logic  │
└─────────────────────┘
```

## Technology Stack

- **PaddleOCR**: Open-source OCR engine (no cloud dependencies)
- **OpenCV**: Image preprocessing and quality checks
- **FastAPI**: REST API framework
- **Docker**: Containerization for VPC deployment

## Handling Edge Cases

1. **Tilt/Perspective**: Automatic dewarping via contour detection
2. **Low Light**: CLAHE enhancement on LAB color space
3. **Glare**: Brightness normalization and quality flagging
4. **Blur**: Laplacian variance detection with quality warnings
5. **Decimal Points**: Regex patterns preserve decimal placement

## Performance Optimization

- Batch processing support (up to 100 images)
- Efficient memory management with temp file cleanup
- GPU support available (set `use_gpu=True` in ocr_engine.py)

## Deployment Notes

- **VPC Compatible**: No external API calls
- **Privacy-Preserving**: All processing on-premises
- **Scalable**: Can be deployed behind load balancer
- **Monitoring**: Health check endpoint at `/health`

## Next Steps for Production

1. Add database for result persistence
2. Implement authentication/authorization
3. Create QC dashboard UI
4. Add model fine-tuning pipeline with custom meter datasets
5. Implement result export (CSV/Excel)
6. Add logging and monitoring (Prometheus/Grafana)

## License

Open-source (specify your license)
