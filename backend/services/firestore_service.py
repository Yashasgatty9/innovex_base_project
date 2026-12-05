# backend/services/firestore_service.py
import os
import json
from google.cloud import firestore
from google.oauth2 import service_account

_db = None


def init_firestore_from_env():
    """
    Initializes Firestore using:
    ✔ GOOGLE_CREDENTIALS (embedded JSON from .env)
    OR
    ✔ GOOGLE_APPLICATION_CREDENTIALS (path to a JSON file)
    OR
    ✔ fallback (no DB connection)
    """
    global _db

    # If already initialized, skip re-init
    if _db is not None:
        return _db

    try:
        creds_json = os.getenv("GOOGLE_CREDENTIALS")

        if creds_json:
            # 🔧 FIX: strip extra spaces/newlines before json.loads
            creds_dict = json.loads(creds_json.strip())

            creds = service_account.Credentials.from_service_account_info(creds_dict)
            _db = firestore.Client(credentials=creds, project=creds_dict.get("project_id"))
            print("🔥 Firestore initialized from GOOGLE_CREDENTIALS")
            return _db

        if os.getenv("GOOGLE_APPLICATION_CREDENTIALS"):
            _db = firestore.Client()
            print("🔥 Firestore initialized from GOOGLE_APPLICATION_CREDENTIALS file")
            return _db

        print("⚠ Firestore credentials missing → running without database.")
        _db = None
        return None

    except Exception as e:
        print("⚠ Firestore init error:", e)
        _db = None
        return None


def save_session(data: dict):
    """
    Saves a chat session or interaction to Firestore.
    This function NEVER crashes the backend.
    """
    global _db

    # Only initialize if it's not set
    if _db is None:
        init_firestore_from_env()

    if _db is None:
        print("⚠ Firestore disabled. Session NOT saved.")
        return False

    try:
        _db.collection("sessions").add(data)
        print("✔ Session saved to Firestore.")
        return True

    except Exception as e:
        print("⚠ Firestore save error:", e)
        return False
