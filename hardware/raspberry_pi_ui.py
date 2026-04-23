"""Skeleton for a physical Raspberry Pi UI for Jarvis.

This file provides a minimal scaffold for a hardware UI that can drive
the Jarvis engine. It is intentionally defensive: if hardware libraries
or GPIO are not available, it gracefully falls back to a console-based
interaction to allow development and testing on non-RPi machines.
"""

import sys
try:
    import RPi.GPIO as GPIO  # type: ignore
    HARDWARE_AVAILABLE = True
except Exception:
    HARDWARE_AVAILABLE = False

from jarvis_app.engine import JarvisEngine


class RaspberryUI:
    def __init__(self, engine: JarvisEngine):
        self.engine = engine
        self.setup()

    def setup(self):
        if HARDWARE_AVAILABLE:
            # Define pins for buttons (example)
            self.BUTTON_A = 17
            self.BUTTON_B = 27
            self.BUTTON_C = 22
            GPIO.setmode(GPIO.BCM)
            GPIO.setup(self.BUTTON_A, GPIO.IN, pull_up_down=GPIO.PUD_UP)
            GPIO.setup(self.BUTTON_B, GPIO.IN, pull_up_down=GPIO.PUD_UP)
            GPIO.setup(self.BUTTON_C, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        else:
            print("[Hardware UI] Modo consola activo (sin hardware).")

    def loop(self):
        if HARDWARE_AVAILABLE:
            try:
                while True:
                    if GPIO.input(self.BUTTON_A) == GPIO.LOW:
                        self._action_input()
                    if GPIO.input(self.BUTTON_B) == GPIO.LOW:
                        self._action_view_mem()
                    if GPIO.input(self.BUTTON_C) == GPIO.LOW:
                        self._action_view_notes()
            except KeyboardInterrupt:
                pass
            finally:
                GPIO.cleanup()
        else:
            # Simple console loop as fallback
            print("Usando interfaz de consola. Escribe 'salir' para terminar.")
            while True:
                s = input("> ")
                if s.lower() in {"salir", "exit"}:
                    break
                print(self.engine.respond(s))

    def _action_input(self):
        text = input("Entrada de Jarvis: ")
        print(self.engine.respond(text))

    def _action_view_mem(self):
        mem = self.engine.brain.get('memories', [])[-5:]
        print("Memorias recientes:")
        for m in mem:
            print(f"- {m.get('text','')} @ {m.get('time','')}" )

    def _action_view_notes(self):
        notes = self.engine.brain.get('notes', [])[-5:]
        print("Notas recientes:")
        for n in notes:
            print(f"- {n.get('text','')} @ {n.get('time','')}" )


def main():
    eng = JarvisEngine()
    ui = RaspberryUI(eng)
    ui.loop()


if __name__ == '__main__':
    main()
