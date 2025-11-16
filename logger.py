import json
from datetime import datetime, timezone

class Logger:
    def __init__(self, path="events.json"):
        self.path = path
        self.events = []

    def log(self, event_type, data):
        self.events.append({
            "ts": datetime.now(timezone.utc).isoformat(),
            "type": event_type,
            "data": data
        })

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.events, f, indent=2)
