import streamlit as st
from moviebox_api.v1 import MovieAuto
import asyncio
import os

st.title("🎬 MovieBox Search & Download")

title = st.text_input("Enter a movie title:")

# Wrap the async library in a function
async def fetch_movie(movie_title):
    auto = MovieAuto()
    # MovieAuto automatically searches and processes the best match
    return await auto.run(movie_title)

if st.button("Search"):
    if title:
        with st.spinner(f"Searching and fetching '{title}'... This might take a few minutes depending on the file size!"):
            try:
                # Run the async function
                movie_file, subtitle_file = asyncio.run(fetch_movie(title))
                
                st.success("Success!")
                
                # Check if the movie file was successfully saved to the cloud server
                if movie_file and os.path.exists(movie_file.saved_to):
                    st.write(f"**Found:** {os.path.basename(movie_file.saved_to)}")
                    
                    # Create a button for you to download it from the web UI
                    with open(movie_file.saved_to, "rb") as file:
                        st.download_button(
                            label="⬇️ Download Movie File",
                            data=file,
                            file_name=os.path.basename(movie_file.saved_to),
                            mime="video/mp4"
                        )
                
                # Check if subtitles were found
                if subtitle_file and os.path.exists(subtitle_file.saved_to):
                    with open(subtitle_file.saved_to, "rb") as file:
                        st.download_button(
                            label="⬇️ Download Subtitles",
                            data=file,
                            file_name=os.path.basename(subtitle_file.saved_to)
                        )
                        
            except Exception as e:
                st.error(f"An error occurred: {e}")
