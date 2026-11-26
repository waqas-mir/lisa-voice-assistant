# 🎙️ Lisa — Python Voice Assistant

A hands-free desktop voice assistant. Say **"Lisa"**, give a command, and Lisa opens websites, plays music, reads the news, or answers any question using an LLM — and talks back.

![Python](https://img.shields.io/badge/python-3.9%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Tests](https://img.shields.io/badge/tests-pytest-brightgreen)

> 📹 **Demo:** _add your demo GIF/video here (`docs/demo.gif`)_

## ✨ Features

- **Wake word detection** – say "Lisa" (or "Hey Lisa") to activate
- **Speech-to-text** via Google Web Speech API
- **Text-to-speech** with natural gTTS voice, automatic offline fallback (pyttsx3)
- **Voice commands**: open sites, play songs, read headlines
- **AI fallback** – anything else goes to an OpenAI model, with short conversation memory
- **Fuzzy music search** – "play stealth mode" finds `stealth`
- **Graceful errors** – no crashes on silence, network loss, or missing API keys
- **Secrets in environment variables**, nothing hard-coded
- **Unit-tested** routing logic (no microphone needed)

## 🏗️ Architecture

```
Microphone ─▶ Listener (wake word + STT) ─▶ CommandRouter ─┬─▶ Open site / Play music (webbrowser)
                                                           ├─▶ News (NewsAPI)
                                                           └─▶ AI Assistant (OpenAI, with memory)
                                                                        │
                                          Speaker (gTTS / pyttsx3) ◀────┘
```

```
lisa-voice-assistant/
├── main.py              # entry point / main loop
├── music_library.json   # your songs: {"title": "url"}
├── lisa/
│   ├── config.py        # env-based settings
│   ├── speech.py        # Listener + Speaker
│   ├── commands.py      # command router
│   ├── ai.py            # LLM client + memory
│   ├── news.py          # NewsAPI client
│   └── music.py         # library + fuzzy search
└── tests/test_lisa.py
```

## 🚀 Setup

```bash
git clone https://github.com/<your-username>/lisa-voice-assistant.git
cd lisa-voice-assistant
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                 # then add your API keys
python main.py
```

**PyAudio troubleshooting:** Windows: `pip install pyaudio` usually works; macOS: `brew install portaudio` first; Linux: `sudo apt install portaudio19-dev`.

Keys: [OpenAI](https://platform.openai.com/api-keys) · [NewsAPI](https://newsapi.org/). Both are optional; features that need a missing key tell you so by voice.

## 🗣️ Example commands

| Say | Lisa does |
|---|---|
| "Lisa" → "open YouTube" | Opens YouTube |
| "Lisa" → "play skyfall" | Opens the song from your library |
| "Lisa" → "what's the news" | Reads the top 5 headlines |
| "Lisa" → "what is coding" | Answers using the LLM |
| "Lisa" → "goodbye" | Exits |

Add songs by editing `music_library.json`; add sites in `lisa/config.py` (`SITES`).

## 🧪 Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## 🗺️ Roadmap

- [ ] Offline wake word (Porcupine)
- [ ] Weather, reminders and timers
- [ ] Streaming LLM responses
- [ ] Plugin system for custom commands

## 📄 License

MIT — see [LICENSE](LICENSE).
