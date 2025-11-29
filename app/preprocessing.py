import cv2
import numpy as np
from typing import Tuple, Dict

class ImagePreprocessor:
    """Handle image quality checks, dewarping, and enhancement"""
    
    def __init__(self):
        self.min_brightness = 30
        self.max_brightness = 240
        
    def check_quality(self, image: np.ndarray) -> Dict[str, any]:
        """Assess image quality and return flags"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        
        # Brightness check
        brightness = np.mean(gray)
        
        # Blur detection (Laplacian variance)
        blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Glare detection (bright spots)
        _, bright_mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)
        glare_ratio = np.sum(bright_mask > 0) / gray.size
        
        return {
            "brightness": float(brightness),
            "is_too_dark": bool(brightness < self.min_brightness),
            "is_too_bright": bool(brightness > self.max_brightness),
            "blur_score": float(blur_score),
            "is_blurry": bool(blur_score < 100),
            "glare_ratio": float(glare_ratio),
            "has_glare": bool(glare_ratio > 0.15),
            "overall_quality": "good" if blur_score >= 100 and self.min_brightness <= brightness <= self.max_brightness and glare_ratio <= 0.15 else "poor"
        }
    
    def enhance_image(self, image: np.ndarray) -> np.ndarray:
        """Apply enhancement techniques"""
        # Convert to LAB color space for better contrast adjustment
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # Apply CLAHE to L channel
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        
        # Merge and convert back
        enhanced = cv2.merge([l, a, b])
        enhanced = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        
        return enhanced
    
    def dewarp_image(self, image: np.ndarray) -> np.ndarray:
        """Attempt to correct perspective distortion"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Edge detection
        edges = cv2.Canny(gray, 50, 150, apertureSize=3)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return image
        
        # Find largest rectangular contour
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Approximate to polygon
        epsilon = 0.02 * cv2.arcLength(largest_contour, True)
        approx = cv2.approxPolyDP(largest_contour, epsilon, True)
        
        # If we found a quadrilateral, apply perspective transform
        if len(approx) == 4:
            pts = approx.reshape(4, 2).astype(np.float32)
            rect = self._order_points(pts)
            
            # Compute width and height
            (tl, tr, br, bl) = rect
            widthA = np.linalg.norm(br - bl)
            widthB = np.linalg.norm(tr - tl)
            maxWidth = max(int(widthA), int(widthB))
            
            heightA = np.linalg.norm(tr - br)
            heightB = np.linalg.norm(tl - bl)
            maxHeight = max(int(heightA), int(heightB))
            
            # Destination points
            dst = np.array([
                [0, 0],
                [maxWidth - 1, 0],
                [maxWidth - 1, maxHeight - 1],
                [0, maxHeight - 1]
            ], dtype=np.float32)
            
            # Perspective transform
            M = cv2.getPerspectiveTransform(rect, dst)
            warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))
            return warped
        
        return image
    
    def _order_points(self, pts: np.ndarray) -> np.ndarray:
        """Order points as top-left, top-right, bottom-right, bottom-left"""
        rect = np.zeros((4, 2), dtype=np.float32)
        
        s = pts.sum(axis=1)
        rect[0] = pts[np.argmin(s)]
        rect[2] = pts[np.argmax(s)]
        
        diff = np.diff(pts, axis=1)
        rect[1] = pts[np.argmin(diff)]
        rect[3] = pts[np.argmax(diff)]
        
        return rect
    
    def process(self, image: np.ndarray) -> Tuple[np.ndarray, Dict]:
        """Full preprocessing pipeline"""
        quality = self.check_quality(image)
        
        # Enhance if needed
        if quality["is_too_dark"] or quality["has_glare"]:
            image = self.enhance_image(image)
        
        # Attempt dewarping
        image = self.dewarp_image(image)
        
        return image, quality
