from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *

class TrackButton(QVBoxLayout):

    def __init__(self, adapter, parent=None):
        super().__init__(parent)
        self.adapter = adapter
