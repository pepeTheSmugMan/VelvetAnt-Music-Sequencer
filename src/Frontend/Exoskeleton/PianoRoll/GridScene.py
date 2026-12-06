from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *

class GridScene(QGraphicsScene):
    """QGraphicsScene overwritten to draw a grid in the background for the notes"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.note_min_length = 40    # minimal note length
        self.note_height = 50  # static note height
        self.grid_height = 12           # number of notes

        self.setSceneRect(
            0,
            0,          # begin coordinates
            2000,       # width
            self.note_height * self.grid_height # height
        )

    def drawBackground(self, painter, rect):
        super().drawBackground(painter, rect)

        left = int(rect.left()) - (int(rect.left()) % self.note_min_length)
        top = int(rect.top()) - (int(rect.top()) % self.note_height)
        bottom = (self.note_height * (self.grid_height))

        lines = []

        x = left
        while x < rect.right():
            lines.append(QLineF(x, rect.top(), x, bottom))
            x += self.note_min_length

        y = top

        while y < bottom + self.note_height:
            lines.append(QLineF(rect.left(), y, rect.right(), y))
            y += self.note_height

        painter.setPen(QPen(QColor(200, 200, 200), 0))
        painter.drawLines(lines)