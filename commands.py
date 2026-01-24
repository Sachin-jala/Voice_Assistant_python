import os
import webbrowser
import json
from speech import speak

COMMANDS_FILE = "learned_commands.json"

try:
    with open(COMMANDS_FILE) as f:
        learned = json.load(f)
except:
    learned = {}

def save():
    with open(COMMANDS_FILE, "w") as f:
        json.dump(learned, f, indent=2)

def handle(command):
    c = command.lower()

    if c in learned:
        os.system(learned[c])
        return True

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "shutdown" in c:
        speak("Shutting down")
        os.system("shutdown /s /t 5")

    elif "restart" in c:
        speak("Restarting")
        os.system("shutdown /r /t 5")

    elif c.startswith("learn"):
        # learn open calculator = calc
        try:
            phrase, cmd = c.replace("learn", "").split("=")
            learned[phrase.strip()] = cmd.strip()
            save()
            speak("Command learned")
        except:
            speak("Learning failed")

    else:
        return False

    return True
