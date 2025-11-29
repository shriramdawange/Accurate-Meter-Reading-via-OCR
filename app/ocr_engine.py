from paddleocr import PaddleOCR
import cv2
import numpy as np
from typing import Dict, List
from .preprocessing import ImagePreprocessor
from .field_extractor import MeterFieldExtractor

class MeterOCREngine:
    """Core OCR engine for meter reading"""
    
    def __init__(self):
        # Initialize PaddleOCR (English model)
        # Using minimal parameters for compatibility with PaddleOCR 3.x
        self.ocr = PaddleOCR(lang='en')
        self.preprocessor = ImagePreprocessor()
        self.extractor = MeterFieldExtractor()
    
    def process_image(self, image_path: str) -> Dict:
        """Process a single meter image and extract fields"""
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            return {
                "status": "error",
                "message": "Failed to load image",
                "fields": {}
            }
        
        # Preprocess
        processed_image, quality_flags = self.preprocessor.process(image)
        
        # Run OCR - PaddleOCR expects image path or numpy array
        ocr_results = self.ocr.ocr(image_path)
        
        if not ocr_results or not ocr_results[0]:
            return {
                "status": "fail",
                "message": "No text detected",
                "quality_flags": quality_flags,
                "fields": {}
            }
        
        # Extract fields
        fields = self.extractor.extract_fields(ocr_results[0])
        
        # Validate
        validation = self.extractor.validate_fields(fields)
        
        return {
            "status": validation["overall_status"],
            "quality_flags": quality_flags,
            "fields": fields,
            "validation": validation,
            "raw_ocr_count": len(ocr_results[0])
        }
    
    def process_batch(self, image_paths: List[str]) -> List[Dict]:
        """Process multiple images"""
        results = []
        for path in image_paths:
            result = self.process_image(path)
            result["image_path"] = path
            results.append(result)
        return results
