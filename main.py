import eel
from backend.command import *
from backend.feature import *


def start():
    eel.init("frontend")

    # Optional startup sound
    try:
        play_assistant_sound()
    except Exception as e:
        print("Sound Error:", e)

    try:
        eel.start(
            "index.html",
            mode="chrome",
            host="localhost",
            port=8000,
            block=True
        )

    except (SystemExit, KeyboardInterrupt):
        print("Jarvis terminated by user.")

    except Exception as e:
        print("Eel Error:", e)

    finally:
        print("Closing Jarvis...")