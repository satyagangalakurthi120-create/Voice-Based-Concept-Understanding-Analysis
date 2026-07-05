import os
import streamlit as st
from streamlit_mic_recorder import mic_recorder

from modules.speech_to_text import speech_to_text
from modules.audio_features import extract_audio_features
from modules.feedback import evaluate_answer
from modules.database import create_database, save_evaluation
from modules.report_generator import generate_pdf
from modules.waveform import plot_waveform

# Create database
create_database()

st.set_page_config(
    page_title="Voice-Based Concept Understanding Analyzer",
    layout="wide"
)

st.title("🎤 Voice-Based Concept Understanding Analyzer")

st.write("Evaluate spoken answers using AI.")

topics = [
    "Python",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Structures",
    "Operating System"
]

topic = st.selectbox("Select Topic", topics)

st.markdown("---")

st.subheader("Record Your Answer")

audio = mic_recorder(
    start_prompt="🎙 Start Recording",
    stop_prompt="⏹ Stop Recording",
    key="voice"
)

if audio:

    os.makedirs("uploads", exist_ok=True)

    audio_path = "uploads/recording.wav"

    with open(audio_path, "wb") as f:
        f.write(audio["bytes"])

    st.success("Recording Saved Successfully!")

    st.audio(audio_path)

    with st.spinner("Analyzing your answer..."):

      transcript = speech_to_text(audio_path)

    st.subheader("Speech Transcript")
    st.write(transcript)

    audio_features = extract_audio_features(audio_path)

    score, feedback = evaluate_answer(
        topic,
        transcript
    )

    st.subheader("Overall Score")
    st.success(f"{score}/100")

    st.subheader("AI Evaluation")
    st.write(feedback)

    save_evaluation(
        topic,
        transcript,
        score,
        feedback
   )

    pdf_file = "reports/report.pdf"

    generate_pdf(
        topic,
        transcript,
        score,
        feedback,
        pdf_file
    )

    with open(pdf_file, "rb") as file:
       st.download_button(
          "📄 Download PDF Report",
           file,
           file_name="Voice_Report.pdf",
           mime="application/pdf"
           )

    plot = plot_waveform(audio_path)
    st.pyplot(plot)