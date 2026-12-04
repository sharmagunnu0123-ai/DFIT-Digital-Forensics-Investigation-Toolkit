import csv
from pathlib import Path
from datetime import datetime

from MODULES.process_analyzer import analyze_processes


def generate_memory_report():

    result = analyze_processes()

    project_folder = Path(__file__).resolve().parent.parent

    report_folder = project_folder / "REPORTS"

    report_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    report_path = report_folder / (
        "memory_report_" + timestamp + ".csv"
    )

    columns = [
        "PID",
        "Process Name",
        "Memory (MB)",
        "Executable Path",
        "Reasons"
    ]

    with open(report_path, "x", newline="",
              encoding="utf-8-sig") as file:

        writer = csv.DictWriter(
            file, fieldnames=columns
        )

        writer.writeheader()

        for process in result["Flagged Processes"]:

            row = process.copy()

            row["Reasons"] = "; ".join(
                process["Reasons"]
            )

            writer.writerow(row)

    return {
        "Total Processes": result["Total Processes"],
        "Flagged Processes": len(
            result["Flagged Processes"]
        ),
        "Report Path": str(report_path)
    }


if __name__ == "__main__":

    try:

        result = generate_memory_report()

        print("\n--- MEMORY INVESTIGATION REPORT ---\n")

        for key, value in result.items():
            print(key, ":", value)

        print("\nReport generated successfully!")

    except OSError as error:
        print("Error:", error)