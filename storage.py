from datetime import datetime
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
