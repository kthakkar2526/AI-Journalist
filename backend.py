from fastapi import FastAPI, HTTPException, File, Response
from fastapi.responses import FileResponse
import os
from pathlib import Path
from dotenv import load_dotenv

from models import NewsRequest
from utils import generate_broadcast_news, text_to_audio_elevenlabs_sdk, tts_to_audio
from news_scraper import NewsScraper
from reddit_scraper import scrape_reddit_topics

app = FastAPI()
load_dotenv()


@app.post("/generate-news-audio")
async def generate_news_audio(request: NewsRequest):
    try:
        news_data = None
        reddit_data = None
        
        print(f"Processing request for topics: {request.topics}")
        print(f"Source type: {request.source_type}")
        
        if request.source_type in ["news", "both"]:
            news_scraper = NewsScraper()
            news_result = await news_scraper.scrape_news(request.topics)
            print(f"News result: {news_result}")
            news_data = news_result  # This already contains the "news_analysis" key
        
        if request.source_type in ["reddit", "both"]:
            reddit_result = await scrape_reddit_topics(request.topics)
            print(f"Reddit result: {reddit_result}")
            reddit_data = reddit_result  # This already contains the "reddit_analysis" key

        print("Generating broadcast news...")
        news_summary = generate_broadcast_news(
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            news_data=news_data,
            reddit_data=reddit_data,
            topics=request.topics
        )
        
        print(f"Generated summary: {news_summary[:]}...")  # Show first 200 chars

        # Use the simpler gTTS instead of ElevenLabs for testing
        # You can switch back to ElevenLabs later once this is working
        audio_path = tts_to_audio(
            text=news_summary,
            language='en'
        )

        if audio_path and Path(audio_path).exists():
            with open(audio_path, "rb") as f:
                audio_bytes = f.read()

            return Response(
                content=audio_bytes,
                media_type="audio/mpeg",
                headers={"Content-Disposition": "attachment; filename=news-summary.mp3"}
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to generate audio file")
    
    except Exception as e:
        print(f"Error in generate_news_audio: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend:app",
        host="0.0.0.0",
        port=1234,
        reload=True
    )