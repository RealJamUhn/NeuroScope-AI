import streamlit as st
import tempfile, os
from llm.history import HistoryAgent
from llm.audioanalyze import AudioAgent
from llm.videoanalyze import VisionAgent
from llm.diagnosisagent import DiagnosisAgent
from utils.DSM5MCP import DSM5_ASD_DATA
from utils.audio_utils import extract_audio, get_timestamped_transcript, transcript_structure

history_agent = HistoryAgent()
audio_agent = AudioAgent()
video_agent = VisionAgent()
diagnosis_agent = DiagnosisAgent()

st.set_page_config(page_title="NeuroScope AI", layout="centered")

st.markdown("*⚠️DISCLAIMER* This tool should not be currently used as a substitute for professional medical advice")

st.title("NeuroScope AI 🧠: Autism Spectrum Disorder Diagnosis Tool")

age_input = st.number_input(
    "Enter the patient's age", value=None, step=1, placeholder=""
)

history_input = st.text_area(
    label="Enter the patient's behavioral, developmental, and medical history:",
    placeholder="e.g., Learned speech fundamentals at 5, could rarely keep eye contact, seizures during infancy...",
    height=200
)

video_file = st.file_uploader("Upload a patient video for behavioral analysis", type=["mp4", "mov", "avi", "webm"])

if video_file is not None:
    
    st.video(video_file)

if st.button("Submit For Diagnosis"):
    if age_input is None:
        st.warning("Please enter an age before submitting.")
    if not history_input.strip():
        st.warning("Please enter history before submitting.")
    if video_file is None:
        st.warning("Please upload a video before submiting.")
    
    if history_input.strip() and video_file is not None and age_input is not None:
        st.success("Submitted For Diagnosis.")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as f:
            f.write(video_file.getvalue())
            temp_video_path = f.name
        audio_path = None
        try:
            with st.spinner("Analyzing Medical History and Behavior"):
                history_analyze = history_agent.analyze(history_input)
            with st.spinner("Analyzing Visual Features"):
                video_analyze = video_agent.analyze(temp_video_path)
            with st.spinner("Extracting, Transcribing and Structuring Audio..."):
                audio_path = extract_audio(temp_video_path)
                transcript = transcript_structure(get_timestamped_transcript(audio_path)) if audio_path else ""
            with st.spinner("Analyzing Audible Features"):
                audio_analyze = audio_agent.analyze(transcript) if transcript else "No speech detected in the video."
            with st.spinner("Generating Final Diagnosis"):
                diagnose = diagnosis_agent.analyze(age_input, history_analyze, video_analyze, audio_analyze, DSM5_ASD_DATA)
            st.text_area("Diagnosis", diagnose, height=500)
        finally:
            for p in (temp_video_path, audio_path):
                if p and os.path.exists(p):
                    os.remove(p)
