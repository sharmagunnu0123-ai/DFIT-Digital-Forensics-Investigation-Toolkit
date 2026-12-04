import sqlite3

from MODULES.case_manager import DB_PATH
from MODULES.chain_of_custody import initialize_custody


def get_investigation_history(case_id):

    initialize_custody()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        case = conn.execute("""
            SELECT * FROM cases
            WHERE case_id = ?
        """, (case_id,)).fetchone()

        if case is None:
            raise ValueError("Invalid Case ID")

        records = conn.execute("""
            SELECT * FROM custody_records
            WHERE case_id = ?
            ORDER BY timestamp ASC
        """, (case_id,)).fetchall()

    return {
        "Case Details": dict(case),
        "Custody Records": [
            dict(record) for record in records
        ]
    }


if __name__ == "__main__":

    print("\n--- DFIT INVESTIGATION HISTORY ---\n")

    case_id = input("Enter Case ID: ").strip()

    try:

        result = get_investigation_history(case_id)

        print("\n--- CASE DETAILS ---\n")

        for key, value in result["Case Details"].items():
            print(key, ":", value)

        records = result["Custody Records"]

        print("\n--- CHAIN OF CUSTODY HISTORY ---\n")

        print("Total Custody Records:", len(records))

        for record in records:

            print("\n------------------------------")

            for key, value in record.items():
                print(key, ":", value)

        if not records:
            print("No custody records found")

        print("\nInvestigation history retrieved successfully!")

    except (sqlite3.Error, ValueError, OSError) as error:

        print("Error:", error)