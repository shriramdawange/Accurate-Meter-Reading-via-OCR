"""
Test the Meter OCR API with a sample image
"""
import requests
import json
import sys

API_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
    print()

def test_ocr(image_path):
    """Test OCR on an image"""
    print(f"Testing OCR on: {image_path}")
    
    with open(image_path, 'rb') as f:
        files = {'file': (image_path, f, 'image/jpeg')}
        response = requests.post(f"{API_URL}/ocr/single", files=files)
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n" + "="*60)
        print("OCR RESULTS")
        print("="*60)
        print(json.dumps(result, indent=2))
        print("="*60)
    else:
        print(f"Error: {response.text}")

if __name__ == "__main__":
    test_health()
    
    image_path = "test_meter.jpg" if len(sys.argv) == 1 else sys.argv[1]
    test_ocr(image_path)
