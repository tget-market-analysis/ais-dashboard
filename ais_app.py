import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="AIS Vessel Tracker",
    page_icon="🚢",
    layout="wide"
)

st.title("LNG AIS Vessel Tracker")

# Load existing HTML
html_file = "AIS Tracker Master.html"

with open(html_file, "r", encoding="utf-8") as f:
    html_content = f.read()

# Display Folium map
components.html(
    html_content,
    height=900,
    scrolling=True
)