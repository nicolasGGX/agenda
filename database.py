from datetime import datetime
from event import Event

def add_event(connection, event):
    cursor = connection.execute(
        "INSERT INTO events (name, start, end, location, description) VALUES (?, ?, ?, ?, ?)",
        (event.name, event.start.isoformat(), event.end.isoformat(), event.location, event.description)
    )
    connection.commit()
    return cursor.lastrowid


def load_events(connection):
    cursor = connection.execute(
        "SELECT name, start, end, location, description, id FROM events ORDER BY start"
    )

    rows = cursor.fetchall()
    return [Event(
                    name=name,
                    start=datetime.fromisoformat(start),
                    end=datetime.fromisoformat(end),
                    location=location,
                    description=description,
                    id=id
                )
                for name, start, end, location, description, id in rows]