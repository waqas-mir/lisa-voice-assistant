"""Music library loading and fuzzy song lookup."""

import difflib
import json
from pathlib import Path
from typing import Dict, Optional, Tuple


def load_library(path: Path) -> Dict[str, str]:
    try:
        with open(path, encoding="utf-8") as f:
            return {k.lower(): v for k, v in json.load(f).items()}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def find_song(query: str, library: Dict[str, str]) -> Optional[Tuple[str, str]]:
    """Return (title, url) for the best match, or None."""
    query = query.lower().strip()
    if not query:
        return None
    if query in library:
        return query, library[query]
    for title in library:  # partial match, e.g. "stealth mode" -> "stealth"
        if title in query or query in title:
            return title, library[title]
    close = difflib.get_close_matches(query, library.keys(), n=1, cutoff=0.6)
    return (close[0], library[close[0]]) if close else None
