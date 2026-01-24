import speech_recognition as sr
import pyttsx3
import config

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

engine = pyttsx3.init()
engine.setProperty("rate", 175)

def speak(text):
    print("parth:", text)
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5, phrase_time_limit=7):
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.6)
        audio = recognizer.listen(
            source,
            timeout=timeout,
            phrase_time_limit=phrase_time_limit
        )

    if config.USE_OFFLINE_MODE:
        return recognizer.recognize_sphinx(audio)
    return recognizer.recognize_google(audio)
