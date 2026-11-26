# LinkedIn post draft (attach your demo video, 30–60 sec)

🎙️ I built my own voice assistant in Python, and I'm calling her Lisa.

Say "Lisa" and she can:
• open websites
• play songs from my library
• read the latest news
• answer anything using an LLM, remembering the last few messages

What I learned building it:
→ Real speech is messy. Silence, "Hey Lisa." and background noise broke my first version, so I redesigned the wake-word handling to be tolerant.
→ Never hard-code API keys. Everything now lives in environment variables.
→ Separating the logic from audio I/O let me unit-test the command router without a microphone.

Stack: Python · SpeechRecognition · gTTS · pygame · OpenAI API · NewsAPI · pytest

Code + setup guide on GitHub: <your repo link>

What feature should Lisa learn next? 👇

#Python #AI #OpenAI #VoiceAssistant #SideProject #BuildInPublic
