from speech import speak, listen
from wakeword import wait_for
from commands import handle
from brain import think
from config import ASSISTANT_NAME
import speech_recognition as sr

speak("parth online")

while True:
    try:
        print("Waiting...")
        if wait_for(ASSISTANT_NAME):
            speak("Yes sir")

            command = listen(timeout=8, phrase_time_limit=10)
            print("Command:", command)

            if not handle(command):
                reply = think(command)
                speak(reply)

    except sr.UnknownValueError:
        continue
    except sr.WaitTimeoutError:
        continue
    except KeyboardInterrupt:
        speak("Goodbye")
        break
