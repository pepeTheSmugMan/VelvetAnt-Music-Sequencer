from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer

from Frontend.Exoskeleton import MainWindow, SplashScreen
from Frontend.AppState import AppState
from Frontend.Adapter import Adapter

def main():

    app = QApplication([])

    # Splash
    splash = SplashScreen()
    splash.show()

    # AppState
    app_state = AppState()

    # Adapter
    adapter = Adapter()
    adapter.app_state = app_state

    # GUI
    window = MainWindow(adapter)
    adapter.main_window = window

    def finish_loading():
        window.show()
        splash.finish(window)

    QTimer.singleShot(0, finish_loading)
    app.exec()
    splash.finish(window)
    
    

