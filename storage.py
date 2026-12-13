from datetime import datetime
import json
from event import Event


def event_to_dict(event):
    return {
        "name": event.name,
        "start": event.start.isoformat(), 
        "end": event.end.isoformat(),
        "location": event.location,
        "description": event.description
    }


def event_from_dict(data):
    return Event(
        name=data["name"],
        start=datetime.fromisoformat(data["start"]),
        end=datetime.fromisoformat(data["end"]),
        location=data.get("location", ""),
        description=data.get("description", "")
    )


def save_agenda(events, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump([event_to_dict(event) for event in events], f, indent=2)


def load_agenda(path):
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as f:
        dicts = json.load(f)
    events = [event_from_dict(data) for data in dicts]

    return events