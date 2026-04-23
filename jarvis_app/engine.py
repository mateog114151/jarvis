import json
import os
import random
from datetime import datetime

from .responses import select_response


BRAINFN = None
BRAINFO = None


class JarvisEngine:
    def __init__(self, brain_path=None, name="Jarvis", use_tts=False, tone="neutral"):
        self.name = name
        self.use_tts = use_tts
        self.tone = tone or 'neutral'
        self.brain_path = brain_path or os.path.join(os.getcwd(), 'jarvis_brain.json')
        self._load_brain()

    def _load_brain(self):
        if os.path.exists(self.brain_path):
            try:
                with open(self.brain_path, 'r', encoding='utf-8') as f:
                    self.brain = json.load(f)
            except Exception:
                self.brain = {"memories": []}
        else:
            self.brain = {"memories": []}

    def _save_brain(self):
        try:
            with open(self.brain_path, 'w', encoding='utf-8') as f:
                json.dump(self.brain, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def remember(self, text):
        if not text:
            return False
        self.brain.setdefault("memories", []).append({"text": text, "time": datetime.now().isoformat()})
        self._save_brain()
        return True

    def respond(self, input_text):
        txt = (input_text or '').strip().lower()
        # Basic keyword-based intents
        if any(g in txt for g in ["hola", "buenos", "saludo", "ey"]):
            return select_response('greet', tone=self.tone)
        if any(k in txt for k in ["hora", "tiempo", "clock"]):
            return select_response('time', tone=self.tone)
        if any(k in txt for k in ["gracias", "gracias por"]):
            return select_response('thanks', tone=self.tone)
        if 'recuerda' in txt or 'remember' in txt:
            # naive extraction after palabra 'recuerda'
            parts = input_text.split('recuerda', 1)
            if len(parts) > 1:
                to_remember = parts[1].strip()
                if self.remember(to_remember):
                    return f"He guardado eso para ti: {to_remember}"
        if 'recuerdo' in txt or 'recuerdos' in txt:
            # memory recall: show last memories
            mems = self.brain.get('memories', [])[-5:]
            if mems:
                textos = [m.get('text','') for m in mems]
                return "Recuerdos: " + " | ".join(textos)
        # Check skills (plugins) if any can handle this input
        try:
            from . import skills as _skills
            skill = getattr(_skills, 'find_skill', None)
            if skill:
                sk = skill(txt)
                if sk:
                    out = sk.execute(input_text, self)
                    if out:
                        return out
        except Exception:
            pass
        # Default generic response
        return select_response('default', tone=self.tone)
