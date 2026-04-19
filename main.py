from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Engine is running!"}

@app.get("/download")
def get_video_info(url: str):
    ydl_opts = {
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "title": info.get('title', 'Video Found'),
                "thumbnail": info.get('thumbnail'),
                "url": info.get('url'), 
                "duration": info.get('duration_string')
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
        
