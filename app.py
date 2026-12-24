import base64
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent

# ---- YOUR AUDIO: replace this file, or change the path ----
SONG = ROOT / "audio" / "song.mp3"
BPM = 92.6      # tempo of the song; the animation moves to this
OFFSET = 0.02   # seconds before the first beat

st.set_page_config(page_title="Merry Christmas", page_icon="⭐", layout="wide")
st.markdown(
    """<style>
    .stApp {background:#000}
    header, footer {display:none !important}
    .block-container {padding:0 !important; max-width:100% !important}
    iframe {height:100dvh !important; border:0}
    </style>""",
    unsafe_allow_html=True,
)

audio = ""
if SONG.exists():
    audio = "data:audio/mpeg;base64," + base64.b64encode(SONG.read_bytes()).decode()
else:
    st.warning(f"No song found at {SONG}. Playing the built-in beat instead.")

html = (ROOT / "nativity.html").read_text(encoding="utf-8")
html = (html.replace("__AUDIO__", audio)
            .replace("__BPM__", str(BPM))
            .replace("__OFFSET__", str(OFFSET)))

st.iframe(html, height=800)
