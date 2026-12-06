from PySide6.QtWidgets import QApplication
from .MainWindow import MainWindow

def main():
    app = QApplication([])

    widnow = MainWindow()
    widnow.show()
    app.exec()