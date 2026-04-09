import cv2
from ultralytics import YOLO
import sys

MODEL_PATH = "models/fire-and-smoke-detection.pt"
FIRE_CLASS_ID = 0
CONF_THRESHOLD = 0.25

model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    exit()

print("Webcam başlatıldı")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model(frame, conf=CONF_THRESHOLD, classes=[FIRE_CLASS_ID], verbose=False)
        boxes = results[0].boxes
        
        if boxes is not None and len(boxes) > 0:
            for box in boxes:
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                center_x = int((x1 + x2) / 2)
                center_y = int((y1 + y2) / 2)
                print(f"{center_x},{center_y}")
        
        # Görüntü penceresi açmadan keyboard kontrolü için
        # Ctrl+C veya herhangi bir interrupt ile çıkış yapılabilir
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
except KeyboardInterrupt:
    pass
finally:
    cap.release()
    cv2.destroyAllWindows()
