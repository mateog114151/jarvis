import sys
import os
from .engine import JarvisEngine
from .tts import speak


def run_interactive():
    tone = os.environ.get("JARVIS_TONE", "neutral")
    eng = JarvisEngine(use_tts=True, tone=tone)
    print("Bienvenido a Jarvis. Escribe 'salir' para terminar.")
    while True:
        try:
            user_input = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user_input:
            continue
        if user_input.strip().lower() in {"salir", "exit", "quit"}:
            print("Hasta luego.")
            break
        resp = eng.respond(user_input)
        if resp:
            print(resp)
            speak(resp)
        else:
            print("No entendí eso. ¿Puedes reformular?")
            speak("No entendí eso. ¿Puedes reformular?")


def main():
    run_interactive()


if __name__ == "__main__":
    main()
