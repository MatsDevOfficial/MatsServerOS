import json
from pathlib import Path

STATE_FILE = Path("/state/state.json")

def load_state():
    if not STATE_FILE.exists():
        return{}

    with open(STATE_FILE, "r") as f:
        return json.load(f)


def save_state(state):
    STATE_FILE.parent.mkdir(exist_ok=True)

    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)