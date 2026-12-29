from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *

class GridScene(QGraphicsScene):
    """QGraphicsScene overwritten to draw a grid in the background for the tracks"""

    def __init__(self, adapter, parent=None):
        super().__init__(parent)
        self.adapter = adapter

        self.track_min_length = 10    # minimal track length
        self.track_height = 100  # static track height

        track = self.adapter.get_current_track()
        self.grid_height = 5 #TODO: make easily expandable

        self.setSceneRect(
            0,
            0,          # begin coordinates
            2000,       # width
            self.track_height * self.grid_height # height
        )

    def drawBackground(self, painter, rect):
        super().drawBackground(painter, rect)

        left = int(rect.left()) - (int(rect.left()) % self.track_min_length)
        top = int(rect.top()) - (int(rect.top()) % self.track_height)
        bottom = (self.track_height * (self.grid_height))

        horizontalLines = []
        verticalLines = []

        x = left
        while x < rect.right():
            horizontalLines.append(QLineF(x, rect.top(), x, bottom))

            x += self.track_min_length

        y = top

        while y < bottom + self.track_height:
            verticalLines.append(QLineF(rect.left(), y, rect.right(), y))
            y += self.track_height

        painter.setPen(QPen(QColor(80, 80, 80), 0))
        painter.drawLines(horizontalLines)

        painter.setPen(QPen(QColor(100, 100, 100), 0))
        painter.drawLines(verticalLines)