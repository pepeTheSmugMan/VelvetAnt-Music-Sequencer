from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *

class Note(QGraphicsRectItem):

    RESIZE_MARGIN = 10

    def __init__(self, parentGrid, adapter):

        self.parentGrid = parentGrid
        self.adapter = adapter
        super().__init__(
            0, 
            0, 
            self.parentGrid.note_min_length * self.parentGrid.adapter.get_note_length(), # length of last resized note
            self.parentGrid.note_height)

        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges)
        self.setAcceptHoverEvents(True)

        self.setBrush(QBrush(QColor("green")))
        self.resizing = False
        self.previous_y = None

        
    def hoverMoveEvent(self, event):

        if abs(event.pos().x() - self.rect().width()) < self.RESIZE_MARGIN:
            self.setCursor(Qt.CursorShape.SplitHCursor)
        else:
            self.unsetCursor()


    def mousePressEvent(self, event):

        if event.button() == Qt.MouseButton.RightButton:
            self.scene().removeItem(self)
            del self
            return

        # Check if the mouse is near the right edge
        if abs(event.pos().x() - self.rect().width()) < self.RESIZE_MARGIN:
            self.resizing = True
            event.accept()
            return

        super().mousePressEvent(event)


    def mouseMoveEvent(self, event):

        if self.resizing:
            width = event.pos().x()

            # calculate snapping unit
            visible_split = (
                self.parentGrid.note_min_length
                * self.adapter.note_split()
                / self.adapter.visible_split()
            )

            # Snap width to grid
            width = round(width / visible_split) * visible_split

            # Enforce minimum width
            width = max(visible_split, width)

            self.setRect(
                0,
                0,
                width,
                self.parentGrid.note_height
            )

            self.parentGrid.adapter.set_note_length(
                int(width / self.parentGrid.note_min_length)
            )

            event.accept()
            return

        
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self.resizing = False
        super().mouseReleaseEvent(event)


    def itemChange(self, change, value):
        
        if change == QGraphicsItem.GraphicsItemChange.ItemPositionChange:
            visible_split = (
                self.parentGrid.note_min_length
                * self.adapter.note_split()
                / self.adapter.visible_split()
            )
            x = round(value.x() / visible_split) * visible_split
            y = round(value.y() / self.parentGrid.note_height) * self.parentGrid.note_height

            # Prevent going beyond left boundary
            x = max(0, x)

            # Prevent going beyond top/bottom boundaries
            max_y = self.parentGrid.note_height * self.parentGrid.grid_height - self.rect().height()
            y = max(0, min(y, max_y))

            return QPointF(x, y)

        elif change == QGraphicsItem.GraphicsItemChange.ItemPositionHasChanged:
            # play sound if changed note tone
            if self.pos().y() != self.previous_y:
                self.play()

            self.previous_y = self.pos().y()

        return super().itemChange(change, value)



    def play(self):
        self.adapter.pianoroll_to_melody(
            [[self], 
            self.parentGrid.note_min_length, 
            self.parentGrid.note_height],
            singleNote=True
        )