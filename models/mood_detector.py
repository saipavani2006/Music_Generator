import librosa
import numpy as np

def detect_mood(filepath):

    y, sr = librosa.load(filepath)

    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)

    energy = np.mean(librosa.feature.rms(y=y))

    if tempo > 120:
        return "Energetic"

    elif energy < 0.05:
        return "Calm"

    else:
        return "Happy"