from .AudioPlayer import AudioPlayer

from Backend.Antennae import Data
from Backend.Chrysalis import Mixer
from Backend.Chirp import Presets

from Frontend.AppState import TrackData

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
        AudioPlayer.pianoroll_to_melody(self, melodyInfo, singleNote)
    

    def update_track(self, melodyInfo):
        notes = melodyInfo[0]
        min_length = melodyInfo[1]
        height = melodyInfo[2]

        scaleKeys = list(self.get_current_track().scale.keys())

        self.app_state.current_track.segments[0].notes = []
        for note in notes:
            #! currently just for 1st segment
            notePitchKey = scaleKeys[int(note.pos().y() / height)]

            self.app_state.current_track.segments[0].notes.append(
                TrackData.note(
                    start=note.pos().x() / min_length,
                    length=note.rect().width() / min_length,
                    scaleKey=notePitchKey
                )
            )

        #TODO: separate later
        self.track_to_melody(self.app_state.current_track)


    def track_to_melody(self, track):
        sound = AudioPlayer.appstate_track_to_melody(self, track)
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
    
    def NOTE_SPLIT(self):
        return self.app_state.NOTE_SPLIT
    
    def visible_split(self):
        return self.app_state.visible_split
