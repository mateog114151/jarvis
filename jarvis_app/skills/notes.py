from .base import Skill
from datetime import datetime


class NotesSkill(Skill):
    def can_handle(self, text: str) -> bool:
        t = (text or '').lower()
        return 'nota' in t or 'notas' in t

    def execute(self, text: str, engine) -> str:
        t = (text or '').lower()
        content = None
        if 'nota:' in t:
            content = text.split('nota:', 1)[1].strip()
        elif t.startswith('nota '):
            content = text[5:].strip()
        if content:
            engine.brain.setdefault('notes', []).append({
                'text': content,
                'time': datetime.now().isoformat()
            })
            try:
                engine._save_brain()
            except Exception:
                pass
            return f"Nota guardada: {content}"
        return "No pude extraer la nota. Usa 'nota: tu texto'."
