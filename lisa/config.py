"""Central configuration. Secrets are read from environment variables (or a .env file)."""

import os
from pathlib import Path

try:
    from dotenv import load_dotenv

    load_dotenv()
except ModuleNotFoundError:  # python-dotenv is optional
    pass

ASSISTANT_NAME = "Lisa"
WAKE_WORD = os.getenv("LISA_WAKE_WORD", "lisa").lower()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")
NEWS_COUNTRY = os.getenv("NEWS_COUNTRY", "in")
NEWS_LIMIT = int(os.getenv("NEWS_LIMIT", "5"))

MUSIC_LIBRARY_PATH = Path(__file__).resolve().parent.parent / "music_library.json"

# How many past messages the AI remembers (user + assistant turns).
MEMORY_TURNS = 6

SITES = {
    "google": "https://google.com",
    "youtube": "https://youtube.com",
    "facebook": "https://facebook.com",
    "linkedin": "https://linkedin.com",
    "github": "https://github.com",
}

EXIT_WORDS = ("stop listening", "goodbye", "exit", "quit", "shut down")
