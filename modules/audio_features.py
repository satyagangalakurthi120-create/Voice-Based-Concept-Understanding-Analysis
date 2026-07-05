import librosa
import numpy as np

def extract_audio_features(audio_path):
    """
    Extract audio features from the recorded speech.
    """

    try:
        # Load audio
        y, sr = librosa.load(audio_path, sr=None)

        # Duration
        duration = librosa.get_duration(y=y, sr=sr)

        # RMS Energy (voice loudness)
        rms = float(np.mean(librosa.feature.rms(y=y)))

        # Zero Crossing Rate
        zcr = float(np.mean(librosa.feature.zero_crossing_rate(y)))

        return {
            "duration": round(duration, 2),
            "rms_energy": round(rms, 4),
            "zero_crossing_rate": round(zcr, 4)
        }

    except Exception as e:
        return {
            "error": str(e)
        }