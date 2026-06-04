import streamlit as st
import os

from src.audio_extractor import extract_audio
from src.transcriber import transcribe

st.set_page_config(
    page_title="AI Video Summarizer",
    layout="wide"
)

st.title("🎥 AI Video Summarizer")

uploaded_file = st.file_uploader(
    "Upload a Video",
    type=["mp4"]
)

if uploaded_file:

    os.makedirs("temp", exist_ok=True)

    video_path = os.path.join(
        "temp",
        uploaded_file.name
    )

    with open(video_path, "wb") as f:
        f.write(uploaded_file.read())

    st.video(video_path)

    if st.button("Generate Transcript"):

        audio_path = "temp/audio.wav"

        with st.spinner("Extracting Audio..."):

            extract_audio(
                video_path,
                audio_path
            )

        with st.spinner("Transcribing Audio..."):

            transcript = transcribe(
                audio_path
            )

        st.success("Transcript Generated Successfully!")

        st.subheader("Transcript")

        st.write(transcript)