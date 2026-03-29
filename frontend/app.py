import streamlit as st

# MUST BE THE FIRST STREAMLIT COMMAND
st.set_page_config(
    page_title="AP Police - AI Voice FIR",
    page_icon="🚔",
    layout="wide",
    initial_sidebar_state="expanded"
)

import requests
import os
import json
from audio_recorder_streamlit import audio_recorder

# Initialization of global session state
if "api_url" not in st.session_state:
    st.session_state.api_url = "http://localhost:8000/api"

# Custom Global CSS for Premium Aesthetic
st.markdown("""
<style>
    :root {
        --primary-color: #1a365d;
        --secondary-color: #e2e8f0;
        --accent-color: #3182ce;
        --text-color: #2d3748;
    }
    
    .main {
        background-color: #f7fafc;
        color: var(--text-color);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* Typography */
    h1, h2, h3 {
        color: var(--primary-color) !important;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
    }

    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: white !important;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1A365D 0%, #2A4365 100%) !important;
        color: white !important;
    }
    
    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    
    /* Cards & Containers */
    .css-1r6slb0, .stCard {
        background: white;
        border-radius: 12px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
        padding: 2rem;
        margin-bottom: 2rem;
        border: 1px solid #edf2f7;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: var(--accent-color) !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 0.6rem 1.2rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 6px rgba(49, 130, 206, 0.2) !important;
    }
    
    .stButton > button:hover {
        background-color: #2b6cb0 !important;
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(49, 130, 206, 0.3) !important;
    }
</style>
""", unsafe_allow_html=True)

# Page Header
st.title("👮 Andhra Pradesh Police")
st.subheader("🎤 Voice Input")
st.markdown("### AI-Powered Voice FIR Assistant")

# Audio Recorder
audio_bytes = audio_recorder()

if audio_bytes:
    st.audio(audio_bytes, format="audio/wav")
    st.success("Audio recorded successfully!")

# Main Info Card
st.markdown("""
<div style="background-color: white; padding: 2rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-top: 2rem;">
    <h4 style="color: #2d3748;">Welcome to the Intelligent Citizen Portal</h4>
    <p style="font-size: 1.1rem; color: #4a5568;">
        Experience the future of automated, empathetic complaint intake. Please select an option from the sidebar to begin:
    </p>
    <ul style="font-size: 1.1rem; color: #4a5568; line-height: 1.8;">
        <li><b>🎙️ File a Complaint:</b> Interact with our Voice-AI to formally lodge an FIR in your native language.</li>
        <li><b>🔍 Track FIR:</b> Check the real-time status of your submitted complaint.</li>
        <li><b>🛡️ Admin Dashboard:</b> Secure access for Police Personnel to review and act on cases.</li>
    </ul>
</div>
""", unsafe_allow_html=True)