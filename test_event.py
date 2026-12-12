from datetime import datetime
import pytest
from event import validate_time_range, Event


def test_end_before_start():
    start = datetime(2026, 12, 21, 10, 0)
    end = datetime(2026, 12, 21, 8, 30)
    with pytest.raises(ValueError):
        validate_time_range(start, end)


def test_end_equals_start():
    start = datetime(2026, 12, 21, 10, 0)
    end = datetime(2026, 12, 21, 10, 0)
    with pytest.raises(ValueError):
        validate_time_range(start, end)


def test_end_after_start():
    start = datetime(2026, 12, 21, 8, 30)
    end = datetime(2026, 12, 21, 10, 0)
    validate_time_range(start, end)


def test_create_invalid_event():
    with pytest.raises(ValueError):
        Event("Lecture", datetime(2026, 12, 14, 10), datetime(2026, 12, 14, 8))
