import numpy as np

class Mixer:

    speed = 1.0

    @staticmethod
    def segment_to_melody(instrument, segment):
        audio = instrument.create_melody(segment, Mixer.speed)
        return Mixer.clip(audio) # replace with limiter

    @staticmethod
    def clip(audio):
        audio = np.clip(audio, -1, 1)
        return audio

    @staticmethod
    def track_to_melody():
        pass

    @staticmethod
    def bind_tracks():
        pass



