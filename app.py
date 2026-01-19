import streamlit as st
import requests

# Securely get the token from Hugging Face secrets
HF_TOKEN = st.secrets["HF_TOKEN"]
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

# AI Models (Free Tier)
STT_MODEL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3"
SUMM_MODEL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

st.title("🎓 AI Lecture Assistant")

uploaded_file = st.file_uploader("Upload Audio", type=["mp3", "wav"])

if uploaded_file and st.button("Process Lecture"):
    with st.spinner("Step 1: Transcribing..."):
        audio_data = uploaded_file.read()
        stt_response = requests.post(STT_MODEL, headers=headers, data=audio_data).json()
        transcript = stt_response.get("text", "Error in transcription.")
    
    st.subheader("📝 Transcript")
    st.write(transcript)

    with st.spinner("Step 2: Summarizing..."):
        summ_response = requests.post(SUMM_MODEL, headers=headers, json={"inputs": transcript}).json()
        summary = summ_response[0].get("summary_text", "Error in summary.")
        
    st.subheader("💡 Study Summary")
    st.success(summary)