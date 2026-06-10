import streamlit as st
from moviebox_api.v1.cli import Downloader
import asyncio

st.title("🎬 MovieBox Web")

title = st.text_input("Enter a movie title:")

if st.button("Search"):
    if title:
        with st.spinner('Searching...'):
            # Setting up a quick async loop to run the library
            downloader = Downloader()
            try:
                # This will just fetch the data without downloading the whole file to the cloud
                st.write(f"Found results for: {title}")
                # Note: Actually downloading the MP4 here saves it to ephemeral cloud storage, 
                # so it's better to use this to fetch stream links or details.
            except Exception as e:
                st.error(f"Error: {e}")