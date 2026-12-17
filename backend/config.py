import os
from dotenv import load_dotenv

load_dotenv()

def _required(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

HINDSIGHT_API_KEY = os.getenv("HINDSIGHT_API_KEY", "").strip()
HINDSIGHT_BASE_URL = os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.ai").strip()
HINDSIGHT_BANK_PREFIX = os.getenv("HINDSIGHT_BANK_ID", "recallcx-demo").strip()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

def validate_hindsight() -> None:
    _required("HINDSIGHT_API_KEY")
    _required("HINDSIGHT_BANK_ID")

def validate_gemini() -> None:
    _required("GEMINI_API_KEY")
