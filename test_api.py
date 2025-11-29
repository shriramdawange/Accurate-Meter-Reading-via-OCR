"""
Simple test script for the Meter OCR API
"""
import requests
import sys

def test_health():
    """Test health endpoint"""
    response = requests.get("http://localhost:8000/health")
    print(f"Health Check: {response.json()}")
    return response.status_code == 200

def test_single_image(image_path):
    """Test single image processing"""
    with open(image_path, 'rb') as f:
        files = {'file': f}
        response = requests.post("http://localhost:8000/ocr/single", files=files)
    
    print(f"\nSingle Image Result:")
    print(response.json())
    return response.status_code == 200

if __name__ == "__main__":
    print("Testing Meter OCR API...")
    
    if test_health():
        print("✓ API is healthy")
    else:
        print("✗ API health check failed")
        sys.exit(1)
    
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        if test_single_image(image_path):
            print("✓ Image processing successful")
        else:
            print("✗ Image processing failed")
