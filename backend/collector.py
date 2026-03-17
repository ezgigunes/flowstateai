import time
import random

def collect_events(duration):
    events = []
    start_time = time.time()
    session_id = int(start_time)

    while time.time() - start_time < duration:
        event = {
            "session_id": session_id,
            "event_type": random.choice(["keyboard", "mouse"]),
            "timestamp": time.time(),
            "value": random.randint(1, 100)
        }
        events.append(event)
        time.sleep(0.1)

    return events