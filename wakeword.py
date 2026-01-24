from speech import listen

def wait_for(name):
    try:
        text = listen(timeout=6, phrase_time_limit=4)
        return name in text.lower()
    except:
        return False
