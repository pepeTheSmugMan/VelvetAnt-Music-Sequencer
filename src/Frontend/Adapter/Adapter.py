from Backend.Antennae import Data
from Backend.Chrysalis import Mixer
from Backend.Chirp import Presets

import sounddevice
from scipy.io import wavfile

class Adapter:
    """Adapter serves for communication between Exoskeleton GUI and Application and Backend
    All requests from Exoskeleton to AppState or Backend must go via Adapter
    """

    def __init__(self):
        """Requires main_window and app_state to be set manually before usage"""
        self.main_window = None
        self.app_state = None

    def pianoroll_to_melody(self, melodyInfo, singleNote = False):
        
        notes = melodyInfo[0]
        min_length = melodyInfo[1]
        height = melodyInfo[2]

        gridUnitLengthSec = (60.0 / self.app_state.tempo)/4.0   # 1 min_length to seconds
        segment = Data.Segment(0.0, 30.0, [])

        for note in notes:

            notePitch = list(self.get_current_track().scale.keys())[int(note.pos().y() / height)]
            #print("NOTEPITCH ", notePitch, self.get_current_track().scale[notePitch])

            if singleNote:
                segment = Data.Segment(0.0, 10.0, [])
                newNote = Data.Note(
                    start= 0 / min_length * gridUnitLengthSec,
                    duration= 4 * gridUnitLengthSec,
                    pitch=self.get_current_track().scale[notePitch]
                )
            else:
                newNote = Data.Note(
                    start=note.pos().x() / min_length * gridUnitLengthSec,
                    duration=note.rect().width() / min_length * gridUnitLengthSec,
                    pitch=self.get_current_track().scale[notePitch]
                )
            segment.notes.append(newNote)
        
        #print(segment, segment.notes)

        sound = Mixer.segment_to_melody(self.get_current_track().instrument, segment)

        wavfile.write("output.wav", 44100, sound.astype("float32"))
        sounddevice.play(sound)

    def get_current_track(self):
        return self.app_state.current_track

    def get_note_length(self):
        return self.app_state.current_note_length

    def set_note_length(self, length: int):
        if((length <= 0) or not isinstance(length, int)):
            raise AttributeError("note length must be integer above 1, but was ", length, type(length))
        self.app_state.current_note_length = length
    
    def tempo(self):
        return self.app_state.tempo

    def metre(self):
        return self.app_state.metre
    
    def note_split(self):
        return self.app_state.note_split
    
    def visible_split(self):
        return self.app_state.visible_split
