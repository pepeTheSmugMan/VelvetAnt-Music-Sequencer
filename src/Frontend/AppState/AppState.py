from Backend.Chirp import Instruments, Presets, PianoScale

from dataclasses import dataclass


@dataclass
class trackInfo:
    name: str
    instrument: Instruments.Instrument
    scale: dict


class AppState:
    
    def __init__(self):

        self.tracks: list[trackInfo] = []
        self.current_track: trackInfo | None = None

        self.mockSetup()
    
    #! temporary setup
    def mockSetup(self):
        self.tracks.append(
            trackInfo(
                name = "instrument",
                instrument = Presets.ADSRdialSine,
                scale = PianoScale.scale
            )
        )

        self.current_track = self.tracks[0]
