# 🚗 Real-Time License Plate Recognition System (Gerçek Zamanlı Plaka Tanıma Sistemi)

Bu proje, Python ve OpenCV kullanarak web kamerası üzerinden gerçek zamanlı araç plaka tespiti ve okuması yapan bir uygulamadır. Haar Cascade sınıflandırıcıları ve Tesseract OCR motorunu kullanarak plaka bölgesini tespit eder, metne dönüştürür ve sonuçları bir JSON dosyasına kaydeder.

## 📂 Proje Yapısı

Proje içerisindeki dosyaların görevleri şöyledir:

| Dosya Adı | Açıklama |
|---|---|
| `main.py` | **Görüntü İşleme Çekirdeği:** `PyImageSearchANPR` sınıfını içerir. Plaka tespiti (Haar Cascade), görüntü iyileştirme ve OCR işlemleri burada yapılır. |
| `camera_ocr.py` | **Ana Çalıştırma Dosyası:** Web kamerasını açar, görüntüyü yakalar, `main.py` üzerinden plakayı okur ve ekrana/JSON dosyasına yazar. Kamera ışık ayarlarını (Exposure) otomatik yönetir. |
| `haarcascade_russian_plate_number.xml` | **Eğitilmiş Model:** OpenCV'nin plakaları tanıması için kullandığı makine öğrenmesi modelidir. |
| `plakalar.json` | **Veritabanı:** Okunan plakaların tarih ve saat bilgisiyle birlikte kaydedildiği dosyadır. Otomatik oluşturulur. |

---

## 🚀 Kurulum

Projeyi çalıştırmadan önce aşağıdaki adımları takip edin:

### 1. Gerekli Kütüphanelerin Yüklenmesi
Terminalinizde şu komutu çalıştırarak gereksinimleri yükleyin:

```bash
pip install opencv-python numpy pytesseract imutils scikit-image

2. Tesseract OCR Kurulumu
Bu proje metin okuma için Tesseract-OCR motoruna ihtiyaç duyar.

Tesseract indir adresinden Windows sürümünü indirin ve kurun.
Kurulum yolunu not edin (Genellikle: C:\Program Files\Tesseract-OCR\tesseract.exe).
Eğer kod hata verirse main.py dosyasında şu satırı aktif edin:
3. XML Model Dosyası
Eğer klasörde haarcascade_russian_plate_number.xml dosyası yoksa, terminalde şu komutu çalıştırarak indirin:

🎮 Kullanım
Sistemi başlatmak için terminalden camera_ocr.py dosyasını çalıştırın:

Nasıl Çalışır?
Kamera Açılır: Kamera ışık ayarı (Exposure) telefon ekranı veya parlak plakaları okuyabilmek için otomatik olarak kısıktır (Karanlık görünebilir).
Plaka Gösterimi: Plakayı veya telefon ekranındaki plaka resmini kameraya tutun.
Tespit: Yeşil bir kutu plakanın etrafını sarar.
Okuma: Sol üst köşede ve plaka üzerinde okunan metin yazılır.
Kayıt: Okunan plaka plakalar.json dosyasına kaydedilir.
Çıkış: Programı kapatmak için klavyeden 'q' tuşuna basın.
⚙️ Özelleştirme
Kamera Parlaklığı: camera_ocr.py içindeki cap.set(cv2.CAP_PROP_EXPOSURE, -6) satırındaki değeri ortam ışığınıza göre değiştirebilirsiniz (-4 daha aydınlık, -7 daha karanlık).
Minimum Karakter Sayısı: main.py içindeki if len(text) >= 5: satırını değiştirerek daha kısa veya uzun plakaları filtreleyebilirsiniz.
⚠️ Bilinen Sorunlar ve Çözümleri
"Tesseract Not Found" Hatası: Tesseract'ın PATH yoluna ekli olduğundan veya kod içinde yolunun belirtildiğinden emin olun.
Plaka Okumuyor: Odanızın ışığını kontrol edin veya kameranın odak (focus) mesafesini ayarlayın. Telefon ekranından okutuyorsanız parlaklığı kısın.
