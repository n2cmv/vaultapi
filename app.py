import streamlit as st
import asyncio
from moviebox_api.v1 import (
    DownloadableMovieFilesDetail,
    MovieDetails,
    Search,
    Session,
    SubjectType,
)

st.set_page_config(page_title="MovieBox Streamer", page_icon="🍿")
st.title("🍿 Local MovieBox Streamer")
st.write("Search for a movie to generate direct, local IP-bound streaming links.")

# Async function to handle the API calls
async def fetch_movie_links(movie_title: str):
    client_session = Session()
    
    # 1. Search for the movie
    search = Search(client_session, query=movie_title, subject_type=SubjectType.MOVIES)
    search_results = await search.get_content_model()
    
    if not search_results.items:
        return None, None
        
    target_movie = search_results.first_item
    
    # 2. Get movie details
    target_movie_details_instance = MovieDetails(target_movie, client_session)
    target_movie_details_model = await target_movie_details_instance.get_content_model()
    
    # 3. Fetch downloadable files metadata (this contains the URLs)
    downloadable_files = DownloadableMovieFilesDetail(
        client_session, target_movie_details_model
    )
    downloadable_files_detail = await downloadable_files.get_content_model()
    
    return target_movie, downloadable_files_detail

# UI Elements
title = st.text_input("Enter a movie title (e.g., Avatar):")

if st.button("Search & Get Links"):
    if title:
        with st.spinner(f"Fetching streaming links for '{title}'..."):
            try:
                # Run the async extraction
                movie, files_detail = asyncio.run(fetch_movie_links(title))
                
                if movie and files_detail:
                    st.success(f"**Found:** {movie.title} ({movie.year})")
                    
                    # Extract the best quality media file URL
                    best_media_file = files_detail.best_media_file
                    
                    st.markdown("### 🎥 Stream Link")
                    st.write(f"**Quality:** {best_media_file.real_quality}")
                    # Provide a clickable markdown link
                    st.markdown(f"[👉 Click here to open video stream]({best_media_file.url})")
                    
                    # Extract English subtitles if available
                    english_subtitle = files_detail.english_subtitle_file
                    if english_subtitle:
                        st.markdown("### 📝 Subtitles")
                        st.markdown(f"[👉 Click here to download English Subtitles]({english_subtitle.url})")
                        
                else:
                    st.warning("No movies found. Try a different title.")
                    
            except Exception as e:
                st.error(f"An error occurred: {e}")
