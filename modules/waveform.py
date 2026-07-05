import librosa
import librosa.display
import matplotlib.pyplot as plt

def plot_waveform(audio_path):
    y, sr = librosa.load(audio_path)

    plt.figure(figsize=(10, 3))
    librosa.display.waveshow(y, sr=sr)
    plt.title("Audio Waveform")
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.tight_layout()

    return plt