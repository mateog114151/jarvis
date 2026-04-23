import json
import os
import shutil

from jarvis_app.engine import JarvisEngine


def run():
    brain_test = "jarvis_brain_test.json"
    # backup existing brain if any
    backup = None
    if os.path.exists(brain_test):
        with open(brain_test, 'r', encoding='utf-8') as f:
            backup = json.load(f)
        # remove to start fresh
        os.remove(brain_test)

    eng = JarvisEngine(brain_path=brain_test, tone='neutral')
    ok = True

    # Test 1: greeting response
    r1 = eng.respond("hola Jarvis")
    if not isinstance(r1, str) or not r1:
        ok = False
        print("[FAIL] Greeting response missing")

    # Test 2: remember memory
    try:
        eng.remember("prueba de prueba")
        memories = eng.brain.get("memories", [])
        if not any(m.get("text") == "prueba de prueba" for m in memories):
            ok = False
            print("[FAIL] Memory not saved")
    except Exception:
        ok = False
        print("[FAIL] Memory save raised exception")

    # Test 3: notes via notes skill
    r3 = eng.respond("nota: prueba de nota")
    if not isinstance(r3, str) or "Nota guardada" not in r3:
        ok = False
        print("[FAIL] Note skill did not save or respond correctly")
    else:
        notes = eng.brain.get("notes", [])
        if not notes or notes[-1].get("text") != "prueba de nota":
            ok = False
            print("[WARN] Note not found in brain after save")

    # Test 4: reminders via reminders skill
    r4 = eng.respond("recordatorio: compra leche")
    if not isinstance(r4, str) or "Recordatorio guardado" not in r4:
        ok = False
        print("[FAIL] Reminders skill did not save or respond correctly")
    else:
        rems = eng.brain.get("reminders", [])
        if not rems or rems[-1].get("text") != "compra leche":
            ok = False
            print("[WARN] Reminder not found in brain after save")

    # Cleanup: restore previous brain snapshot if any
    try:
        if backup is not None:
            with open(brain_test, 'w', encoding='utf-8') as f:
                json.dump(backup, f, indent=2, ensure_ascii=False)
        else:
            if os.path.exists(brain_test):
                os.remove(brain_test)
    except Exception:
        pass

    if ok:
        print("[PASS] ejecutar pruebas de funcionamiento. Todo OK.")
    else:
        print("[PARTIAL] pruebas completadas con advertencias o fallos.")


if __name__ == '__main__':
    run()
