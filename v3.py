import streamlit as st
from streamlit_timeline import timeline

# Example of correct data format for the timeline
sample_data = [
    {
        "start_date": {"year": "2023", "month": "01", "day": "01"},
        "end_date": {"year": "2023", "month": "01", "day": "02"},
        "headline": "Event 1",
        "text": "This is the first event."
    },
    {
        "start_date": {"year": "2023", "month": "03", "day": "01"},
        "end_date": {"year": "2023", "month": "03", "day": "02"},
        "headline": "Event 2",
        "text": "This is the second event."
    }
]

# Render the timeline with the sample data
st.subheader("Sample Timeline")
timeline(sample_data, height=500)
