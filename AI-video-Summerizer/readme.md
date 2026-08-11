# 🎥 AI-Powered Multi-Modal Video Summarizer

An AI-powered video summarization application built with Python and Streamlit.

The application accepts either an uploaded video or a YouTube URL, extracts audio for speech transcription, extracts representative video frames, and generates customizable summaries using a locally hosted DeepSeek-R1 model through Ollama.

## Features

- Upload local video files
- Download videos from YouTube URLs
- Audio extraction using MoviePy and FFmpeg
- Speech-to-text transcription using OpenAI Whisper
- Representative frame extraction using OpenCV
- Local LLM inference using Ollama
- DeepSeek-R1 1.5B summarization
- CPU-based inference
- Multiple summary formats:
  - Short
  - Paragraph
  - Bullet-point
  - Detailed
  - Timeline
- Streamlit web interface
- Project-local FFmpeg configuration

## Architecture

```text
Video / YouTube URL
        |
        v
   Local Video File
        |
        +-------------------+
        |                   |
        v                   v
  Audio Extraction     OpenCV Frames
        |                   |
        v                   v
     Whisper          Frame Metadata
        |                   |
        +---------+---------+
                  |
                  v
             Context
                  |
                  v
        Ollama / DeepSeek-R1
                  |
                  v
              Summary