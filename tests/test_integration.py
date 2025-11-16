import os
import json
from main import parser, risk, log

def test_system_creates_events_json():
    # main.py already ran on import
    assert os.path.exists("events.json")

    with open("events.json") as f:
        data = json.load(f)

    event_types = [e["type"] for e in data]
    assert "OrderCreated" in event_types
