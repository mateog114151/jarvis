class Skill:
    def can_handle(self, text: str) -> bool:
        """Return True if this skill can handle the given text."""
        return False

    def execute(self, text: str, engine) -> str:
        """Execute the skill action based on input text and engine context."""
        return ""
