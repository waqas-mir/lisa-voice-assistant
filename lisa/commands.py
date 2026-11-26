"""Command routing: maps what the user said to an action."""

import webbrowser
from typing import Callable, Optional

from . import config, music
from .ai import AIError, Assistant
from .news import NewsError, fetch_headlines

Speak = Callable[[str], None]


class CommandRouter:
    def __init__(self, speak: Speak, assistant: Optional[Assistant] = None) -> None:
        self.speak = speak
        self.assistant = assistant or Assistant()
        self.library = music.load_library(config.MUSIC_LIBRARY_PATH)

    def handle(self, command: str) -> None:
        text = command.lower().strip()
        if not text:
            return
        if text.startswith("open "):
            self._open_site(text.removeprefix("open ").strip())
        elif text.startswith("play "):
            self._play(text.removeprefix("play ").strip())
        elif "news" in text or "headlines" in text:
            self._news()
        else:
            self._ask_ai(command)

    def _open_site(self, name: str) -> None:
        url = config.SITES.get(name)
        if url:
            webbrowser.open(url)
            self.speak(f"Opening {name}")
        else:
            self.speak(f"I don't know how to open {name}")

    def _play(self, query: str) -> None:
        match = music.find_song(query, self.library)
        if match:
            title, url = match
            webbrowser.open(url)
            self.speak(f"Playing {title}")
        else:
            self.speak(f"I couldn't find {query} in your library")

    def _news(self) -> None:
        try:
            headlines = fetch_headlines(
                config.NEWS_API_KEY, config.NEWS_COUNTRY, config.NEWS_LIMIT
            )
        except NewsError as exc:
            self.speak(str(exc))
            return
        if not headlines:
            self.speak("I couldn't find any headlines.")
        for title in headlines:
            self.speak(title)

    def _ask_ai(self, prompt: str) -> None:
        try:
            self.speak(self.assistant.ask(prompt))
        except AIError as exc:
            self.speak(str(exc))
