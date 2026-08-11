import os

import streamlit as st

from src.audio_extractor import extract_audio
from src.transcriber import transcribe
from src.frame_extractor import FrameExtractor
from src.llm_interface import generate_summary
from src.youtube_downloader import download_youtube_video


# ==================================================
# Streamlit Configuration
# ==================================================

st.set_page_config(
    page_title="AI Video Summarizer",
    layout="wide"
)


# ==================================================
# Application Title
# ==================================================

st.title(
    "🎥 AI-Powered Multi-Modal Video Summarizer"
)

st.write(
    "Upload a video or provide a YouTube URL to "
    "extract speech, generate a transcript, extract "
    "representative video frames, and generate an "
    "AI-powered summary."
)


# ==================================================
# Video Source Selection
# ==================================================

input_type = st.radio(
    "Choose Video Source",
    [
        "Upload Video",
        "YouTube URL"
    ],
    horizontal=True
)


video_path = None
video_name = None


# ==================================================
# OPTION 1 — UPLOAD VIDEO
# ==================================================

if input_type == "Upload Video":

    uploaded_file = st.file_uploader(
        "Upload a Video",
        type=[
            "mp4",
            "avi",
            "mov",
            "mkv"
        ]
    )

    if uploaded_file:

        os.makedirs(
            "temp",
            exist_ok=True
        )

        video_path = os.path.join(
            "temp",
            uploaded_file.name
        )

        with open(
            video_path,
            "wb"
        ) as file:

            file.write(
                uploaded_file.getbuffer()
            )

        video_name = uploaded_file.name


# ==================================================
# OPTION 2 — YOUTUBE URL
# ==================================================

else:

    youtube_url = st.text_input(
        "Enter YouTube Video URL",
        placeholder="https://www.youtube.com/watch?v=..."
    )

    if youtube_url:

        if st.button(
            "⬇️ Download YouTube Video"
        ):

            try:

                with st.spinner(
                    "Downloading YouTube video..."
                ):

                    video_path = (
                        download_youtube_video(
                            youtube_url
                        )
                    )

                video_name = os.path.basename(
                    video_path
                )

                st.success(
                    "✅ YouTube video downloaded successfully."
                )

            except Exception as error:

                st.error(
                    "❌ YouTube video download failed."
                )

                st.exception(error)

                st.stop()


# ==================================================
# PROCESS VIDEO
# ==================================================

if video_path and os.path.exists(video_path):


    # ==================================================
    # Display Video
    # ==================================================

    st.subheader(
        "🎬 Video"
    )

    st.video(
        video_path
    )


    # ==================================================
    # Processing Settings
    # ==================================================

    st.sidebar.header(
        "Processing Settings"
    )

    frame_interval = st.sidebar.slider(
        "Frame Sampling Interval",
        min_value=10,
        max_value=100,
        value=30,
        step=10
    )

    summary_type = st.sidebar.selectbox(
        "Summary Format",
        [
            "short",
            "paragraph",
            "bullet-point",
            "detailed",
            "timeline"
        ]
    )


    # ==================================================
    # Process Video
    # ==================================================

    if st.button(
        "🚀 Process Video",
        type="primary"
    ):


        # ==============================================
        # STEP 1 — AUDIO EXTRACTION
        # ==============================================

        audio_path = os.path.join(
            "temp",
            "audio.wav"
        )

        try:

            with st.spinner(
                "🎵 Extracting audio from video..."
            ):

                extract_audio(
                    video_path,
                    audio_path
                )

            st.success(
                "✅ Audio extracted successfully."
            )

        except Exception as error:

            st.error(
                "❌ Audio extraction failed."
            )

            st.exception(error)

            st.stop()


        # ==============================================
        # STEP 2 — WHISPER TRANSCRIPTION
        # ==============================================

        try:

            with st.spinner(
                "🎙️ Generating transcript using Whisper..."
            ):

                transcription_result = transcribe(
                    audio_path
                )

            st.success(
                "✅ Transcript generated successfully!"
            )

        except Exception as error:

            st.error(
                "❌ Transcription failed."
            )

            st.exception(error)

            st.stop()


        # ==============================================
        # STEP 3 — EXTRACT TRANSCRIPT TEXT
        # ==============================================

        if isinstance(
            transcription_result,
            dict
        ):

            transcript = (
                transcription_result.get(
                    "text",
                    ""
                )
            )

        else:

            transcript = str(
                transcription_result
            )


        # ==============================================
        # STEP 4 — DISPLAY TRANSCRIPT
        # ==============================================

        st.subheader(
            "📝 Transcript"
        )

        if transcript.strip():

            st.text_area(
                "Generated Transcript",
                transcript.strip(),
                height=350
            )

        else:

            st.warning(
                "No speech was detected in the video."
            )


        # ==============================================
        # STEP 5 — FRAME EXTRACTION
        # ==============================================

        try:

            with st.spinner(
                "🖼️ Extracting representative video frames..."
            ):

                frame_extractor = FrameExtractor(
                    output_folder="temp/frames"
                )

                frame_paths = (
                    frame_extractor.extract_frames(
                        video_path,
                        interval=frame_interval
                    )
                )

            st.success(
                f"✅ {len(frame_paths)} frames extracted."
            )

        except Exception as error:

            st.error(
                "❌ Frame extraction failed."
            )

            st.exception(error)

            st.stop()


        # ==============================================
        # STEP 6 — DISPLAY EXTRACTED FRAMES
        # ==============================================

        st.subheader(
            "🖼️ Representative Video Frames"
        )

        if frame_paths:

            # Display maximum 8 frames
            # to keep Streamlit responsive.

            display_frames = frame_paths[:8]

            columns = st.columns(4)

            for index, frame_path in enumerate(
                display_frames
            ):

                with columns[index % 4]:

                    st.image(
                        frame_path,
                        caption=f"Frame {index + 1}",
                        use_container_width=True
                    )

        else:

            st.warning(
                "No frames were extracted."
            )


        # ==============================================
        # STEP 7 — VISUAL / VIDEO METADATA
        # ==============================================

        visual_context = f"""
VIDEO VISUAL INFORMATION

Number of representative frames:
{len(frame_paths)}

Frame sampling interval:
{frame_interval} frames

The representative frames were extracted
using OpenCV and are available to the application.

The current text-only language model does not
directly receive image pixels. Therefore, do not
invent visual objects or events that are not
supported by the supplied transcript.
"""


        # ==============================================
        # STEP 8 — GENERATE AI SUMMARY
        # ==============================================

        if transcript.strip():

            try:

                with st.spinner(
                    "🧠 Generating AI summary using DeepSeek-R1..."
                ):

                    summary = generate_summary(
                        transcript=transcript,
                        visual_context=visual_context,
                        summary_type=summary_type
                    )

                st.success(
                    "✅ AI summary generated successfully!"
                )

                st.subheader(
                    "📄 AI Summary"
                )

                st.write(
                    summary
                )

            except Exception as error:

                st.error(
                    "❌ Summary generation failed."
                )

                st.exception(error)

        else:

            st.warning(
                "Summary cannot be generated because "
                "no transcript was produced."
            )


        # ==============================================
        # STEP 9 — PROCESSING DETAILS
        # ==============================================

        st.subheader(
            "📊 Processing Details"
        )

        col1, col2, col3, col4 = st.columns(4)


        with col1:

            st.metric(
                "Video",
                video_name
            )


        with col2:

            st.metric(
                "Frames Extracted",
                len(frame_paths)
            )


        with col3:

            st.metric(
                "Audio",
                "Extracted"
            )


        with col4:

            st.metric(
                "LLM",
                "DeepSeek-R1 1.5B"
            )


        # ==============================================
        # FINAL STATUS
        # ==============================================

        st.success(
            "🎉 Video processing completed successfully."
        )

        st.info(
            "Processing uses local audio transcription, "
            "OpenCV-based representative frame extraction, "
            "and local LLM inference through Ollama."
        )