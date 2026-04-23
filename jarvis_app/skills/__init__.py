from .notes import NotesSkill
from .reminders import RemindersSkill

_SKILLS = [NotesSkill(), RemindersSkill()]

def find_skill(text: str):
    """Return the first skill that can_handle the given text, or None."""
    for sk in _SKILLS:
        try:
            if sk.can_handle(text):
                return sk
        except Exception:
            continue
    return None
