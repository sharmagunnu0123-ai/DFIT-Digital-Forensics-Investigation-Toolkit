from pathlib import Path
from datetime import datetime, timezone
import os


def analyze_file_timeline(filepath):

    filepath = Path(filepath)

    if not filepath.is_file():
        raise FileNotFoundError("Evidence file not found")

    stats = filepath.stat()

    if os.name == "nt":
        created = getattr(
            stats, "st_birthtime", stats.st_ctime
        )
    else:
        created = getattr(stats, "st_birthtime", None)

    events = []

    timestamps = [
        ("File Created", created),
        ("File Modified", stats.st_mtime),
        ("File Accessed", stats.st_atime)
    ]

    for event_name, timestamp in timestamps:

        if timestamp is None:
            continue

        events.append({
            "Timestamp": datetime.fromtimestamp(timestamp, tz=timezone.utc),
            "Event": event_name,
            "Severity": "INFO",
            "Source": filepath.name,
            "Line Number": None
        })

    events.sort(key=lambda event: event["Timestamp"])

    return events


if __name__ == "__main__":

    print("\n--- DFIT FILE ACTIVITY TIMELINE ---\n")

    filepath = input(
        "Enter evidence file path: "
    ).strip().strip('"')

    try:

        events = analyze_file_timeline(filepath)

        print("\nTotal Events:", len(events))

        for event in events:

            print("\n------------------------------")

            for key, value in event.items():
                print(key, ":", value)

        print("\nFile timeline analysis completed!")

    except (OSError, ValueError) as error:

        print("Error:", error)