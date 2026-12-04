
import streamlit as st
import pandas as pd


# Highlight forensic result status
def highlight_status(value):

    status = str(value).strip().lower()

    if status in [
        "verified", "match", "valid",
        "unchanged", "success", "intact"
    ]:
        return (
            "background-color: #064e3b;"
            "color: #6ee7b7;"
            "font-weight: bold;"
        )

    elif status in [
        "modified", "mismatch", "invalid",
        "failed", "tampered"
    ]:
        return (
            "background-color: #7f1d1d;"
            "color: #fca5a5;"
            "font-weight: bold;"
        )

    elif status in [
        "suspicious", "warning",
        "unknown", "pending"
    ]:
        return (
            "background-color: #78350f;"
            "color: #fde68a;"
            "font-weight: bold;"
        )

    return ""


# Professional forensic result table
def render_result_table(
    data,
    title="Forensic Analysis Results",
    filename="forensic_results.csv",
    key="forensic_results"
):

    st.subheader(title)

    df = pd.DataFrame(data).copy()

    if df.empty:
        st.info("No forensic results available.")
        return

    # Search results
    search = st.text_input(
        "Search forensic records",
        placeholder="Enter filename, status or keyword",
        key=f"{key}_search"
    )

    filtered_df = df.copy()

    if search.strip():

        mask = df.astype(str).apply(
            lambda column: column.str.contains(
                search.strip(),
                case=False,
                regex=False,
                na=False
            )
        ).any(axis=1)

        filtered_df = df[mask]

    # Record statistics
    col1, col2 = st.columns(2)

    col1.metric("Total Records", len(df))

    col2.metric(
        "Displayed Records",
        len(filtered_df)
    )

    # Identify status columns
    status_columns = [
        column for column in filtered_df.columns
        if str(column).strip().lower() in [
            "status",
            "result",
            "integrity",
            "integrity status",
            "verification status",
            "risk level"
        ]
    ]

    # Apply status highlighting
    if status_columns:

        styled_df = filtered_df.style.map(
            highlight_status,
            subset=status_columns
        )

        st.dataframe(
            styled_df,
            width="stretch",
            hide_index=True
        )

    else:

        st.dataframe(
            filtered_df,
            width="stretch",
            hide_index=True
        )

    # Prepare CSV download
    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Results as CSV",
        data=csv_data,
        file_name=filename,
        mime="text/csv",
        key=f"{key}_download"
    )

    st.caption(
        "Export contains the currently displayed records."
    )



def load_custody_records(case_id):

    import sqlite3
    from pathlib import Path

    db_path = (
        Path(__file__).resolve().parent.parent
        / "DATABASE"
        / "dfit.db"
    )

    connection = sqlite3.connect(
        db_path.as_uri() + "?mode=ro",
        uri=True
    )

    try:

        records = pd.read_sql_query(
            """
            SELECT
                record_id,
                case_id,
                evidence_name,
                evidence_path,
                investigator,
                action,
                sha256,
                timestamp,
                remarks
            FROM custody_records
            WHERE case_id = ?
            ORDER BY timestamp DESC
            """,
            connection,
            params=(case_id,)
        )

        return records

    finally:

        connection.close()

