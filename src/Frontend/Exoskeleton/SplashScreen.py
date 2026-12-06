from PySide6.QtWidgets import QSplashScreen
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

class SplashScreen(QSplashScreen):

    def __init__(self):
        self.pixmap = QPixmap("Frontend/Exoskeleton/assets/loading.png")
        super().__init__(self.pixmap)
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)