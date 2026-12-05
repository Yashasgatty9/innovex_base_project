import os, json, logging
from dotenv import load_dotenv

# 👇 Load .env specifically from backend folder
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 👇 FIXED IMPORT PATHS
from services.openai_service import ask_openai
from services.stt_service import transcribe_audio_file
from services.avatar_service import generate_avatar_video
from services.art_service import generate_art
from services.firestore_service import init_firestore_from_env, save_session

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("living-ai-backend")

# Init Firestore from env (reads GOOGLE_CREDENTIALS)
init_firestore_from_env()

app = FastAPI(title="Living AI Ancestors API")

# 👇 CORRECT CORS USAGE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend URL after deploy
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ========== DATA MODELS ==========
class AskReq(BaseModel):
    user_text: str

# ========== ROUTES ==========

@app.get("/")
def root():
    return {"ok": True, "message": "Living AI Ancestors backend"}

@app.post("/ask")
def ask(req: AskReq):
    try:
        logger.info("Received ask: %s", req.user_text[:80])
        answer = ask_openai(req.user_text)

        # Generate avatar video (meta or url)
        video_meta = generate_avatar_video(answer)

        # Save to Firestore
        save_session({"prompt": req.user_text, "answer": answer, "video_meta": video_meta})
        return {"answer": answer, "video_meta": video_meta}
    except Exception as e:
        logger.exception("Ask error")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/transcribe")
def transcribe(file: UploadFile = File(...)):
    try:
        text = transcribe_audio_file(file)
        return {"text": text}
    except Exception as e:
        logger.exception("Transcribe error")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generate-image")
def generate_image(prompt: str = "Warli style painting of a dancing couple, white strokes on ochre background"):
    try:
        url = generate_art(prompt)
        return {"image_url": url}
    except Exception as e:
        logger.exception("Generate image error")
        raise HTTPException(status_code=500, detail=str(e))

# 👇 TEST FIRESTORE CONNECTION
@app.get("/test-db")
def test_db():
    try:
        save_session({"test": "Firestore Working!"})
        return {"status": "success", "message": "Saved to Firestore!"}
    except Exception as e:
        logger.exception("DB Test Error")
        raise HTTPException(status_code=500, detail=str(e))
