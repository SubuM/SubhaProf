import streamlit as st
import json
from streamlit_timeline import timeline
import os

# Set up page configuration
st.set_page_config(page_title="Subhadip Mandal's Profile", layout='wide')

# Hide Streamlit footer and menu
hide_st_style = """
                <style>
                #MainMenu {visibility: hidden;}
                footer {visibility: hidden;}
                </style>
                """
st.markdown(hide_st_style, unsafe_allow_html=True)

# Sidebar content
with st.sidebar:
    st.markdown("# Sidebar content")

st.subheader('Project Timeline')

# Load timeline data and render it
with st.spinner(text="Building timeline..."):
    try:
        # Load JSON data
        with open('./timeline.json', 'r') as f:
            data = json.load(f)  # Load and parse JSON data
            st.write(data)  # Display data for debugging
            timeline(data, height=500)  # Render the timeline
    except Exception as e:
        st.error(f"Error loading timeline: {e}")
