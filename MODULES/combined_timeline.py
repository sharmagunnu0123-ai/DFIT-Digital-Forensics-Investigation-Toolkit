import csv
from pathlib import Path
from datetime import datetime, timezone

from MODULES.timeline_analyzer import analyze_timeline
from MODULES.file_timeline import analyze_file_timeline


def generate_combined_timeline(log_path, evidence_path):

    log_events = analyze_timeline(log_path)

    file_events = analyze_file_timeline(evidence_path)

    combined_events = log_events + file_events

    # Normalize all timestamps to UTC
    for event in combined_events:
        timestamp = event["Timestamp"]

        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(
                tzinfo=timezone.utc
            )

        event["Timestamp"] = timestamp.astimezone(
            timezone.utc
        )

    combined_events.sort(
        key=lambda event: event["Timestamp"]
    )

    project_path = Path(__file__).resolve().parent.parent

    report_folder = project_path / "REPORTS"

    report_folder.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    report_path = report_folder / (
        f"combined_timeline_{timestamp}.csv"
    )

    with open(
        report_path, "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Timestamp",
                "Event",
                "Severity",
                "Source",
                "Line Number"
            ]
        )

        writer.writeheader()
        writer.writerows(combined_events)

    return {
        "Log Events": len(log_events),
        "File Events": len(file_events),
        "Total Events": len(combined_events),
        "Report Path": str(report_path)
    }


if __name__ == "__main__":

    print("\n--- DFIT COMBINED TIMELINE ---\n")

    log_path = input(
        "Enter security log file path: "
    ).strip().strip('"')

    evidence_path = input(
        "Enter evidence file path: "
    ).strip().strip('"')

    try:

        result = generate_combined_timeline(
            log_path, evidence_path
        )

        for key, value in result.items():
            print(key, ":", value)

        print("\nCombined timeline generated successfully!")

    except (OSError, ValueError) as error:

        print("Error:", error)