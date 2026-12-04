import sqlite3
from pathlib import Path
from datetime import datetime
import uuid


PROJECT_FOLDER = Path(__file__).resolve().parent.parent

DATABASE_FOLDER = PROJECT_FOLDER / "DATABASE"

DATABASE_FOLDER.mkdir(exist_ok=True)

DB_PATH = DATABASE_FOLDER / "dfit.db"


def initialize_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS cases (
                case_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                investigator TEXT NOT NULL,
                description TEXT,
                created_at TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)


def create_case(title, investigator, description):

    initialize_database()

    case_id = "DFIT-" + uuid.uuid4().hex[:12].upper()

    created_at = datetime.now().astimezone().isoformat()

    status = "Open"

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT INTO cases
            (case_id, title, investigator,
             description, created_at, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            case_id,
            title,
            investigator,
            description,
            created_at,
            status
        ))

    return {
        "Case ID": case_id,
        "Case Title": title,
        "Investigator": investigator,
        "Description": description,
        "Created At": created_at,
        "Status": status
    }


def view_cases():

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        cases = conn.execute("""
            SELECT * FROM cases
            ORDER BY created_at DESC
        """).fetchall()

    return [dict(case) for case in cases]


if __name__ == "__main__":

    while True:

        print("\n--- DFIT CASE MANAGEMENT ---")
        print("1. Create New Case")
        print("2. View All Cases")
        print("3. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                title = input("Enter case title: ").strip()

                investigator = input(
                    "Enter investigator name: "
                ).strip()

                description = input(
                    "Enter case description: "
                )

                if not title or not investigator:
                    print("Title and investigator are required.")
                    continue

                result = create_case(
                    title, investigator, description
                )

                print("\nCase created successfully!\n")

                for key, value in result.items():
                    print(key, ":", value)

            elif choice == "2":

                cases = view_cases()

                if not cases:
                    print("No cases found")

                for case in cases:

                    print("\n------------------------")

                    for key, value in case.items():
                        print(key, ":", value)

            elif choice == "3":

                print("Exiting Case Management")
                break

            else:

                print("Invalid choice")

        except (sqlite3.Error, OSError) as error:
            print("Error:", error)