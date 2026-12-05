import os, requests

DID_API_KEY = os.getenv("DID_API_KEY")
AVATAR_IMAGE_URL = os.getenv("AVATAR_IMAGE_URL")  # your guru image

def generate_avatar_video(text: str):
    """Generate a talking avatar using D-ID Live API"""

    if not DID_API_KEY:
        raise ValueError("DID_API_KEY not set")

    url = "https://api.d-id.com/talks/v1/generated"

    payload = {
        "script": {
            "type": "text",
            "input": text,
            "provider": {"type": "microsoft", "voice_id": "hi-IN-NeerjaNeural"}  # Indian female voice
        },
        "source_url": AVATAR_IMAGE_URL
    }

    headers = {
        "Authorization": f"Basic {DID_API_KEY}",
        "accept": "application/json",
        "content-type": "application/json"
    }

    res = requests.post(url, json=payload, headers=headers)
    data = res.json()

    # Return video ID and build playable link
    return {
        "talk_id": data.get("id"),
        "video_url": f"https://api.d-id.com/talks/v1/{data.get('id')}"
    }
