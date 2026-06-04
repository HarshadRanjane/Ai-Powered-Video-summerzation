from moviepy import VideoFileClip


def extract_audio(video_path, audio_path):
    """
    Extract audio from a video file and save it as WAV.
    
    Parameters:
        video_path (str): Path to input video
        audio_path (str): Path to output audio file
    
    Returns:
        str: Path to extracted audio
    """

    video = VideoFileClip(video_path)

    video.audio.write_audiofile(audio_path)

    video.close()

    return audio_path