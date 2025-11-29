import re
from typing import Dict, Optional, List, Tuple

class MeterFieldExtractor:
    """Extract and validate the 5 required meter fields"""
    
    def __init__(self):
        # Field patterns with flexible matching
        self.patterns = {
            "meter_serial": [
                r"(?:serial|s/?n|meter\s*no)[:\s]*([A-Z0-9\-]+)",
                r"\b([A-Z]{2,}\d{6,})\b",  # Common serial format
            ],
            "kwh": [
                r"(?:kwh|kw\.?h)[:\s]*([\d,]+\.?\d*)",
                r"(?:energy|consumption)[:\s]*([\d,]+\.?\d*)\s*kwh",
            ],
            "kvah": [
                r"(?:kvah|kva\.?h)[:\s]*([\d,]+\.?\d*)",
            ],
            "md_kw": [
                r"(?:md|max\.?\s*demand)[:\s]*([\d,]+\.?\d*)\s*kw",
                r"(?:maximum\s*demand)[:\s]*([\d,]+\.?\d*)",
            ],
            "demand_kva": [
                r"(?:demand)[:\s]*([\d,]+\.?\d*)\s*kva",
                r"(?:kva\s*demand)[:\s]*([\d,]+\.?\d*)",
            ]
        }
    
    def extract_fields(self, ocr_results: List[Tuple[List, Tuple[str, float]]]) -> Dict:
        """Extract fields from PaddleOCR results"""
        # Flatten OCR text
        full_text = " ".join([line[1][0] for line in ocr_results]).lower()
        
        fields = {}
        
        for field_name, patterns in self.patterns.items():
            value, confidence = self._extract_field(full_text, patterns, ocr_results)
            fields[field_name] = {
                "value": value,
                "confidence": confidence,
                "status": "pass" if confidence > 0.7 and value else "fail"
            }
        
        return fields
    
    def _extract_field(self, text: str, patterns: List[str], ocr_results: List) -> Tuple[Optional[str], float]:
        """Try to extract a field using multiple patterns"""
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                value = match.group(1).strip()
                # Find confidence from OCR results
                confidence = self._find_confidence(value, ocr_results)
                return value, confidence
        
        return None, 0.0
    
    def _find_confidence(self, value: str, ocr_results: List) -> float:
        """Find the confidence score for extracted value from OCR results"""
        value_clean = value.lower().replace(",", "").replace(" ", "")
        
        for line in ocr_results:
            text = line[1][0].lower().replace(",", "").replace(" ", "")
            conf = line[1][1]
            
            if value_clean in text:
                return float(conf)
        
        return 0.5  # Default moderate confidence
    
    def validate_fields(self, fields: Dict) -> Dict:
        """Validate extracted fields and provide pass/fail"""
        validation = {
            "overall_status": "pass",
            "failed_fields": [],
            "reasons": []
        }
        
        for field_name, field_data in fields.items():
            if field_data["status"] == "fail":
                validation["overall_status"] = "fail"
                validation["failed_fields"].append(field_name)
                
                if not field_data["value"]:
                    validation["reasons"].append(f"{field_name}: not detected")
                elif field_data["confidence"] < 0.7:
                    validation["reasons"].append(f"{field_name}: low confidence ({field_data['confidence']:.2f})")
        
        return validation
