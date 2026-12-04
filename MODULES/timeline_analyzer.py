from datetime import datetime
from pathlib import Path


def analyze_timeline(filepath):

    events = []

    with open(filepath, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            parts = line.split(maxsplit=2)

            if len(parts) < 3:
                continue

            try:

                timestamp = datetime.strptime(
                    parts[0] + " " + parts[1],
                    "%Y-%m-%d %H:%M:%S"
                )

            except ValueError:
                continue

            description = parts[2]

            if "LOGIN FAILED" in description.upper():
                severity = "HIGH"

            elif "ERROR" in description.upper():
                severity = "HIGH"

            elif "WARNING" in description.upper():
                severity = "MEDIUM"

            else:
                severity = "INFO"

            events.append({
                "Timestamp": timestamp,
                "Event": description,
                "Severity": severity,
                "Source": Path(filepath).name,
                "Line Number": line_number
            })

    events.sort(key=lambda event: event["Timestamp"])

    return events


if __name__ == "__main__":

    print("\n--- DFIT TIMELINE ANALYZER ---\n")

    filepath = input("Enter log file path: ").strip().strip('"')

    try:

        events = analyze_timeline(filepath)

        print("\nTotal Events:", len(events))

        for event in events:

            print("\n------------------------------")

            for key, value in event.items():
                print(key, ":", value)

        print("\n--- TIMELINE SUMMARY ---")

        print("High Severity:",
              sum(e["Severity"] == "HIGH" for e in events))

        print("Medium Severity:",
              sum(e["Severity"] == "MEDIUM" for e in events))

        print("Informational:",
              sum(e["Severity"] == "INFO" for e in events))

        print("\nTimeline analysis completed!")

    except (OSError, ValueError) as error:

        print("Error:", error)