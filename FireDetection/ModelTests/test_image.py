import cv2
from ultralytics import YOLO

MODEL_PATH = "models/fire-and-smoke-detection.pt"
IMAGE_PATH = "images/3.jpg"  # Resim yolunu buraya yaz

model = YOLO(MODEL_PATH)
image = cv2.imread(IMAGE_PATH)

results = model(image, conf=0.5)
annotated = results[0].plot()

cv2.imshow("Result", annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()
