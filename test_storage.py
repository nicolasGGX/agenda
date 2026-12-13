from datetime import datetime
import pytest

from storage import event_to_dict, event_from_dict, save_agenda, load_agenda
from event import Event



@pytest.mark.parametrize("location, description", [
    ("Room", "AAA"),
    ("", "")
])
def test_round_trip(location, description):
    event = Event("Lab", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18), location, description)
    assert event == event_from_dict(event_to_dict(event))


def test_event_to_dict():
    event = Event("Lab", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18), "Room", "AAA")
    expected = {
        "name" : "Lab",
        "start": "2026-12-14T16:00:00",
        "end": "2026-12-14T18:00:00",
        "location": "Room",
        "description":"AAA"
    }
    assert event_to_dict(event) == expected


def test_event_from_dict_missing_optional_fields():
    data = {
        "name" : "Lab",
        "start": "2026-12-14T16:00:00",
        "end": "2026-12-14T18:00:00"
    }
    expected = Event("Lab", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18))
    assert event_from_dict(data) == expected



@pytest.mark.parametrize("events", [
    [Event("A", datetime(2026, 12, 14, 15), datetime(2026, 12, 14, 17), "Room 1","Lab session"), 
      Event("B", datetime(2026, 12, 14, 17), datetime(2026, 12, 14, 19), "Room 2","Meeting")],
    []
])
def test_round_trip_load_and_save(events, tmp_path):
    path = tmp_path / "agenda.json"
    save_agenda(events, path)
    assert load_agenda(path) == events


def test_load_missing_file(tmp_path):
    path = tmp_path / "agenda.json"
    assert load_agenda(path) == []


def test_save_overwrites_previous_save(tmp_path):
    path = tmp_path / "agenda.json"
    a = Event("A", datetime(2026, 12, 14, 15), datetime(2026, 12, 14, 17), "Room 1","Lab session")
    b = Event("B", datetime(2026, 12, 14, 17), datetime(2026, 12, 14, 19), "Room 2","Lab feedback")
    c = Event("C", datetime(2026, 12, 14, 15), datetime(2026, 12, 14, 18), "Room 2","Meeting")
    save_agenda([a, b], path)
    save_agenda([c], path)
    assert load_agenda(path) == [c]