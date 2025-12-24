import streamlit as st
import json
from streamlit_timeline import timeline

# Set up the page
st.set_page_config(page_title="Timeline Example", layout="wide")

# Hide Streamlit footer and menu
hide_st_style = """
                <style>
                #MainMenu {visibility: hidden;}
                footer {visibility: hidden;}
                </style>
                """
st.markdown(hide_st_style, unsafe_allow_html=True)

# Load timeline data
try:
    with open('./timeline.json', 'r') as f:
        data = json.load(f)  # Load and parse the JSON data

    # Debug: Display the raw data to check structure
    st.write("Raw Timeline Data:")
    st.json(data)

    # Ensure that we're accessing the correct 'events' key
    events_data = data.get('events', [])  # Access events from the loaded JSON

    # Check if the structure of the data is correct
    if isinstance(events_data, list) and events_data:
        st.write("Data is in the correct format. Rendering timeline...")
        # Call the timeline function to render the timeline
        timeline(events_data, height=500)
    else:
        st.error("Error: Timeline data is not in the correct format. Please check the JSON structure.")

except Exception as e:
    st.error(f"Error loading timeline data: {e}")
