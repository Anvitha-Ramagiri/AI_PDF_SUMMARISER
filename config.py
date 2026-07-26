import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    UPLOAD_FOLDER = "uploads"
    OUTPUT_FOLDER = "outputs"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024