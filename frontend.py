import streamlit as st
import requests


BACKEND_URL = "http://localhost:1234"  # Adjust this URL to your backend service

def main():
    st.title("Personal AI Journalist")

    # Initialize session state for topics if not already set
    if 'topics' not in st.session_state:
        st.session_state.topics = []
    
    # Sidebar for topic input
    with st.sidebar:
        st.header("Settings")
        source_type = st.selectbox(
            "Data Sources",
            options=["both", "news", "reddit"],
            format_func=lambda x: f" {x.capitalize()}" if x == "news" else f" {x.capitalize()}",
        )
    
    st.markdown("#### Topic Management")
    col1, col2 = st.columns([4, 1])
    with col1:
        new_topic = st.text_input("Enter a topic to analyze", placeholder="E.g. Artificial Intelligence")
    with col2:
        add_disabled = len(st.session_state.topics) >= 1 or not new_topic.strip()
        if st.button("Add", disabled=add_disabled):
            st.session_state.topics.append(new_topic.strip())
            st.rerun()
    
    # Add or remove topics functionality
    if st.session_state.topics:
        st.subheader("Selected Topic")
        for i, topic in enumerate(st.session_state.topics[:3]):
            cols = st.columns([4, 1])
            cols[0].markdown(f"{i + 1}. {topic}")
            if cols[1].button("Remove", key=f"remove_{i}"):
                del st.session_state.topics[i]
                st.rerun()
    
    # Analysis Control
    st.markdown("-----")
    st.subheader("Audio Generation")
    
    if st.button("Generate Summary", disabled=len(st.session_state.topics) == 0):
        if not st.session_state.topics:
            st.error("Please add a topic before generating a summary.")
        else:
            with st.spinner("Analyzing topics and Generating audio..."):
                try:
                    response = requests.post(
                        f"{BACKEND_URL}/generate-news-audio",
                        json={"topics": st.session_state.topics, "source_type": source_type}
                    )
                    if response.status_code == 200:
                        st.audio(response.content, format="audio/mpeg")
                        st.download_button(
                            "Download Summary",
                            data=response.content,
                            file_name="news-summary.mp3",
                            type="primary",
                        )
                    else:
                        handle_api_error(response)
                except requests.exceptions.ConnectionError:
                    st.error("Could not connect to the backend service. Please ensure it is running.")
                except Exception as e:
                    st.error(f"An error occurred while connecting to the backend: {e}")

def handle_api_error(response):
    try:
        error_detail = response.json().get("detail", "Unknown error")
        st.error(f"API Error: {response.status_code}: {error_detail}")
    except ValueError:
        st.error(f"Unexpected API Response: {response.text}")


if __name__ == "__main__":
    main()