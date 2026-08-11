import os

from pytube import YouTube


# ==================================================
# Project Paths
# ==================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

TEMP_FOLDER = os.path.join(
    PROJECT_ROOT,
    "temp"
)


# ==================================================
# Download YouTube Video
# ==================================================

def download_youtube_video(url):
    """
    Download a YouTube video as MP4.

    Parameters
    ----------
    url : str
        YouTube video URL.

    Returns
    -------
    str
        Path to downloaded video.
    """

    os.makedirs(
        TEMP_FOLDER,
        exist_ok=True
    )

    yt = YouTube(url)

    # Prefer progressive streams because they already
    # contain both video and audio.
    stream = (
        yt.streams
        .filter(
            progressive=True,
            file_extension="mp4"
        )
        .order_by("resolution")
        .desc()
        .first()
    )

    if stream is None:
        raise RuntimeError(
            "No suitable MP4 video stream was found."
        )

    output_path = stream.download(
        output_path=TEMP_FOLDER,
        filename="youtube_video.mp4"
    )

    return output_path