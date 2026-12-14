import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Live shopping Swarovski · Mercado Libre", page_icon="💎", layout="wide")
st.markdown("<style>.block-container{padding-top:1rem;max-width:1400px}</style>", unsafe_allow_html=True)

with open("index.html", encoding="utf-8") as f:
    components.html(f.read(), height=2400, scrolling=True)
