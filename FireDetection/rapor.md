# Fire Detection Projesi - Kod Dokümantasyonu

Bu dokümantasyon, proje içindeki kodların nasıl çalıştığını, parametrelerin ne işe yaradığını ve değişikliklerin sonuçlarını açıklamaktadır.

## Proje Yapısı

```
FireDetection/
├── gui_app.py                    # GUI arayüzlü uygulama
├── fire_detection_koordinat.py   # Terminal çıktılı uygulama
├── models/
│   └── fire-and-smoke-detection.pt  # YOLO model dosyası
└── requirements.txt              # Gerekli paketler
```

---

## 1. GUI Uygulaması (gui_app.py)

### Genel Bakış

GUI uygulaması, PySide6 kullanarak görsel bir arayüz sunar. Kullanıcı resim, video veya webcam üzerinden ateş tespiti yapabilir.

### Önemli Parametreler

#### MODEL_PATH
```python
MODEL_PATH = "models/fire-and-smoke-detection.pt"
```
- **Açıklama:** Model dosyasının yolu
- **Değiştirme Etkisi:** Farklı bir model kullanmak için yol değiştirilebilir
- **Örnek:** `"models/fire_model.pt"` veya tam yol `"C:/path/to/model.pt"`

#### FIRE_CLASS_ID
```python
FIRE_CLASS_ID = 0
```
- **Açıklama:** Yalnızca fire (ateş) sınıfını tespit etmek için kullanılan sınıf ID'si
- **Değiştirme Etkisi:** 
  - `0`: Sadece ateş tespit edilir (varsayılan)
  - `1`: Sadece duman tespit edilir
  - `[0, 1]`: Hem ateş hem duman tespit edilir
- **Not:** Model hem fire hem smoke tespiti yapabilir, bu parametre ile sadece fire seçilmiştir

#### CONF_THRESHOLD
```python
CONF_THRESHOLD = 0.25
```
- **Açıklama:** Modelin güven eşiği (confidence threshold)
- **Değer Aralığı:** 0.0 - 1.0
- **Değiştirme Etkisi:**
  - **Düşük değer (0.15-0.25):** Daha hassas tespit, daha fazla false positive riski
  - **Orta değer (0.25-0.5):** Dengeli tespit (varsayılan: 0.25)
  - **Yüksek değer (0.5-0.9):** Sadece yüksek güvenilirlikli tespitler, bazı gerçek tespitler kaçabilir
- **Öneri:** Zayıf tespitler kaçıyorsa düşürün, çok fazla yanlış tespit varsa yükseltin

### Fonksiyonlar

#### draw_custom_annotations(frame, results)
- **Amaç:** Bounding box yerine merkez noktasına işaret çizer
- **Parametreler:**
  - `frame`: İşlenecek görüntü frame'i
  - `results`: YOLO modelinin tahmin sonuçları
- **Çıktı:** İşaretlenmiş frame

**İşaret Stili:**
```python
cv2.circle(frame, (center_x, center_y), 8, (0, 255, 0), -1)
```
- Yarıçap: 8px (değiştirilebilir)
- Renk: Yeşil (0, 255, 0) - BGR formatında
- **Değiştirme:** 
  - Boyut: `8` değerini değiştirerek (örn: `5` küçük, `12` büyük)
  - Renk: `(0, 255, 0)` yerine `(0, 0, 255)` kırmızı, `(255, 0, 0)` mavi

**Metin:**
- Sol üst köşede "Ates Algilandi" yazısı
- Siyah arka plan, kırmızı metin
- Font boyutu ve konumu kod içinde ayarlanabilir

### VideoThread Sınıfı

- **Amaç:** Video ve webcam işlemlerini ayrı thread'de çalıştırır
- **Özellikler:**
  - FPS kontrolü ile doğru hızda oynatma
  - Video sonuna gelince otomatik başa sarma
  - Thread-safe çıkış

### Kullanım Senaryoları

1. **Resim Testi:** 
   - "📷 Resim Üzerinden Test" butonuna tıklayın
   - Resim seçin, otomatik işlenir ve gösterilir

2. **Video Testi:**
   - "🎥 Video Üzerinden Test" butonuna tıklayın
   - Video seçin, canlı olarak işlenir

3. **Webcam Testi:**
   - "📹 Anlık Görüntü (Webcam)" butonuna tıklayın
   - Canlı görüntü işlenir

---

## 2. Terminal Uygulaması (fire_detection_koordinat.py)

### Genel Bakış

GUI olmayan, sadece terminal çıktısı veren uygulama. Webcam'den görüntü alır ve tespit edilen ateş koordinatlarını terminal'e yazdırır.

### Önemli Parametreler

Aynı parametreler GUI uygulaması ile aynıdır:
- `MODEL_PATH`: Model dosyası yolu
- `FIRE_CLASS_ID`: 0 (sadece fire)
- `CONF_THRESHOLD`: 0.25

### Çıktı Formatı

Tespit edildiğinde terminal'e şu formatta yazdırılır:
```
x,y
```

**Örnek:**
```
320,240
450,180
```

- Her satır bir tespit edilen ateş merkez noktasını gösterir
- Format: `x,y` (virgülle ayrılmış)
- Sadece koordinatlar, başka metin yok

### Çalışma Mantığı

1. Webcam başlatılır
2. Her frame için:
   - Model ile tahmin yapılır
   - Tespit varsa merkez koordinatları hesaplanır
   - Terminal'e yazdırılır
3. Ctrl+C ile çıkış yapılır

### Kullanım Senaryoları

- **Robotik uygulamalar:** Koordinat çıktısı robot kontrolü için kullanılabilir
- **API entegrasyonu:** Çıktı başka bir uygulamaya yönlendirilebilir
- **Log kaydı:** Terminal çıktısı dosyaya kaydedilebilir

---

## Parametre Değişiklik Rehberi

### CONF_THRESHOLD Değişiklik Örnekleri

```python
# Çok hassas (daha fazla tespit, false positive riski)
CONF_THRESHOLD = 0.15

# Hassas (varsayılan)
CONF_THRESHOLD = 0.25

# Orta seviye
CONF_THRESHOLD = 0.40

# Yüksek güven (sadece kesin tespitler)
CONF_THRESHOLD = 0.60
```

### FIRE_CLASS_ID Değişiklik Örnekleri

```python
# Sadece fire (varsayılan)
FIRE_CLASS_ID = 0

# Sadece smoke
FIRE_CLASS_ID = 1

# Hem fire hem smoke (kod değişikliği gerekir)
# classes=[FIRE_CLASS_ID] yerine classes=[0, 1] kullanılmalı
```

### Model Yolu Değişikliği

```python
# Relatif yol (varsayılan)
MODEL_PATH = "models/fire-and-smoke-detection.pt"

# Farklı dosya adı
MODEL_PATH = "models/fire_model.pt"

# Tam yol
MODEL_PATH = "C:/Users/kullanici/models/fire.pt"
```

---

## Performans İpuçları

1. **İlk Çalıştırma:** Model ilk kez yüklendiğinde biraz zaman alır (birkaç saniye)

2. **FPS:** 
   - Video oynatma hızı video dosyasının FPS'ine göre ayarlanır
   - Webcam genelde 30 FPS civarında çalışır

3. **CPU/GPU:** 
   - Model varsayılan olarak CPU'da çalışır
   - CUDA destekli GPU varsa otomatik algılanır ve kullanılır

4. **Bellek:** 
   - Model yaklaşık 100-200 MB RAM kullanır
   - Video işleme için ekstra bellek gerekir

---

## Hata Ayıklama

### Model yüklenemiyor
- Model dosyasının yolunu kontrol edin
- Dosya adının doğru olduğundan emin olun

### Webcam açılmıyor
- Webcam bağlantısını kontrol edin
- Başka uygulama kullanmıyor olmalı
- `cv2.VideoCapture(0)` yerine `cv2.VideoCapture(1)` deneyin

### Tespit yapılmıyor
- `CONF_THRESHOLD` değerini düşürün (örn: 0.15)
- Işık koşullarını kontrol edin
- Model eğitim verilerine benzer görüntüler kullanın

---

## Gelecek Geliştirmeler

- Çoklu model desteği
- Tespit kayıt sistemi
- Alarm/uyarı mekanizması
- API endpoint'leri
- Veritabanı entegrasyonu

---

## Teknik Detaylar

### Model: YOLO (You Only Look Once)
- Versiyon: YOLOv8 (ultralytics)
- Input: RGB görüntü (otomatik resize)
- Output: Bounding box koordinatları ve confidence skorları

### İşleme Hızı
- CPU: ~10-15 FPS
- GPU: ~30-60 FPS (CUDA destekli)

### Görüntü Formatları
- Desteklenen: JPG, PNG, BMP, MP4, AVI, MOV, MKV
- Renk formatı: BGR (OpenCV) → RGB (Gösterim)
