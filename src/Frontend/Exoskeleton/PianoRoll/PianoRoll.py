from PySide6.QtWidgets import *
from PySide6.QtGui import Qt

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

        # set key names
        # Container that clips labels when they move outside its bounds
        self.key_column = QWidget()
        self.key_column.setFixedWidth(70)

        # Widget holding all the labels
        self.key_labels = QWidget(self.key_column)
        self.key_labels.setFixedWidth(70)

        labels_layout = QVBoxLayout(self.key_labels)
        labels_layout.setContentsMargins(0, 0, 0, 0)
        labels_layout.setSpacing(0)

        for key in adapter.get_current_track().scale.keys():
            label = QLabel(str(key))
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setFixedHeight(self.scene.note_height)
            labels_layout.addWidget(label)

        self.key_labels.setFixedHeight(self.scene.grid_height * self.scene.note_height)

        # connect scrollbar
        self.view.verticalScrollBar().valueChanged.connect(
            lambda value: self.key_labels.move(0, -value)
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
        VLayout0 = QVBoxLayout(self) #main VBox

        label = QLabel(adapter.get_current_track().name)    # title
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        VLayout0.addWidget(label)

        HLayout1 = QHBoxLayout()
        HLayout1.addWidget(self.key_column)
        HLayout1.addWidget(self.view) # gridscene
    
        # buttons
        VLayout2 = QVBoxLayout()

        button = QPushButton('Notes')
        button.clicked.connect(lambda _ : print(self.scene.items()))
        VLayout2.addWidget(button)

        button2 = QPushButton('Play')
        button2.clicked.connect(lambda _ : adapter.pianoroll_to_melody(self.getMelody()))
        VLayout2.addWidget(button2)

        button3 = QPushButton('Play (sigma)')
        button3.clicked.connect(lambda _ : adapter.update_track(self.getMelody()))
        VLayout2.addWidget(button3)

        HLayout1.addLayout(VLayout2)

        VLayout0.addLayout(HLayout1)


    def showEvent(self, event):
        super().showEvent(event)
        # set scrollbar progress to 0 after loading
        self.view.horizontalScrollBar().setValue(
            self.view.horizontalScrollBar().minimum()
        )

    

    def mousePressEvent(self, event):

        if (event.button() == Qt.MouseButton.LeftButton):
            note = Note(self.scene, adapter=self.adapter)
            self.scene.addItem(note)

            pos = self.view.mapFromParent(event.position().toPoint())
            pos = self.view.mapToScene(pos)

            # add offset so we can create center of grid cells and not top left edge
            note.setPos(
                pos.x() - self.scene.note_min_length / 2,
                pos.y() - self.scene.note_height / 2
            )

    def getMelody(self):
        """Returns 3 items: graphical rect items of notes, minimal length and height of graphical notes"""
        return self.scene.items(), self.scene.note_min_length, self.scene.note_height