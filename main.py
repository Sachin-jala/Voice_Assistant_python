import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary

# Initialize recognizer and speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif c.startswith("play"):
        song = " ".join(c.split(" ")[1:])
        if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Sorry, I can't find that song.")
    else:
        # TODO: integrate OpenAI here
        speak("I’m still learning to handle that command.")

if __name__ == "__main__":
    speak("Initializing parth...")

    while True:
        try:
            print("Listening for wake word...")
            with sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=2)
                command = recognizer.recognize_google(audio)

            if "parth" in command.lower():
                speak("Yes sir")
                print("Parth Active...")
                with sr.Microphone() as source:
                    audio = recognizer.listen(source, timeout=5)
                    command = recognizer.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except Exception as e:
            print("Error:", e)