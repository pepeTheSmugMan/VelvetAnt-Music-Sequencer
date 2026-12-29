from Backend.Chirp import Instruments, Presets, PianoScale

from dataclasses import dataclass


@dataclass
class trackInfo:
    name: str
    instrument: Instruments.Instrument
    scale: dict



class AppState:
    
    def __init__(self):

        self.metre = [3,2]              # 0 = upper (amount), 1 = lower (value)
        self.note_split = 64        # how many units in one full note
        self.visible_split = 16     # how many VISIBLE units in one full note

        self.tempo: int = 180
        self.current_note_length = (
            self.note_split 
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
                scale = PianoScale.scale
            )
        )

        self.current_track = self.tracks[0]
