"""Speech input (wake word + commands) and speech output."""

import os
import tempfile
from typing import Optional

from . import config


def is_wake_word(heard: str) -> bool:
    """True if the wake word appears anywhere in what was heard ('Hey Lisa.' works)."""
    return config.WAKE_WORD in heard.lower()


class Speaker:
    """Natural-sounding gTTS voice with an offline pyttsx3 fallback."""

    def __init__(self) -> None:
        self._pygame = None
        self._gtts = None
        self._offline = None
        try:
            import pygame
            from gtts import gTTS

            pygame.mixer.init()
            self._pygame, self._gtts = pygame, gTTS
        except Exception:
            pass  # fall back to offline voice

    def _speak_offline(self, text: str) -> None:
        if self._offline is None:
            import pyttsx3

            self._offline = pyttsx3.init()
        self._offline.say(text)
        self._offline.runAndWait()

    def __call__(self, text: str) -> None:
        print(f"{config.ASSISTANT_NAME}: {text}")
        if self._gtts is None:
            self._speak_offline(text)
            return
        path = None
        try:
            with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
                path = tmp.name
            self._gtts(text).save(path)
            self._pygame.mixer.music.load(path)
            self._pygame.mixer.music.play()
            while self._pygame.mixer.music.get_busy():
                self._pygame.time.Clock().tick(10)
            self._pygame.mixer.music.unload()
        except Exception:  # e.g. offline -> gTTS fails
            self._speak_offline(text)
        finally:
            if path and os.path.exists(path):
                os.remove(path)


class Listener:
    def __init__(self) -> None:
        import speech_recognition as sr

        self._sr = sr
        self._recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            self._recognizer.adjust_for_ambient_noise(source, duration=1)

    def _listen(self, timeout: Optional[float], phrase_limit: Optional[float]) -> str:
        sr = self._sr
        try:
            with sr.Microphone() as source:
                audio = self._recognizer.listen(
                    source, timeout=timeout, phrase_time_limit=phrase_limit
                )
            return self._recognizer.recognize_google(audio)
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            return ""  # silence / unintelligible: not an error
        except sr.RequestError as exc:
            print(f"[speech service unavailable: {exc}]")
            return ""

    def listen_for_wake_word(self) -> str:
        return self._listen(timeout=3, phrase_limit=3)

    def listen_for_command(self) -> str:
        return self._listen(timeout=6, phrase_limit=10)
