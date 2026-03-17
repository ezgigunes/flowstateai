import argparse
from collector import collect_events
from summary import generate_summary
from utils import save_session

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=int, default=10)
    args = parser.parse_args()

    print("Collecting events...")
    events = collect_events(args.duration)

    print("Generating summary...")
    summary = generate_summary(events)

    print("Saving session...")
    save_session(events, summary)

    print("Done ✅")

if __name__ == "__main__":
    main()