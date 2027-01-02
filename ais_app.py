import streamlit as st
import streamlit.components.v1 as components
import os


st.set_page_config(
    page_title="LNG Vessel AIS Dashboard",
    layout="wide"
)

today = "30 Nov 2026"
st.markdown(f"""<h3 style='margin-bottom:5px'>LNG Vessel AIS Dashboard</h3><p style='font-size:14px; color:red; font-weight:bold; margin-top:0px;'>Data updated as of {today}</p>""",unsafe_allow_html=True)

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