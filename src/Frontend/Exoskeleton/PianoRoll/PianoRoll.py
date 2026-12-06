from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *
from .Note import Note
from .GridScene import GridScene

class PianoRoll(QWidget):

    def __init__(self, adapter, parent=None):
        super().__init__(parent)
        self.adapter = adapter

        # initialise scene and view for it
        self.scene = GridScene(adapter, self)
        self.view = QGraphicsView(self.scene)

        # set scrollbars (we dont know final measurements yet)
        self.view.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOn
        )
        self.view.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOn
        )
        self.view.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
        )

        # automatically resize margin
        # scrollbar = self.view.horizontalScrollBar()
        # def extend_scene(value):
        #     scrollbar = self.view.horizontalScrollBar()

        #     if value >= scrollbar.maximum() - 100:
        #         rect = self.scene.sceneRect()

        #         self.scene.setSceneRect(
        #             rect.x(),
        #             rect.y(),
        #             rect.width() + 2000,
        #             rect.height()
        #         )
        # scrollbar.valueChanged.connect(extend_scene)

        # create layout for view to be visible
        layout = QVBoxLayout(self)
        layout.addWidget(self.view)

        button = QPushButton('Notes')
        button.clicked.connect(lambda _ : print(self.scene.items()))
        layout.addWidget(button)

        button2 = QPushButton('Play')
        button2.clicked.connect(lambda _ : adapter.pianoroll_to_melody(self))
        layout.addWidget(button2)

    

    def mousePressEvent(self, event):

        if (event.button() == Qt.MouseButton.LeftButton):
            note = Note(self.scene)
            self.scene.addItem(note)

            #! BUG: coordinates respond more to the grid than spaces between them,
            #! which makes it unintuitive
            pos = self.view.mapToScene(event.position().toPoint())
            note.setPos(pos)

    def getMelody(self):
        """Returns 3 items: graphical rect items of notes, minimal length and height of graphical notes"""
        return self.scene.items(), self.scene.note_min_length, self.scene.note_height