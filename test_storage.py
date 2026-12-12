from datetime import datetime
import pytest

from storage import event_to_dict, event_from_dict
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