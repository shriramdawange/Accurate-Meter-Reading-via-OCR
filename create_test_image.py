"""
Create a sample meter image for testing
"""
import cv2
import numpy as np

# Create a white background
img = np.ones((600, 800, 3), dtype=np.uint8) * 255

# Add title
cv2.putText(img, "SMART METER", (250, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 3)

# Add meter fields
fields = [
    ("Serial No: ABC123456", 100),
    ("kWh: 12345.67", 180),
    ("kVAh: 11234.56", 260),
    ("MD kW: 45.2", 340),
    ("Demand kVA: 48.5", 420),
]

for text, y in fields:
    cv2.putText(img, text, (100, y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

# Add a border
cv2.rectangle(img, (50, 80), (750, 480), (0, 0, 0), 3)

# Save
cv2.imwrite("test_meter.jpg", img)
print("✓ Created test_meter.jpg")
print("\nTest the API with:")
print('  Invoke-RestMethod -Uri "http://localhost:8000/ocr/single" -Method Post -Form @{file=Get-Item "test_meter.jpg"} | ConvertTo-Json -Depth 10')
