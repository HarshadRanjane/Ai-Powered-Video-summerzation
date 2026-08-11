import os

import whisper


# ==================================================
# Project-local FFmpeg configuration
# ==================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

FFMPEG_PATH = os.path.join(
    PROJECT_ROOT,
    "bin",
    "ffmpeg.exe"
)


# Check that FFmpeg exists
if not os.path.exists(FFMPEG_PATH):

    raise FileNotFoundError(
        f"FFmpeg not found at: {FFMPEG_PATH}"
    )


# Add our project's FFmpeg folder to PATH
FFMPEG_DIRECTORY = os.path.dirname(
    FFMPEG_PATH
)

os.environ["PATH"] = (
    FFMPEG_DIRECTORY
    + os.pathsep
    + os.environ.get("PATH", "")
)


# ==================================================
# Load Whisper Model
# ==================================================

print("Loading Whisper model...")

model = whisper.load_model("base")

print("Whisper model loaded successfully.")


# ==================================================
# Transcription Function
# ==================================================

def transcribe(audio_path):
    """
    Convert audio to text using Whisper.

    Parameters
    ----------
    audio_path : str
        Path to the WAV/audio file.

    Returns
    -------
    dict
        Whisper transcription result containing
        text and timestamp information.
    """

    if not os.path.exists(audio_path):

        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    result = model.transcribe(
        audio_path,
        fp16=False
    )

    return result