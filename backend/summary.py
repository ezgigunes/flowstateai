def generate_summary(events):
    total_events = len(events)
    keyboard_events = sum(1 for e in events if e["event_type"] == "keyboard")
    mouse_events = sum(1 for e in events if e["event_type"] == "mouse")

    if total_events == 0:
        return {}

    duration = events[-1]["timestamp"] - events[0]["timestamp"]

    summary = {
        "total_events": total_events,
        "keyboard_events": keyboard_events,
        "mouse_events": mouse_events,
        "duration_seconds": duration,
        "event_density": total_events / duration if duration > 0 else 0,
        "keyboard_ratio": keyboard_events / total_events,
        "mouse_ratio": mouse_events / total_events
    }

    return summary