try:
    import pyttsx3

    _ENGINE = pyttsx3.init()

    def speak(text: str):
        if not text:
            return
        _ENGINE.say(text)
        _ENGINE.runAndWait()
except Exception:
    _ENGINE = None

    def speak(text: str):
        # Fallback: print the text if TTS is unavailable
        if text:
            print("[TTS unavailable]" + text)
