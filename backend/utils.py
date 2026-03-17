import os
import json
from datetime import datetime

def save_session(events, summary):
    date_str = datetime.now().strftime("%Y-%m-%d")
    session_id = events[0]["session_id"]

    path = f"sessions/{date_str}/session_{session_id}"
    os.makedirs(path, exist_ok=True)

    # raw data
    with open(f"{path}/events.json", "w") as f:
        json.dump(events, f, indent=4)

    # summary
    with open(f"{path}/frontend_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    print(f"Saved to {path}")