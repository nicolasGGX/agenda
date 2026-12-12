from datetime import datetime
import pytest
from agenda import sort_by_date, overlaps, find_conflicts
from event import Event


def test_sort_by_date():
    a = Event("Tutorial", datetime(2026, 12, 15, 8), datetime(2026, 12, 15, 10))
    b = Event("Lecture", datetime(2026, 12, 14, 14), datetime(2026, 12, 14, 16))
    c = Event("Lab", datetime(2026, 12, 14, 16), datetime(2026, 12, 14, 18))
    assert sort_by_date([c, a, b]) == [b, c, a]


def ev(start_hour, end_hour):
    return Event("event", datetime(2026, 12, 14, start_hour), datetime(2026, 12, 14, end_hour))


@pytest.mark.parametrize("a, b, expected", [
    (ev(1, 2), ev(3, 4), False),
    (ev(1, 3), ev(2, 4), True),
    (ev(1, 4), ev(2, 3), True),
    (ev(1, 2), ev(2, 3), False),
    (ev(1, 2), ev(1, 2), True),
])
def test_overlaps(a, b, expected):
    assert overlaps(a, b) == expected
    assert overlaps(b, a) == expected


@pytest.mark.parametrize("events, new_event, expected", [
    ([], ev(3, 4), []),
    ([ev(1, 2), ev(3, 4), ev(5, 6)], ev(7, 8), []),
    ([ev(1, 2), ev(3, 4), ev(5, 6)], ev(5, 8), [ev(5, 6)]),
    ([ev(1, 2), ev(3, 4), ev(5, 6)], ev(3, 8), [ev(3, 4), ev(5, 6)]),
])
def test_find_conflicts(events, new_event, expected):
    assert find_conflicts(events, new_event) == expected
