import os
import streamlit as st
if "caption_result" not in st.session_state:
    st.session_state.caption_result = ""
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.error("API key not found")
    st.stop()

client = genai.Client(api_key=API_KEY)
@st.cache_data 




def generate_caption(topic, tone, style, extra):

    prompt = f"""
    Create a POSTER TEXT only.

    Topic: {topic}
    Tone: {tone}
    Style: {style}
    Extra: {extra}

    Rules:
    - Caption must be MAX 8 words
    - Tagline must be MAX 6 words
    - No paragraphs
    - No explanations

    Output strictly:

    Caption: <headline>
    Tagline: <tagline>
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return response.text
