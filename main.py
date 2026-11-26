"""Lisa - voice assistant entry point.  Run:  python main.py"""

from lisa import config
from lisa.commands import CommandRouter
from lisa.speech import Listener, Speaker, is_wake_word


def main() -> None:
    speak = Speaker()
    try:
        listener = Listener()
    except (ModuleNotFoundError, OSError) as exc:
        raise SystemExit(
            f"Microphone setup failed: {exc}\n"
            "Install dependencies with: pip install -r requirements.txt"
        )
    router = CommandRouter(speak)

    speak(f"Initializing {config.ASSISTANT_NAME}")
    print(f'Say "{config.WAKE_WORD}" to wake me up. Press Ctrl+C to quit.')
    try:
        while True:
            heard = listener.listen_for_wake_word()
            if not heard or not is_wake_word(heard):
                continue
            speak("Yes?")
            command = listener.listen_for_command()
            if not command:
                speak("I didn't catch that.")
                continue
            print(f"You: {command}")
            if any(w in command.lower() for w in config.EXIT_WORDS):
                speak("Goodbye!")
                break
            router.handle(command)
    except KeyboardInterrupt:
        print("\nBye!")


if __name__ == "__main__":
    main()
