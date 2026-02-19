# AI Journalist App

An AI-powered news podcast generator that creates personalized audio news summaries by aggregating content from news articles and Reddit discussions.

## Overview

This app lets you select topics and automatically scrapes news sources and Reddit, processes the content with a local LLM, and generates a broadcast-quality audio summary you can listen to or download.

**Workflow:**
1. Enter one or more topics in the Streamlit UI
2. Choose your data sources: News, Reddit, or both
3. The backend scrapes content, summarizes it with an LLM, and converts it to speech
4. An MP3 audio file is returned for playback or download

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI + Uvicorn |
| LLM (local) | Ollama (llama3.2) |
| Agent framework | LangChain + LangGraph |
| Web scraping | BrightData API + BeautifulSoup4 |
| Reddit | PRAW / Reddit MCP |
| Text-to-speech | gTTS (primary), ElevenLabs (fallback) |
| Data validation | Pydantic |

## Project Structure

```
AI_JournalistApp/
├── backend.py          # FastAPI server with /generate-news-audio endpoint
├── frontend.py         # Streamlit UI
├── models.py           # Pydantic request/response models
├── news_scraper.py     # Google News scraper and LLM summarizer
├── reddit_scraper.py   # Reddit scraper via MCP + sentiment analysis
├── utils.py            # BrightData scraping, text cleaning, TTS utilities
├── ollama_model.py     # Ollama API wrapper
├── audio/              # Generated MP3 files (output directory)
└── .env                # API keys and environment config
```

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally with the `llama3.2` model pulled
- A [BrightData](https://brightdata.com/) account with a Web Unlocker zone
- (Optional) An [ElevenLabs](https://elevenlabs.io/) API key for higher-quality TTS

## Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd AI_JournalistApp
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables**

   Create a `.env` file in the project root:
   ```env
   BRIGHTDATA_API_TOKEN=your_brightdata_token
   WEB_UNLOCKER_ZONE=your_zone_name
   ELEVEN_API_KEY=your_elevenlabs_key   # optional
   ```

4. **Pull the Ollama model**
   ```bash
   ollama pull llama3.2
   ```

## Running the App

Start the backend and frontend in separate terminals:

```bash
# Terminal 1 — Backend
uvicorn backend:app --reload

# Terminal 2 — Frontend
streamlit run frontend.py
```

Open your browser to `http://localhost:8501`.

## API

The backend exposes a single endpoint:

### `POST /generate-news-audio`

**Request body:**
```json
{
  "topics": ["AI", "climate change"],
  "source": "both"   // "news" | "reddit" | "both"
}
```

**Response:** Returns an MP3 audio file (`audio/mpeg`).

## Output

Generated audio files are saved to the `audio/` directory with a timestamp in the filename (e.g., `news_summary_20260219_143022.mp3`).
