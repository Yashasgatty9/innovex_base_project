# backend/services/stt_service.py
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def transcribe_audio_file(file):
    """
    Transcribes an uploaded audio file using OpenAI Whisper.
    """
    audio_bytes = file.file.read()
    result = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_bytes
    )
    return result.text
