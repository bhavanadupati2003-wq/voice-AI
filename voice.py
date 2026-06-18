import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak now...")

        recognizer.energy_threshold = 300
        recognizer.pause_threshold = 1

        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="en-IN")
        print("You said:", text)
        return text

    except sr.UnknownValueError:
        return "Could not understand audio"

    except sr.RequestError as e:
        return f"Google API Error: {e}"

def speak(text):
    engine.say(text)
    engine.runAndWait()