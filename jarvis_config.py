import os
import json
import warnings


def _load_credentials():
    # Prefer environment variable path if provided
    path = os.environ.get("JARVIS_CREDENTIALS_PATH", "credentials.json")
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    # Fallback to template if present
    try:
        with open("credentials.template.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


CREDENTIALS = _load_credentials()

# Basic security reminder if secrets are present in the repo
if os.path.exists("credentials.json") or os.path.exists("token.json"):
    warnings.warn(
        "Secret credentials found in repository (credentials.json or token.json). Move to environment variables or a secure config.")
