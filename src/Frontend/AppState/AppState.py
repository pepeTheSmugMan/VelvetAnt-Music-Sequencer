from Backend.Chirp import Instruments, Presets, PianoScale
from .TrackData import *

class AppState:
    
    def __init__(self):

        self.metre = [4,4]          # 0 = upper (amount), 1 = lower (value)
        self.NOTE_SPLIT = 64        # how many units in one full note
        self.visible_split = 16     # how many VISIBLE units in one full note

        self.tempo: int = 180       # how many quarter notes in 1 second
        self.current_note_length = (
            self.NOTE_SPLIT 
            / self.metre[1]
        )       
        self.tracks: list[trackInfo] = []
        self.current_track: trackInfo | None = None

        self.mockSetup()
    
    #! temporary setup
    def mockSetup(self):
        self.tracks.append(
            trackInfo(
                name = "instrument",
                instrument = Presets.ADSRSquare,
                scale = PianoScale.scale,
                segments=[
                    segment(
                        start=0.0,
                        length=1_000,
                        notes=[]
                    )
                ]
            )
        )

        self.current_track = self.tracks[0]
