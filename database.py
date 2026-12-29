from datetime import datetime
from event import Event


class EventNotFoundError(Exception):
    pass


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
                    id=event_id
                )
                for name, start, end, location, description, event_id in rows]


def delete_event(connection, event_id):    
    cursor = connection.execute("DELETE FROM events WHERE id = ?", (event_id,))
    connection.commit()
    if cursor.rowcount == 0:
        raise EventNotFoundError(f"No event with id {event_id}")


def update_event(connection, event):
    cursor = connection.execute("UPDATE events SET (name, start, end, location, description) = (?, ?, ?, ?, ?) WHERE id = ?",
                       (event.name, event.start.isoformat(), event.end.isoformat(), event.location, event.description, event.id))
    connection.commit()
    if cursor.rowcount == 0:
        raise EventNotFoundError(f"No event with id {event.id}")
    