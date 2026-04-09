from ultralytics import YOLO

MODEL_PATH = "models/fire-and-smoke-detection.pt"

# Modeli yükle
model = YOLO(MODEL_PATH)

print("=" * 50)
print("Model Detayları")
print("=" * 50)
print(f"\nModel Yolu: {MODEL_PATH}\n")

# Model sınıflarını al
if hasattr(model, 'names'):
    names = model.names
elif hasattr(model, 'model') and hasattr(model.model, 'names'):
    names = model.model.names
else:
    print("Sınıf bilgileri bulunamadı!")
    exit()

print(f"Toplam Sınıf Sayısı: {len(names)}\n")
print("-" * 50)
print("Sınıflar:")
print("-" * 50)

# Sınıfları yazdır
for class_id, class_name in names.items():
    print(f"ID: {class_id:3d}  |  Sınıf: {class_name}")

print("=" * 50)
