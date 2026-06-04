import whisper

# Load Whisper model
model = whisper.load_model("base")


def transcribe(audio_path):
    """
    Convert audio to text using Whisper.
    """

    result = model.transcribe(audio_path)

    return result["text"]