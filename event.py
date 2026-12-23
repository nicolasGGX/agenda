from dataclasses import dataclass
from datetime import datetime


def validate_time_range(start, end):
    if start >= end:
        raise ValueError("Invalid time range: start must be before end")


@dataclass
class Event:
    name: str
    start: datetime
    end: datetime
    location: str = ""
    description: str = ""
    id: int | None = None

    def __post_init__(self):
        validate_time_range(self.start, self.end)
