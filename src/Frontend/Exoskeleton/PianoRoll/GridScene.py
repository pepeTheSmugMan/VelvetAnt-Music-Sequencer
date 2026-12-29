from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *

class GridScene(QGraphicsScene):
    """QGraphicsScene overwritten to draw a grid in the background for the notes"""

    def __init__(self, adapter, parent=None):
        super().__init__(parent)
        self.adapter = adapter

        self.note_min_length = 2        # minimal note length in pixels (graphic interval of min_note_split) 
        self.note_height = 15           # static note height

        track = self.adapter.get_current_track()
        self.grid_height = len(track.scale)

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

        noteLines = [] # one note
        barLines = [] # one bar
        minSplitLines = [] 
        verticalLines = []

        
        metre = self.adapter.metre()
        min_note_split = self.adapter.note_split()
        min_visible_split = self.adapter.visible_split()
        note_len = self.note_min_length * (min_note_split / metre[1])

        x = left
        while x < rect.right():
            if x % (note_len * metre[0]) == 0:
                barLines.append(QLineF(x, rect.top(), x, bottom))
            elif x % (note_len) == 0:
                noteLines.append(QLineF(x, rect.top(), x, bottom))
            elif x % (self.note_min_length * (min_note_split / min_visible_split )) == 0:
                minSplitLines.append(QLineF(x, rect.top(), x, bottom))

            x += self.note_min_length

        y = top

        while y < bottom + self.note_height:
            verticalLines.append(QLineF(rect.left(), y, rect.right(), y))
            y += self.note_height

        painter.setPen(QPen(QColor(180, 180, 180), 0))
        painter.drawLines(noteLines)

        painter.setPen(QPen(QColor(80, 80, 80), 0))
        painter.drawLines(minSplitLines)     

        painter.setPen(QPen(QColor(100, 100, 100), 0))
        painter.drawLines(verticalLines)

        painter.setPen(QPen(QColor(200, 200, 200), 3))
        painter.drawLines(barLines)