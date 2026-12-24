import streamlit as st
import random

st.set_page_config(
    page_title="Merry Christmas",
    page_icon="⭐",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&display=swap');

.stApp {
    background: linear-gradient(
        180deg,
        #05091c 0%,
        #101b36 65%,
        #261a23 100%
    );
    color: #fff5d6;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 3rem;
}

.title {
    color: #f5d77b;
    font-family: 'Cormorant Garamond', serif;
    font-size: 65px;
    letter-spacing: 8px;
    text-align: center;
}

.subtitle {
    color: #c4c9dc;
    text-align: center;
    letter-spacing: 5px;
    font-size: 12px;
}

.star {
    color: #ffe58a;
    text-align: center;
    font-size: 75px;
    text-shadow: 0 0 15px #ffdb70, 0 0 40px #ffdb70;
}

.sky {
    color: #f5d77b;
    text-align: center;
    font-size: 20px;
    letter-spacing: 15px;
}

.verse {
    color: #f5d77b;
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
    text-align: center;
    font-size: 23px;
}

.art {
    color: #e7d8b1;
    font-family: monospace;
    font-size: 16px;
    line-height: 1.4;
    white-space: pre;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<p class="subtitle">A STORY OF HOPE • LOVE • SALVATION</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<h1 class="title">MERRY CHRISTMAS</h1>',
    unsafe_allow_html=True
)

# Star of Bethlehem
st.markdown(
    '<div class="star">✦</div>',
    unsafe_allow_html=True
)

# Night sky
stars = " ✧  ·  ✦  ⋆  ✧  ·  ✦  ⋆  ✧ "

st.markdown(
    f'<div class="sky">{stars}</div>',
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# Stable and manger
scene = r"""
                 /
                /  
               /____
              /      
             /________
            |          |
            |          |
            |    ✨    |
            |   _____  |
            |  | BABY | |
            |  | JESUS| |
            |__|______|_|
"""

st.markdown(
    f'<div class="art">{scene}</div>',
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# Bible verse
st.markdown("""
<div class="verse">
"For unto you is born this day in the city of David
a Saviour, which is Christ the Lord."
<br><br>
Luke 2:11
</div>
""", unsafe_allow_html=True)