from PySide6.QtWidgets import QApplication

from Frontend.Exoskeleton import MainWindow
from Frontend.AppState import AppState
from Frontend.Adapter import Adapter

def main():

    # AppState
    app_state = AppState()

    # Adapter
    adapter = Adapter()
    adapter.app_state = app_state # Adapter setup

    # GUI
    app = QApplication([])

    window = MainWindow(adapter)
    window.show()
    app.exec()

    adapter.main_window = window # Adapter setup
    
    

