from Backend.Antennae import Data
from Backend.Chrysalis import Mixer
from Backend.Chirp import Presets

import sounddevice
from scipy.io import wavfile


class AudioPlayer():

    def appstate_track_to_melody(adapter, track):

        unit_length = ( # length of NOTE_SPLIT in seconds
            60.0
            / (
                adapter.tempo() 
                * (adapter.NOTE_SPLIT() / 4) # length of 1 quarternote in NOTE_SPLIT
            )
        )

        built_segments = []
        for segment in track.segments:
            built_segments.append(
                Data.Segment(
                    segment.start * unit_length,
                    segment.length * unit_length,
                    []
                )
            )

            for note in segment.notes:
                newNote = Data.Note(
                    note.start * unit_length,
                    note.length * unit_length,
                    track.scale[note.scaleKey]
                )
                built_segments[-1].notes.append(newNote)

        #! fuck it we'll play just the 1st segment for now
        
        sound = Mixer.segment_to_melody(track.instrument, built_segments[0])
        return sound
        



    def pianoroll_to_melody(self, melodyInfo, singleNote):
        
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