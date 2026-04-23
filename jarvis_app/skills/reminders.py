from .base import Skill
from datetime import datetime


class RemindersSkill(Skill):
    def can_handle(self, text: str) -> bool:
        t = (text or '').lower()
        return 'recordatorio' in t or 'recordatorios' in t or 'recordar' in t

    def execute(self, text: str, engine) -> str:
        t = (text or '').lower()
        content = None
        if 'recordatorio:' in t:
            content = text.split('recordatorio:', 1)[1].strip()
        elif t.startswith('recordatorio '):
            content = text[13:].strip()
        if content:
            engine.brain.setdefault('reminders', []).append({
                'text': content,
                'time': datetime.now().isoformat()
            })
            try:
                engine._save_brain()
            except Exception:
                pass
            return f"Recordatorio guardado: {content}"
        return "No pude extraer el recordatorio. Usa 'recordatorio: tu texto'."
