import cv2
from ultralytics import YOLO
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton, 
                               QVBoxLayout, QWidget, QFileDialog, QLabel)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QImage, QPixmap

MODEL_PATH = "models/fire-and-smoke-detection.pt"
FIRE_CLASS_ID = 0  # Sadece fire tespiti için
CONF_THRESHOLD = 0.25  # Confidence threshold (0.25 = daha hassas tespit)

def draw_custom_annotations(frame, results):
    """
    Bounding box yerine merkez noktasına işaret çizer ve sol üst köşeye yazı ekler
    """
    boxes = results[0].boxes
    fire_detected = False
    
    if boxes is not None and len(boxes) > 0:
        fire_detected = True
        
        for box in boxes:
            # Bounding box koordinatları
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            
            # Merkez noktası hesapla
            center_x = int((x1 + x2) / 2)
            center_y = int((y1 + y2) / 2)
            
            # Merkez noktasına yeşil nokta çiz
            cv2.circle(frame, (center_x, center_y), 8, (0, 255, 0), -1)  # Yeşil dolu daire
    
    # Sol üst köşeye "Ates Algilandi" yazısı
    if fire_detected:
        text = "Ates Algilandi"
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1.2
        thickness = 2
        color = (0, 0, 255)  # Kırmızı
        
        # Metin boyutunu hesapla
        (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
        
        # Arka plan kutusu
        cv2.rectangle(frame, (10, 10), (20 + text_width, 40 + text_height + baseline), 
                     (0, 0, 0), -1)
        
        # Metin
        cv2.putText(frame, text, (15, 35), font, font_scale, color, thickness)
    
    return frame

class VideoThread(QThread):
    change_pixmap = Signal(QImage)
    
    def __init__(self, model, source=0):
        super().__init__()
        self.model = model
        self.source = source
        self.running = True
        self.cap = None
    
    def run(self):
        self.cap = cv2.VideoCapture(self.source)
        
        if not self.cap.isOpened():
            print(f"Video açılamadı: {self.source}")
            return
        
        fps = self.cap.get(cv2.CAP_PROP_FPS)
        if fps > 0:
            delay_ms = int(1000 / fps)  # milisaniye
        else:
            delay_ms = 33  # ~30 FPS
        
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                # Video sonuna ulaşıldı, başa sar
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue
            
            try:
                results = self.model(frame, conf=CONF_THRESHOLD, classes=[FIRE_CLASS_ID], verbose=False)
                annotated = draw_custom_annotations(frame.copy(), results)
                
                rgb_image = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
                h, w, ch = rgb_image.shape
                bytes_per_line = ch * w
                qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
                
                self.change_pixmap.emit(qt_image)
                
                # FPS kontrolü için gecikme (milisaniye)
                self.msleep(max(1, delay_ms))
            except Exception as e:
                print(f"Hata: {e}")
                break
        
        if self.cap:
            self.cap.release()
    
    def stop(self):
        self.running = False
        if self.cap:
            self.cap.release()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.model = YOLO(MODEL_PATH)
        self.video_thread = None
        self.setWindowTitle("Fire Detection")
        self.setGeometry(100, 100, 800, 600)
        
        # Siyah tema
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QPushButton {
                background-color: #2d2d2d;
                color: white;
                border: 2px solid #3d3d3d;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #3d3d3d;
                border: 2px solid #4d4d4d;
            }
            QPushButton:pressed {
                background-color: #1d1d1d;
            }
            QLabel {
                background-color: #1e1e1e;
                color: white;
            }
        """)
        
        # Widget ve layout
        widget = QWidget()
        self.setCentralWidget(widget)
        layout = QVBoxLayout()
        widget.setLayout(layout)
        
        # Butonlar
        self.btn_image = QPushButton("📷 Resim Üzerinden Test")
        self.btn_video = QPushButton("🎥 Video Üzerinden Test")
        self.btn_webcam = QPushButton("📹 Anlık Görüntü (Webcam)")
        
        self.btn_image.clicked.connect(self.test_image)
        self.btn_video.clicked.connect(self.test_video)
        self.btn_webcam.clicked.connect(self.toggle_webcam)
        
        # Görüntü label
        self.image_label = QLabel("Sonuç burada gösterilecek")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumHeight(400)
        
        layout.addWidget(self.btn_image)
        layout.addWidget(self.btn_video)
        layout.addWidget(self.btn_webcam)
        layout.addWidget(self.image_label)
    
    def test_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Resim Seç", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        
        if file_path:
            image = cv2.imread(file_path)
            results = self.model(image, conf=CONF_THRESHOLD, classes=[FIRE_CLASS_ID])
            annotated = draw_custom_annotations(image.copy(), results)
            
            rgb_image = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_image.shape
            bytes_per_line = ch * w
            qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
            
            pixmap = QPixmap.fromImage(qt_image)
            scaled_pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(scaled_pixmap)
    
    def test_video(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Video Seç", "", "Video Files (*.mp4 *.avi *.mov *.mkv)")
        
        if file_path:
            # Önceki thread'i durdur
            if self.video_thread:
                self.video_thread.stop()
                self.video_thread.wait()
                self.video_thread = None
            
            # Video thread'i başlat
            self.video_thread = VideoThread(self.model, file_path)
            self.video_thread.change_pixmap.connect(self.update_image)
            self.video_thread.start()
            
            self.btn_video.setText("⏹ Video Durdur")
            self.btn_video.clicked.disconnect()
            self.btn_video.clicked.connect(self.stop_video)
            
            # Webcam butonunu devre dışı bırak
            self.btn_webcam.setEnabled(False)
    
    def stop_video(self):
        if self.video_thread:
            self.video_thread.stop()
            self.video_thread.wait()
            self.video_thread = None
            self.btn_video.setText("🎥 Video Üzerinden Test")
            self.btn_video.clicked.disconnect()
            self.btn_video.clicked.connect(self.test_video)
            self.btn_webcam.setEnabled(True)
    
    def toggle_webcam(self):
        if self.video_thread and self.video_thread.isRunning():
            self.video_thread.stop()
            self.video_thread.wait()
            self.video_thread = None
            self.btn_webcam.setText("📹 Anlık Görüntü (Webcam)")
            self.btn_video.setEnabled(True)
        else:
            # Önce video thread'i durdur
            if self.video_thread:
                self.video_thread.stop()
                self.video_thread.wait()
            
            self.video_thread = VideoThread(self.model, 0)
            self.video_thread.change_pixmap.connect(self.update_image)
            self.video_thread.start()
            self.btn_webcam.setText("⏹ Webcam Durdur")
            self.btn_video.setEnabled(False)
    
    def update_image(self, qt_image):
        pixmap = QPixmap.fromImage(qt_image)
        scaled_pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.image_label.setPixmap(scaled_pixmap)
    
    def closeEvent(self, event):
        if self.video_thread:
            self.video_thread.stop()
            self.video_thread.wait()
        event.accept()

if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
