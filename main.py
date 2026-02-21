import cv2
import numpy as np
import pytesseract
import os

class PyImageSearchANPR:
    def __init__(self, debug=False):
        self.debug = debug
        xml_path = "haarcascade_russian_plate_number.xml"
    
        if not os.path.exists(xml_path):
            print(f"[HATA] {xml_path} bulunamadı! Lütfen bu dosyayı indirin.")
            self.plate_cascade = None
        else:
            self.plate_cascade = cv2.CascadeClassifier(xml_path)

    def find_and_ocr(self, frame):
        if self.plate_cascade is None:
            return None, None

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        plates = self.plate_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4, minSize=(30, 10))

        for (x, y, w, h) in plates:
            roi_gray = gray[y:y+h, x:x+w]
            
            roi_gray = cv2.resize(roi_gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)

            roi_gray = cv2.GaussianBlur(roi_gray, (5, 5), 0)

            roi_gray = cv2.adaptiveThreshold(roi_gray, 255, 
                                           cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                           cv2.THRESH_BINARY, 11, 2)
            config = "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            
            text = pytesseract.image_to_string(roi_gray, config=config)
            text = "".join([c for c in text if c.isalnum()])

            if len(text) >= 5:
                cnt = np.array([[x, y], [x+w, y], [x+w, y+h], [x, y+h]])
                return (text, cnt)

        return (None, None)