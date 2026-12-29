from dataclasses import dataclass
from Backend.Chirp import Instruments

@dataclass
class note: # lengths in NOTE_SPLIT 
    start: int
    length: int
    scaleKey: int

@dataclass
class segment:
    start: int
    length: int
    notes: list[note]

@dataclass
class trackInfo:
    name: str
    instrument: Instruments.Instrument
    scale: dict
    segments: list[segment]