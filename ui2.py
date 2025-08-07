import sys
import random
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QColor, QFont, QPen, QLinearGradient, QBrush
from PyQt6.QtCore import Qt, QTimer, QRect ,QPoint

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.speed = 90  # Default speed
        self.battery = 90  # Battery percentage
        self.temperature = 90  # Temperature in °C
        self.distance_left = 150  # Remaining distance in km
        self.total_distance = 1500  # Total distance covered
        self.location = "Punjipathra"
        self.alerts = True  # Alerts present or not
        self.left_indicator_on = True
        self.right_indicator_on = False
        self.headlight_on = False

        self.setWindowTitle("E-Bike Dashboard")
        self.setGeometry(100, 100, 1024, 600)
        self.setStyleSheet("background-color: black;")

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.updateData)
        self.timer.start(1000)  # Update every second

    def updateData(self):
        """Simulates real-time updates for speed, battery, and other parameters."""
        self.speed = random.randint(20, 100)
        self.battery = max(5, self.battery - random.randint(1, 3))
        self.temperature = random.randint(60, 100)
        self.distance_left = max(0, self.distance_left - random.randint(1, 5))
        
        # Simulating blink effect for indicators and headlight
        self.left_indicator_on = not self.left_indicator_on
        self.right_indicator_on = not self.right_indicator_on
        self.headlight_on = not self.headlight_on
        
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Background
        painter.setBrush(QBrush(Qt.GlobalColor.black, Qt.BrushStyle.SolidPattern))
        painter.drawRect(self.rect())

        # Thin Border Panel
        painter.setBrush(QColor(255, 255, 255))
        painter.drawRoundedRect(30, 30, 964, 540, 25, 25)

        # Gradient Bottom Curve
        gradient = QLinearGradient(0, 320, 0, 550)
        gradient.setColorAt(0.0, QColor(150, 50, 50))
        gradient.setColorAt(1.0, QColor(30, 10, 10))
        painter.setBrush(gradient)
        painter.drawPolygon([
            QPoint(30, 320), QPoint(250, 280), QPoint(500, 350),
            QPoint(750, 290), QPoint(994, 320), QPoint(994, 570),
            QPoint(30, 570)
        ])

        # Headlight Indicator
        painter.setFont(QFont("Arial", 30))
        headlight_color = QColor(255, 255, 0) if self.headlight_on else QColor(100, 100, 100)
        painter.setPen(headlight_color)
        painter.drawText(480, 60, "🔆🔅")

        # Speed Display
        painter.setFont(QFont("Arial", 70, QFont.Weight.Bold))
        painter.setPen(QColor(200, 50, 0))
        painter.drawText(QRect(432, 250, 160, 100), Qt.AlignmentFlag.AlignCenter, f"{self.speed}")

        # VIKRANT Label
        painter.setFont(QFont("Arial", 60, QFont.Weight.Bold))
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(QRect(310, 500, 400, 70), Qt.AlignmentFlag.AlignCenter, "VIKRANT")

        # Temperature Display
        painter.setFont(QFont("Arial", 24))
        painter.setPen(QColor(200, 50, 0))
        painter.drawText(50, 60, f"🌡 {self.temperature}°C")

        # Location Name
        painter.drawText(50, 100, f"📍 {self.location}")

        # Battery Percentage
        painter.setPen(QColor(255, 100, 50))
        painter.drawText(890, 60, f"🔋 {self.battery}%")

        # Alerts
        painter.setPen(QColor(200, 50, 0) if self.alerts else QColor(100, 100, 100))
        painter.drawText(890, 100, "Alerts 🔔")

        # Left Turn Indicator
        left_color = QColor(255, 255, 0) if self.left_indicator_on else QColor(150, 150, 150)
        painter.setPen(left_color)
        painter.drawText(180, 250, "⬅")

        # Right Turn Indicator
        right_color = QColor(255, 255, 0) if self.right_indicator_on else QColor(150, 150, 150)
        painter.setPen(right_color)
        painter.drawText(830, 250, "➡")

        # Distance Info
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont("Arial", 24))
        painter.drawText(120, 560, f"⛽ {self.distance_left}Km")
        painter.drawText(820, 560, f"↔ {self.total_distance}Km")

        painter.end()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    dashboard = Dashboard()
    dashboard.show()
    sys.exit(app.exec())
