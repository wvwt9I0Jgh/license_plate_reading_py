import cv2
import json
import time
import os
from datetime import datetime
import imutils
from main import PyImageSearchANPR 

def save_to_json(plate_text, confidence=None):
    json_file = "plakalar.json"
    
    data_entry = {
        "plaka": plate_text,
        "zaman": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "guven": confidence if confidence else "Bilinmiyor"
    }
    if os.path.exists(json_file):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    else:
        data = []

    data.append(data_entry)

    # Dosyaya yaz
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    print(f"[BILGI] Plaka kaydedildi: {plate_text}")

def main():
    # Kamerayı başlat
    print("[BILGI] Kamera başlatılıyor...")
    cap = cv2.VideoCapture(0)

    time.sleep(2.0)

    anpr = PyImageSearchANPR(debug=False)

    last_plate = ""
    consecutive_frames = 0
    
    # JSON dosyasını temizle veya oluştur
    if not os.path.exists("plakalar.json"):
        with open("plakalar.json", "w", encoding="utf-8") as f:
            json.dump([], f)

    print("[BILGI] Çıkmak için 'q' tuşuna basın.")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("[HATA] Kamera görüntüsü alınamadı!")
            break

        frame = imutils.resize(frame, width=600)
        try:
            (lpText, lpCnt) = anpr.find_and_ocr(frame)
        except Exception as e:
            print(f"[HATA] OCR sırasında hata: {e}")
            lpText = None
            lpCnt = None
        cv2.putText(frame, "Plaka Okuma Sistemi (Cikis: q)", (10, 20),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        if lpText is not None and lpCnt is not None:
            clean_text = "".join([c for c in lpText if c.isalnum()])
            
            if len(clean_text) > 4: 

                box = cv2.boxPoints(cv2.minAreaRect(lpCnt))
                box = box.astype("int")
                cv2.drawContours(frame, [box], -1, (0, 255, 0), 2)

                (x, y, w, h) = cv2.boundingRect(lpCnt)

                cv2.putText(frame, clean_text, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

                cv2.putText(frame, f"OKUNAN: {clean_text}", (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

                if clean_text == last_plate:
                    consecutive_frames += 1
                else:
                    consecutive_frames = 0
                    last_plate = clean_text

                if consecutive_frames == 1: 
                     save_to_json(clean_text)
                     consecutive_frames = 0 

                     cv2.putText(frame, "KAYDEDILDI", (10, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        cv2.imshow("Gercek Zamanli Plaka Okuma", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    print("[BILGI] Kapatılıyor...")
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
