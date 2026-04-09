import cv2
from ultralytics import YOLO

# 1. Model path
MODEL_PATH = "models/fire-and-smoke-detection.pt"  # kendi model path'in

# 2. Modeli yükle
model = YOLO(MODEL_PATH)

# 3. Webcam aç
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam açılamadı")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 4. YOLO inference
    results = model(frame, conf=0.5)

    # 5. Sonuçları çiz
    annotated_frame = results[0].plot()

    # 6. Ekranda göster
    cv2.imshow("YOLO Webcam", annotated_frame)

    # q ile çık
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
