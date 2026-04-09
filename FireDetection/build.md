# Fire Detection Projesi - Kurulum Rehberi

Bu dokümantasyon, Fire Detection projesini sıfırdan kurmak ve çalıştırmak için gerekli adımları içermektedir.

## Gereksinimler

- Python 3.8 veya üzeri
- Webcam (test için)
- İnternet bağlantısı (paket indirme için)

## Adım 1: Python Kurulumunu Kontrol Edin

Terminal/PowerShell'de Python kurulumunu kontrol edin:

```bash
python --version
```

Eğer Python yüklü değilse, [python.org](https://www.python.org/downloads/) adresinden indirip kurun.

## Adım 2: Proje Klasörüne Gidin

Terminal/PowerShell'de proje klasörüne gidin:

```bash
cd "C:\Users\tingi\Desktop\Yeni klasör\Projects\FireDetection"
```

## Adım 3: Sanal Ortam (Virtual Environment) Oluşturun

Sanal ortam oluşturmak için:

```bash
python -m venv venv
```

Bu komut `venv` adında bir klasör oluşturacaktır.

## Adım 4: Sanal Ortamı Aktifleştirin

### Windows (PowerShell):
```bash
venv\Scripts\Activate.ps1
```

Eğer hata alırsanız, önce execution policy'yi değiştirin:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Windows (Command Prompt):
```bash
venv\Scripts\activate.bat
```

Sanal ortam aktif olduğunda, terminal'inizde `(venv)` öneki görünecektir.

## Adım 5: Gerekli Paketleri Yükleyin

Sanal ortam aktifken, tüm gerekli paketleri yükleyin:

```bash
pip install -r requirements.txt
```

Bu komut şu paketleri yükleyecektir:
- torch (PyTorch - Deep Learning framework)
- torchvision (PyTorch görüntü işleme)
- opencv-python (Görüntü işleme)
- Pillow (Görüntü manipülasyonu)
- numpy (Sayısal hesaplamalar)
- PySide6 (GUI framework)
- ultralytics (YOLO modeli)

**Not:** Paket kurulumu birkaç dakika sürebilir, özellikle PyTorch indirme sırasında.

## Adım 6: Model Dosyasını Kontrol Edin

Model dosyasının varlığını kontrol edin:

```bash
dir models\fire-and-smoke-detection.pt
```

Eğer dosya yoksa, model dosyasını `models/` klasörüne yerleştirmeniz gerekmektedir.

## Adım 7: Uygulamayı Çalıştırın

### GUI Uygulaması (Görsel Arayüz):

```bash
python gui_app.py
```

Bu komut GUI arayüzünü açacak ve şu özellikleri sunacak:
- Resim üzerinden test
- Video üzerinden test
- Anlık webcam testi

### Koordinat Çıktılı Uygulama (Terminal):

```bash
python fire_detection_koordinat.py
```

Bu komut webcam'i başlatacak ve tespit edilen ateş koordinatlarını terminal'e yazdıracak.

## Sorun Giderme

### Problem 1: "pip: command not found"
**Çözüm:** Python kurulumunda pip yüklenmemiş olabilir. `python -m pip` komutunu kullanın.

### Problem 2: "Webcam açılamadı"
**Çözüm:** 
- Webcam'in bilgisayara bağlı olduğundan emin olun
- Başka bir uygulama webcam'i kullanmıyor olmalı
- Windows'ta webcam izinlerini kontrol edin

### Problem 3: "ModuleNotFoundError"
**Çözüm:** 
- Sanal ortamın aktif olduğundan emin olun
- `pip install -r requirements.txt` komutunu tekrar çalıştırın

### Problem 4: Model dosyası bulunamıyor
**Çözüm:**
- `models/fire-and-smoke-detection.pt` dosyasının varlığını kontrol edin
- Dosya yolunu kod içinde doğru şekilde ayarlayın

### Problem 5: PyTorch CUDA hatası
**Çözüm:**
- Bu normal bir durumdur, CPU modunda çalışacaktır
- GPU desteği için ek CUDA kurulumu gerekebilir

## Önemli Notlar

1. **Sanal Ortam:** Her proje çalıştırmadan önce sanal ortamı aktifleştirmeyi unutmayın.

2. **Model Yolu:** Eğer model dosyası farklı bir konumdaysa, kod içindeki `MODEL_PATH` değişkenini güncelleyin.

3. **Webcam:** İlk kez webcam kullanırken Windows izin isteyebilir, izin verin.

4. **Performans:** İlk çalıştırmada model yüklenmesi biraz zaman alabilir, bu normaldir.

## Kurulum Tamamlandı!
