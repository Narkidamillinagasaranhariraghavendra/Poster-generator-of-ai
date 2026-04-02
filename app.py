import streamlit as st
from ai_caption import generate_caption
from poster import create_poster
from google import genai
st.title("AI Poster Generator")

topic = st.text_input("Enter Event / Topic")
tone = st.selectbox("Tone", ["Funny", "Professional", "Motivational"])
style = st.selectbox("Style", ["Modern", "Minimal", "Vintage", "Neon"])
extra = st.text_area("Additional Details")
if st.button("Generate Caption"):
    try:
        st.session_state.caption_result = generate_caption(topic, tone, style, extra)
    except genai.errors.ClientError as e:
        if "RESOURCE_EXHAUSTED" in str(e):
            st.session_state.caption_result = "Caption: Stay creative\nTagline: Try again later"
        else:
            st.session_state.caption_result = f"Error: {e}"

st.text(st.session_state.caption_result)

if st.button("Generate Poster"):

    result = generate_caption(topic, tone, style, extra)

    st.subheader("AI Generated Content")
    st.write(result)

    poster = create_poster(result)

    st.image(poster)

    with open(poster, "rb") as f:
        st.download_button("Download Poster", f, file_name="poster.png")