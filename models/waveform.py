import librosa
import librosa.display
import matplotlib.pyplot as plt
import os

def generate_waveform(filepath):

    os.makedirs("static/waveforms", exist_ok=True)

    y, sr = librosa.load(filepath)

    plt.figure(figsize=(10,3))

    librosa.display.waveshow(y, sr=sr)

    plt.title("Audio Waveform")

    plt.savefig("static/waveforms/output.png")

    plt.close()