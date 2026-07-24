import time
import pyttsx3
import speech_recognition as sr
import eel
import traceback


# Text-to-Speech

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 174)

def speak(text):
    # text = str(text)

    # # engine = pyttsx3.init('sapi5')
    # # voices = engine.getProperty('voices')
    # # engine.setProperty('voice', voices[0].id)
    # # engine.setProperty('rate', 174)

    # eel.DisplayMessage(text)
    # engine.say(text)
    # engine.runAndWait()
    # eel.receiverText(text)
    try:
        text = str(text)

        print("Speaking:", text)

        # Update UI
        eel.DisplayMessage(text)
        eel.receiverText(text)

        # Speak
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print("Speak Error:", e)



# Speech Recognition
def takecommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("I'm listening...")
        eel.DisplayMessage("I'm listening...")

        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)

        audio = r.listen(source, timeout=10, phrase_time_limit=12)

    try:
        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")

        query = r.recognize_google(audio, language='en-US')

        print(f"User said: {query}")
        eel.DisplayMessage(query)

        return query.lower()

    except Exception as e:
        print("Speech Recognition Error:", e)
        return None


@eel.expose
def takeAllCommands(message=1):

    if message == 1:
        query = takecommand()

        if not query:
            speak("I didn't hear anything.")
            return

        eel.senderText(query)

    else:
        query = str(message).lower()
        eel.senderText(query)

    try:

        print("DEBUG QUERY:", query)

        # OPEN COMMANDS
        if "open" in query:
            print("OPEN BRANCH")

            from backend.feature import openCommand
            openCommand(query)

        # YOUTUBE COMMANDS
        elif "on youtube" in query:
            print("YOUTUBE BRANCH")

            from backend.feature import PlayYoutube
            PlayYoutube(query)

        # GEMINI COMMANDS
        else:
            print("GEMINI BRANCH")

            from backend.feature import geminai
            response = geminai(query)

            print("Gemini Response:", response)

    except Exception as e:
        print(f"An error occurred: {e}")
        traceback.print_exc()

        speak("Something went wrong.")

    eel.ShowHood()