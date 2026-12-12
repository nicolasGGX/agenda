def get_start(event):
    return event.start


def sort_by_date(events):
    return sorted(events, key=get_start)


def overlaps(a, b):
    return not (a.end <= b.start or b.end <= a.start)


def find_conflicts(events, new_event):
    return [event for event in events if overlaps(event, new_event)]


def events_on_day(events, day):
    return [event for event in events if event.start.date() == day]