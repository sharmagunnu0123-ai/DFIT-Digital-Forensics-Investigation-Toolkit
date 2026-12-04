import sqlite3
import uuid
from pathlib import Path
from datetime import datetime

from MODULES.case_manager import DB_PATH, initialize_database
from MODULES.hash_checker import calculate_hashes


def initialize_custody():

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS custody_records (
                record_id TEXT PRIMARY KEY,
                case_id TEXT NOT NULL,
                evidence_name TEXT NOT NULL,
                evidence_path TEXT NOT NULL,
                investigator TEXT NOT NULL,
                action TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                remarks TEXT,
                FOREIGN KEY (case_id) REFERENCES cases(case_id)
            )
        """)


def add_custody_record(case_id, filepath,
                       investigator, action, remarks):

    initialize_custody()

    filepath = Path(filepath)

    if not filepath.is_file():
        raise FileNotFoundError("Evidence file not found")

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("PRAGMA foreign_keys = ON")

        case = conn.execute(
            "SELECT case_id FROM cases WHERE case_id = ?",
            (case_id,)
        ).fetchone()

        if case is None:
            raise ValueError("Invalid Case ID")

        hashes = calculate_hashes(str(filepath))

        record_id = "COC-" + uuid.uuid4().hex[:12].upper()

        timestamp = datetime.now().astimezone().isoformat()

        conn.execute("""
            INSERT INTO custody_records
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            record_id,
            case_id,
            filepath.name,
            str(filepath.resolve()),
            investigator,
            action,
            hashes["SHA256"],
            timestamp,
            remarks
        ))

    return {
        "Record ID": record_id,
        "Case ID": case_id,
        "Evidence Name": filepath.name,
        "Investigator": investigator,
        "Action": action,
        "SHA256": hashes["SHA256"],
        "Timestamp": timestamp,
        "Remarks": remarks
    }


if __name__ == "__main__":

    print("\n--- DFIT CHAIN OF CUSTODY ---\n")

    case_id = input("Enter Case ID: ").strip()

    filepath = input("Enter evidence file path: ").strip().strip('"')

    investigator = input("Enter investigator name: ").strip()

    action = input("Enter action performed: ").strip()

    remarks = input("Enter remarks: ").strip()

    try:

        if not investigator or not action:
            raise ValueError("Investigator and action are required")

        result = add_custody_record(
            case_id,
            filepath,
            investigator,
            action,
            remarks
        )

        print("\nCustody record saved successfully!\n")

        for key, value in result.items():
            print(key, ":", value)

    except (OSError, ValueError, sqlite3.Error) as error:

        print("Error:", error)