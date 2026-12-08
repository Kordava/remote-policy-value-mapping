"""Remote Policy Value Mapping."""
import argparse
import json
import sys
from pathlib import Path
DEFAULTS = {"overlayEnabled": True, "idleTimeout": 300, "title": "Training", "tone": "neutral"}
FIELDS = {"show_overlay": "overlayEnabled", "idle_seconds": "idleTimeout",
          "display_title": "title", "audio_tone": "tone"}


def run(profile):
    """Apply explicitly present profile fields and report the name mapping."""
    settings = DEFAULTS.copy()
    explicit = {}
    for incoming, value in profile.items():
        name = FIELDS[incoming]
        if type(value) is not type(DEFAULTS[name]):
            raise ValueError(f"incorrect type for {incoming}")
        settings[name] = value
        explicit[incoming] = name
    return {"settings": settings, "explicit": explicit}


def main():
    """Read one JSON scenario and print its result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
