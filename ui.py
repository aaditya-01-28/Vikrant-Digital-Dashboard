import sys
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QColor, QFont, QPen, QBrush, QLinearGradient
from PyQt6.QtCore import Qt, QTimer, QPoint


class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.speed = 90  # Default speed
        self.battery = 90  # Default battery percentage3
        self.left_indicator = True
        self.right_indicator = True
        self.headlight_on = True

        self.initUI()
        self.startAnimation()

    def initUI(self):
        """Set up the main window."""
        self.setWindowTitle('E-Bike Dashboard')
        self.setGeometry(100, 100, 800, 450)
        self.setStyleSheet("background-color: black;")

    def startAnimation(self):
        """Simulate dynamic UI updates."""
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.updateData)
        self.timer.start(2000)

    def updateData(self):
        """Simulate changes in speed and battery levels."""
        self.speed = max(0, self.speed - 1)
        self.battery = max(0, self.battery - 1)
        self.update()

    def paintEvent(self, event):
        """Draw the UI components."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # 🌟 Draw the gradient background
        painter.setBrush(QBrush(Qt.GlobalColor.black, Qt.BrushStyle.SolidPattern))
        painter.drawRect(self.rect())

        # 🌟 Draw the dashboard panel
        painter.setBrush(QColor(255, 255, 255))
        painter.drawRoundedRect(20, 20, 760, 400, 30, 30)

        # 🌟 Draw the curved wave design at the bottom
        gradient = QLinearGradient(0, 300, 0, 450)
        gradient.setColorAt(0.0, QColor(150, 50, 50))
        gradient.setColorAt(1.0, QColor(30, 10, 10))
        painter.setBrush(gradient)
        painter.drawPolygon([
            QPoint(20, 300), QPoint(200, 250), QPoint(400, 320),
            QPoint(600, 260), QPoint(780, 300), QPoint(780, 420),
            QPoint(20, 420)
        ])

        # 🌟 Draw speed indicator
        painter.setFont(QFont('Arial', 80, QFont.Weight.Bold))
        painter.setPen(QColor(200, 50, 0))
        painter.drawText(340, 210, f"{self.speed}")

        # 🌟 Draw battery indicator (top right)
        painter.setFont(QFont('Arial', 20, QFont.Weight.Bold))
        painter.setPen(QColor(200, 50, 0))
        painter.drawText(700, 50, f"{self.battery}% 🔋")

        # 🌟 Draw left and right indicators
        painter.setPen(Qt.PenStyle.NoPen)

        if self.left_indicator:
            painter.setBrush(QColor(200, 50, 0))
            painter.drawPolygon([QPoint(100, 200), QPoint(130, 180), QPoint(130, 220)])

        if self.right_indicator:
            painter.setBrush(QColor(120, 120, 120))
            painter.drawPolygon([QPoint(700, 200), QPoint(670, 180), QPoint(670, 220)])

        # 🌟 Draw headlight indicator (top center)
        if self.headlight_on:
            painter.setBrush(QColor(255, 80, 50))
            painter.drawEllipse(370, 40, 20, 20)
        else:
            painter.setBrush(QColor(120, 120, 120))
            painter.drawEllipse(400, 40, 20, 20)

        # 🌟 Draw "VIKRANT" Branding
        gradient_text = QLinearGradient(0, 0, 200, 0)
        gradient_text.setColorAt(0.0, QColor(255, 100, 50))
        gradient_text.setColorAt(1.0, QColor(150, 0, 0))
        painter.setPen(QPen(gradient_text, 1))

        painter.setFont(QFont('Arial', 40, QFont.Weight.Bold))
        painter.drawText(300, 380, "VIKRANT")

        painter.end()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    dashboard = Dashboard()
    dashboard.show()
    sys.exit(app.exec())
