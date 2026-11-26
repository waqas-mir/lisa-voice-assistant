"""LLM fallback with short conversation memory."""

from typing import Dict, List

from . import config

SYSTEM_PROMPT = (
    f"You are a virtual assistant named {config.ASSISTANT_NAME}, skilled in general tasks "
    "like Alexa and Google Assistant. Your replies are spoken aloud, so keep them short "
    "(one to three sentences) and avoid markdown or lists."
)


class AIError(Exception):
    pass


class Assistant:
    def __init__(self) -> None:
        self._client = None
        self._history: List[Dict[str, str]] = []

    def _get_client(self):
        if self._client is None:
            if not config.OPENAI_API_KEY:
                raise AIError("No OpenAI API key is configured.")
            try:
                from openai import OpenAI
            except ModuleNotFoundError as exc:
                raise AIError("Install the openai package: pip install openai") from exc
            self._client = OpenAI(api_key=config.OPENAI_API_KEY)
        return self._client

    def ask(self, prompt: str) -> str:
        client = self._get_client()
        self._history.append({"role": "user", "content": prompt})
        self._history = self._history[-config.MEMORY_TURNS:]
        try:
            completion = client.chat.completions.create(
                model=config.OPENAI_MODEL,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}, *self._history],
            )
        except Exception as exc:  # network, auth, rate limit...
            self._history.pop()
            raise AIError("I couldn't reach my AI brain right now.") from exc
        reply = (completion.choices[0].message.content or "").strip()
        self._history.append({"role": "assistant", "content": reply})
        return reply
