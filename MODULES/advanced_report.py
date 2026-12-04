import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import closing
from xml.sax.saxutils import escape

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

from MODULES.hash_checker import calculate_hashes


PROJECT_PATH = Path(__file__).resolve().parent.parent

DATABASE_PATH = PROJECT_PATH / "DATABASE" / "dfit.db"

REPORT_FOLDER = PROJECT_PATH / "REPORTS"


def get_case_details(case_id):

    with closing(sqlite3.connect(
        DATABASE_PATH.as_uri() + "?mode=ro",
        uri=True
    )) as connection:

        connection.row_factory = sqlite3.Row

        case = connection.execute(
            "SELECT * FROM cases WHERE case_id = ?",
            (case_id,)
        ).fetchone()

    if case is None:
        raise ValueError("Case ID not found")

    return dict(case)


def get_custody_records(case_id):

    with closing(sqlite3.connect(
        DATABASE_PATH.as_uri() + "?mode=ro",
        uri=True
    )) as connection:

        connection.row_factory = sqlite3.Row

        records = connection.execute(
            """
            SELECT * FROM custody_records
            WHERE case_id = ?
            ORDER BY timestamp
            """,
            (case_id,)
        ).fetchall()

    return [dict(record) for record in records]


def analyze_security_logs(log_path):

    with open(
        log_path, "r", encoding="utf-8"
    ) as file:

        lines = [
            line.strip()
            for line in file
            if line.strip()
        ]

    return {
        "Total Log Entries": len(lines),

        "Successful Logins": sum(
            "LOGIN SUCCESS" in line.upper()
            for line in lines
        ),

        "Failed Logins": sum(
            "LOGIN FAILED" in line.upper()
            for line in lines
        ),

        "Warnings": sum(
            "WARNING" in line.upper()
            for line in lines
        ),

        "Errors": sum(
            "ERROR" in line.upper()
            for line in lines
        )
    }


def generate_advanced_report(
    case_id, evidence_path, log_path
):

    case = get_case_details(case_id)

    custody = get_custody_records(case_id)

    evidence = Path(evidence_path)

    if not evidence.is_file():
        raise ValueError("Evidence file not found")

    hashes = calculate_hashes(str(evidence))

    log_results = analyze_security_logs(log_path)

    REPORT_FOLDER.mkdir(
        parents=True, exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    report_path = REPORT_FOLDER / (
        f"advanced_report_{timestamp}.pdf"
    )

    document = SimpleDocTemplate(
        str(report_path),
        pagesize=A4,
        title="DFIT Investigation Report",
        author="DFIT"
    )

    styles = getSampleStyleSheet()

    content = []

    def heading(text):

        content.append(
            Paragraph(escape(text), styles["Heading2"])
        )

        content.append(Spacer(1, 10))

    def add_details(details):

        for key, value in details.items():

            content.append(
                Paragraph(
                    f"<b>{escape(str(key))}:</b> "
                    f"{escape(str(value))}",
                    styles["Normal"]
                )
            )

            content.append(Spacer(1, 7))

        content.append(Spacer(1, 12))

    content.append(
        Paragraph("DFIT", styles["Title"])
    )

    heading("Digital Forensics Investigation Toolkit")

    content.append(
        Paragraph(
            "AUTOMATED INVESTIGATION REPORT",
            styles["Heading1"]
        )
    )

    content.append(Spacer(1, 20))

    heading("1. Case Information")

    add_details(case)

    heading("2. Digital Evidence Information")

    add_details({
        "File Name": evidence.name,
        "File Path": str(evidence.resolve()),
        "File Extension": evidence.suffix,
        "File Size (Bytes)": evidence.stat().st_size,
        "Report Generated":
            datetime.now().astimezone().isoformat()
    })

    heading("3. Cryptographic Hash Analysis")

    add_details(hashes)

    heading("4. Evidence Integrity Verification")

    matching_records = [
        record for record in custody
        if Path(record["evidence_path"]).resolve()
        == evidence.resolve()
    ]

    if matching_records:

        for record in matching_records:

            verified = (
                record["sha256"].lower()
                == hashes["SHA256"].lower()
            )

            add_details({
                "Record ID": record["record_id"],
                "Recorded SHA256": record["sha256"],
                "Current SHA256": hashes["SHA256"],
                "Integrity Status":
                    "MATCH" if verified else "MISMATCH"
            })

    else:

        add_details({
            "Integrity Status":
                "Not verified - no matching custody record"
        })

    heading("5. Chain of Custody")

    if custody:

        for record in custody:
            add_details(record)

    else:

        add_details({
            "Status": "No custody records found"
        })

    heading("6. Security Log Analysis")

    add_details({
        "Log File": str(Path(log_path).resolve()),
        **log_results
    })

    heading("7. Investigation Findings")

    findings = (
        f"The supplied security log contains "
        f"{log_results['Failed Logins']} failed login "
        f"attempts, "
        f"{log_results['Warnings']} warnings and "
        f"{log_results['Errors']} errors. "
        "These events require further investigation."
    )

    content.append(
        Paragraph(
            escape(findings),
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    heading("8. Conclusion and Limitations")

    content.append(
        Paragraph(
            "DFIT has collected and summarized "
            "the available investigation information. "
            "Flagged events do not independently prove "
            "an attack or unauthorized activity. "
            "This educational report requires "
            "investigator verification.",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 25))

    content.append(
        Paragraph(
            "Generated automatically by DFIT",
            styles["Normal"]
        )
    )

    document.build(content)

    return str(report_path)


if __name__ == "__main__":

    print("\n--- DFIT ADVANCED REPORT ---\n")

    case_id = input("Enter Case ID: ").strip()

    evidence_path = input(
        "Enter evidence file path: "
    ).strip().strip('"')

    log_path = input(
        "Enter security log file path: "
    ).strip().strip('"')

    try:

        report = generate_advanced_report(
            case_id,
            evidence_path,
            log_path
        )

        print("\nAdvanced PDF report generated successfully!")

        print("Report Path:", report)

    except (OSError, ValueError, sqlite3.Error) as error:

        print("Error:", error)