import sqlite3
from datetime import datetime
from pathlib import Path

import pytest

from event import Event
from database import add_event, load_events, delete_event, update_event, EventNotFoundError

@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    connection.executescript(Path("schema.sql").read_text(encoding="utf-8"))
    yield connection
    connection.close()


def test_load_events_empty(connection):
    assert load_events(connection) == []


def test_add_then_load(connection):
    event = Event("Test", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12", "Important")

    event.id = add_event(connection, event)

    assert load_events(connection) == [event]


def test_load_events_sorted_by_start(connection):
    early = Event("A", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12-A", "Important-A")
    late = Event("B", datetime(2026, 12, 22, 14), datetime(2026, 12, 22, 16), "B12-B", "Important-B")

    late.id = add_event(connection, late)
    early.id = add_event(connection, early)

    assert load_events(connection) == [early, late]


def test_add_event_with_sql_in_name(connection):
    event = Event("x' or '1'='1", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12", "Important")

    event.id = add_event(connection, event)

    assert load_events(connection) == [event]


def test_delete_event(connection):
    first = Event("A", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12-A", "Important-A")
    second = Event("B", datetime(2026, 12, 22, 14), datetime(2026, 12, 22, 16), "B12-B", "Important-B")

    first.id = add_event(connection, first) 
    second.id = add_event(connection, second)

    delete_event(connection, first.id)    
    assert load_events(connection) == [second]


def test_update_event(connection):
    first = Event("A", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12-A", "Important-A")
    second = Event("B", datetime(2026, 12, 22, 14), datetime(2026, 12, 22, 16), "B12-B", "Important-B")

    first.id = add_event(connection, first)
    second.id = add_event(connection, second)

    first.name = "C"
    first.location = "B12-C"
    update_event(connection, first)
    assert load_events(connection) == [first, second]


def test_delete_unknown_event(connection):
    first = Event("A", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12-A", "Important-A")
    first.id = add_event(connection, first)

    with pytest.raises(EventNotFoundError):
        delete_event(connection, 999)

    assert load_events(connection) == [first]


def test_update_unknown_event(connection):
    first = Event("A", datetime(2026, 12, 22, 9), datetime(2026, 12, 22, 11), "B12-A", "Important-A")
    second = Event("B", datetime(2026, 12, 22, 14), datetime(2026, 12, 22, 16), "B12-B", "Important-B")

    first.id = add_event(connection, first)

    with pytest.raises(EventNotFoundError):
        update_event(connection, second)

    assert load_events(connection) == [first]