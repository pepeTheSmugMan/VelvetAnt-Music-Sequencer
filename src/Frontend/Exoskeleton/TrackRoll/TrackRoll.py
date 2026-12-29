from PySide6.QtWidgets import *
from PySide6.QtGui import Qt

from .Track import Track
from .GridScene import GridScene
from .TrackButton import TrackButton

class TrackRoll(QWidget):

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

        # create layout for view to be visible
        VLayout0 = QVBoxLayout(self) #main VBox

        label = QLabel("Velvet ant")    # title
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        VLayout0.addWidget(label)

        TrackHLayout = QVBoxLayout()

        #? example track button
        Tbutton = QPushButton('InstrumentTrack')
        TrackHLayout.addWidget(Tbutton)
        #? example track button

        HLayout1 = QHBoxLayout()
        HLayout1.addLayout(TrackHLayout)
        HLayout1.addWidget(self.view) # gridscene
    
        # buttons
        VLayout2 = QVBoxLayout()

        button = QPushButton('Tracks')
        button.clicked.connect(lambda _ : print(self.scene.items()))
        VLayout2.addWidget(button)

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
            track = Track(self.scene, adapter=self.adapter)
            self.scene.addItem(track)

            pos = self.view.mapFromParent(event.position().toPoint())
            pos = self.view.mapToScene(pos)

            # add offset so we can create center of grid cells and not top left edge
            track.setPos(
                pos.x() - self.scene.track_min_length / 2,
                pos.y() - self.scene.track_height / 2
            )

    def getMelody(self):
        """Returns 3 items: graphical rect items of tracks, minimal length and height of graphical tracks"""
        return self.scene.items(), self.scene.track_min_length, self.scene.track_height