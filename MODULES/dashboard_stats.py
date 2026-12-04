
import sqlite3
from pathlib import Path
from contextlib import closing
from MODULES.chain_of_custody import initialize_custody

# Locate the DFIT project folder
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "DATABASE" / "dfit.db"
EVIDENCE_DIR = BASE_DIR / "EVIDENCE"
REPORTS_DIR = BASE_DIR / "REPORTS"


def get_dashboard_stats():
    initialize_custody()
    stats = {
        "total_cases": 0,
        "evidence_files": 0,
        "custody_records": 0,
        "generated_reports": 0,
        "case_status": {},
        "recent_cases": []
    }

    # Connect to database in read-only mode
    with closing(sqlite3.connect(
        DB_PATH.as_uri() + "?mode=ro",
        uri=True
    )) as conn:

        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Total investigation cases
        cursor.execute("SELECT COUNT(*) FROM cases")
        stats["total_cases"] = cursor.fetchone()[0]

        # Total chain of custody records
        cursor.execute(
            "SELECT COUNT(*) FROM custody_records"
        )
        stats["custody_records"] = cursor.fetchone()[0]

        # Case status statistics
        cursor.execute("""
            SELECT status, COUNT(*) AS total
            FROM cases
            GROUP BY status
        """)

        stats["case_status"] = {
            row["status"]: row["total"]
            for row in cursor.fetchall()
        }

        # Recent investigation cases
        cursor.execute("""
            SELECT case_id, title, investigator,
                   created_at, status
            FROM cases
            ORDER BY created_at DESC
            LIMIT 5
        """)

        stats["recent_cases"] = [
            dict(row) for row in cursor.fetchall()
        ]

    # Count stored evidence files
    if EVIDENCE_DIR.exists():

        stats["evidence_files"] = sum(
            1 for file in EVIDENCE_DIR.rglob("*")
            if file.is_file()
        )

    # Count generated PDF reports
    if REPORTS_DIR.exists():

        stats["generated_reports"] = sum(
            1 for file in REPORTS_DIR.rglob("*")
            if file.is_file()
            and file.suffix.lower() == ".pdf"
        )

    return stats


# Test the module independently
if __name__ == "__main__":

    from pprint import pprint

    pprint(get_dashboard_stats())
