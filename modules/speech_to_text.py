import whisper
import os

# Load the Whisper model only once
model = whisper.load_model("base")

def speech_to_text(audio_path):
    """
    Converts speech audio to text using OpenAI Whisper.

    Parameters:
        audio_path (str): Path to the audio file.

    Returns:
        str: Recognized text or an error message.
    """

    if not os.path.exists(audio_path):
        return "Error: Audio file not found."

    try:
        result = model.transcribe(audio_path)
        return result["text"].strip()
    except Exception as e:
        return f"Error during transcription: {e}"