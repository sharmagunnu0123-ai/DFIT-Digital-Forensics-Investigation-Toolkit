import csv
import sqlite3

from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.styles import ParagraphStyle

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    LongTable
)

from MODULES.advanced_report import (
    get_case_details,
    get_custody_records,
    analyze_security_logs
)

from MODULES.hash_checker import calculate_hashes

from MODULES.combined_timeline import (
    generate_combined_timeline
)


PROJECT_PATH = Path(__file__).resolve().parent.parent

REPORT_FOLDER = PROJECT_PATH / "REPORTS"

NAVY = colors.HexColor("#10243D")
BLUE = colors.HexColor("#2563EB")
LIGHT = colors.HexColor("#F1F5F9")
GREEN = colors.HexColor("#15803D")
RED = colors.HexColor("#B91C1C")


def page_design(canvas, document):

    width, height = A4

    canvas.saveState()

    canvas.setFillColor(NAVY)

    canvas.rect(
        0, height - 85,
        width, 85,
        fill=1, stroke=0
    )

    canvas.setFillColor(colors.white)

    canvas.setFont("Helvetica-Bold", 23)

    canvas.drawString(
        40, height - 35, "DFIT"
    )

    canvas.setFont("Helvetica", 10)

    canvas.drawString(
        40, height - 55,
        "Digital Forensics Investigation Toolkit"
    )

    canvas.setFont("Helvetica", 8)

    canvas.drawString(
        40, height - 70,
        "CONFIDENTIAL | EDUCATIONAL INVESTIGATION"
    )

    canvas.setStrokeColor(NAVY)

    canvas.line(40, 45, width - 40, 45)

    canvas.setFillColor(NAVY)

    canvas.setFont("Helvetica", 8)

    canvas.drawString(
        40, 30,
        "DFIT | Digital Forensic Investigation Report"
    )

    canvas.drawRightString(
        width - 40, 30,
        f"Page {document.page}"
    )

    canvas.restoreState()


def generate_professional_report(
    case_id, evidence_path, log_path
):

    case = get_case_details(case_id)

    custody = get_custody_records(case_id)

    evidence = Path(evidence_path)

    if not evidence.is_file():
        raise ValueError("Evidence file not found")

    hashes = calculate_hashes(str(evidence))

    log_results = analyze_security_logs(log_path)

    timeline = generate_combined_timeline(
        log_path, evidence_path
    )

    timeline_path = Path(timeline["Report Path"])

    REPORT_FOLDER.mkdir(
        parents=True, exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    report_path = REPORT_FOLDER / (
        f"professional_report_{timestamp}.pdf"
    )

    document = SimpleDocTemplate(
        str(report_path),
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=105,
        bottomMargin=65,
        title="DFIT Professional Investigation Report",
        author="DFIT"
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="DFITHeading",
        fontName="Helvetica-Bold",
        fontSize=13,
        textColor=NAVY,
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    ))

    styles.add(ParagraphStyle(
        name="DFITBody",
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        splitLongWords=True
    ))

    content = []

    def paragraph(value):

        return Paragraph(
            escape(str(value)),
            styles["DFITBody"]
        )

    def heading(value):

        content.append(
            Paragraph(
                escape(value),
                styles["DFITHeading"]
            )
        )

    def details_table(details):

        rows = [
            ["Field", "Information"]
        ]

        for key, value in details.items():

            rows.append([
                paragraph(key),
                paragraph(value)
            ])

        table = Table(
            rows,
            colWidths=[145, 370],
            repeatRows=1
        )

        table.setStyle(TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), NAVY),

            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.white),

            ("FONTNAME", (0, 0), (-1, 0),
             "Helvetica-Bold"),

            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [LIGHT, colors.white]),

            ("GRID", (0, 0), (-1, -1),
             0.4, colors.lightgrey),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

            ("TOPPADDING", (0, 0), (-1, -1), 7),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 7)

        ]))

        content.append(table)

        content.append(Spacer(1, 12))

    content.append(Paragraph(
        "DIGITAL FORENSIC INVESTIGATION REPORT",
        styles["Title"]
    ))

    content.append(Spacer(1, 15))

    heading("01. Investigation Details")

    details_table({
        "Case ID": case["case_id"],
        "Case Title": case["title"],
        "Investigator": case["investigator"],
        "Description": case["description"],
        "Created At": case["created_at"],
        "Case Status": case["status"],
        "Report Generated":
            datetime.now().astimezone().isoformat()
    })

    heading("02. Digital Evidence Information")

    details_table({
        "Evidence Name": evidence.name,
        "Evidence Path": str(evidence.resolve()),
        "File Extension": evidence.suffix,
        "File Size (Bytes)": evidence.stat().st_size
    })

    heading("03. Cryptographic Hash Analysis")

    details_table(hashes)

    heading("04. Evidence Integrity Verification")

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

            status = "MATCH" if verified else "MISMATCH"

            status_color = GREEN if verified else RED

            details_table({
                "Record ID": record["record_id"],
                "Recorded SHA256": record["sha256"],
                "Current SHA256": hashes["SHA256"]
            })

            content.append(Paragraph(
                f'<font color="{status_color.hexval()}">'
                f"<b>Integrity Status: {status}</b>"
                "</font>",
                styles["DFITBody"]
            ))

            content.append(Spacer(1, 10))

    else:

        content.append(paragraph(
            "Not verified: no matching custody record."
        ))

    heading("05. Security Log Analysis")

    details_table({
        "Log Source": str(Path(log_path).resolve()),
        **log_results
    })

    heading("06. Chain of Custody")

    if custody:

        for record in custody:

            details_table(record)

    else:

        content.append(paragraph(
            "No custody records available."
        ))

    heading("07. Combined Investigation Timeline")

    with open(
        timeline_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        events = list(csv.DictReader(file))

    if events:

        rows = [[
            "Timestamp",
            "Event",
            "Severity",
            "Source"
        ]]

        for event in events:

            rows.append([
                paragraph(event.get("Timestamp", "")),
                paragraph(event.get("Event", "")),
                paragraph(event.get("Severity", "")),
                paragraph(event.get("Source", ""))
            ])

        timeline_table = LongTable(
            rows,
            colWidths=[120, 205, 65, 125],
            repeatRows=1
        )

        timeline_table.setStyle(TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), NAVY),

            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.white),

            ("FONTNAME", (0, 0), (-1, 0),
             "Helvetica-Bold"),

            ("GRID", (0, 0), (-1, -1),
             0.4, colors.lightgrey),

            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [LIGHT, colors.white]),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

            ("TOPPADDING", (0, 0), (-1, -1), 6),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)

        ]))

        content.append(timeline_table)

        content.append(Spacer(1, 10))

        content.append(paragraph(
            f"Total timeline events: {len(events)}"
        ))

    else:

        content.append(paragraph(
            "No timeline events available."
        ))

    heading("08. Investigation Findings")

    content.append(paragraph(
        f"The supplied security log contains "
        f"{log_results['Failed Logins']} failed login "
        f"attempts, "
        f"{log_results['Warnings']} warnings and "
        f"{log_results['Errors']} errors. "
        "These events require further examination."
    ))

    heading("09. Recommendations")

    recommendations = [
        "Preserve original digital evidence.",
        "Investigate repeated failed login attempts.",
        "Review relevant user access permissions.",
        "Maintain accurate chain of custody records.",
        "Independently verify investigation findings."
    ]

    for number, recommendation in enumerate(
        recommendations, start=1
    ):

        content.append(paragraph(
            f"{number}. {recommendation}"
        ))

        content.append(Spacer(1, 5))

    heading("10. Conclusion and Limitations")

    content.append(paragraph(
        "This report summarizes the supplied evidence, "
        "security logs and recorded investigation history. "
        "A matching hash confirms consistency with the "
        "recorded hash, not the authenticity of the "
        "original evidence. Flagged events do not "
        "independently establish an attack. "
        "This toolkit is intended for educational "
        "investigations and requires independent review."
    ))

    heading("11. Investigator Approval")

    content.append(paragraph(
        f"Investigator: {case['investigator']}"
    ))

    content.append(Spacer(1, 25))

    content.append(paragraph(
        "Signature: __________________________"
    ))

    content.append(Spacer(1, 15))

    content.append(paragraph(
        "Date: ______________________________"
    ))

    document.build(
        content,
        onFirstPage=page_design,
        onLaterPages=page_design
    )

    return str(report_path)


if __name__ == "__main__":

    print("\n--- DFIT PROFESSIONAL REPORT ---\n")

    case_id = input("Enter Case ID: ").strip()

    evidence_path = input(
        "Enter evidence file path: "
    ).strip().strip('"')

    log_path = input(
        "Enter security log file path: "
    ).strip().strip('"')

    try:

        report = generate_professional_report(
            case_id,
            evidence_path,
            log_path
        )

        print(
            "\nProfessional PDF report "
            "generated successfully!"
        )

        print("Report Path:", report)

    except (
        OSError, ValueError,
        sqlite3.Error, KeyError
    ) as error:

        print("Error:", error)