
import streamlit as st
import pandas as pd
import plotly.express as px


def render_timeline_charts(records, key_prefix="timeline"):

    st.subheader("📊 Interactive Timeline Analysis")

    df = pd.DataFrame(records).copy()

    if df.empty:
        st.info("No timeline events available.")
        return

    # Identify timestamp column
    timestamp_col = next(
        (
            col for col in df.columns
            if str(col).lower().strip() in [
                "timestamp",
                "time",
                "datetime",
                "date",
                "event_time"
            ]
        ),
        None
    )

    if timestamp_col is None:
        st.warning("Timestamp column not found.")
        return

    # Identify event column
    event_col = next(
        (
            col for col in df.columns
            if str(col).lower().strip() in [
                "event",
                "event_type",
                "action",
                "description",
                "activity",
                "type"
            ]
        ),
        None
    )

    if event_col is None:
        df["Event"] = "Unknown Event"
        event_col = "Event"

    # Prepare timestamps
    df["Timeline Time"] = pd.to_datetime(
        df[timestamp_col],
        errors="coerce",
        format="mixed",
        utc=True
    )

    valid_df = df.dropna(
        subset=["Timeline Time"]
    ).copy()

    valid_df = valid_df.sort_values(
        "Timeline Time"
    )

    if valid_df.empty:
        st.warning("No valid timestamps found.")
        return

    valid_df[event_col] = (
        valid_df[event_col]
        .fillna("Unknown Event")
        .astype(str)
    )

    # Event classification
    def classify_event(event):

        event = str(event).lower()

        if any(word in event for word in [
            "failed", "failure", "denied"
        ]):
            return "Failed Activity"

        elif any(word in event for word in [
            "warning", "alert", "error"
        ]):
            return "Alert"

        elif any(word in event for word in [
            "success", "accepted"
        ]):
            return "Successful Activity"

        elif event.strip() == "file created":
            return "File Created"

        elif event.strip() == "file modified":
            return "File Modified"

        elif event.strip() == "file accessed":
            return "File Accessed"

        elif any(word in event for word in [
            "created", "modified", "accessed",
            "file"
        ]):
            return "File Activity"

        return "Other Activity"

    valid_df["Category"] = valid_df[
        event_col
    ].apply(classify_event)

    # Timeline statistics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Events",
        len(df)
    )

    col2.metric(
        "Valid Timeline Events",
        len(valid_df)
    )

    col3.metric(
        "Failed Activities",
        int(
            (
                valid_df["Category"]
                == "Failed Activity"
            ).sum()
        )
    )

    if len(valid_df) != len(df):
        st.warning(
            "Some events have invalid timestamps "
            "and are excluded from the charts."
        )

    st.caption(
        "Timeline timestamps are displayed in UTC."
    )

    # Category filter
    categories = sorted(
        valid_df["Category"].unique().tolist()
    )

    selected = st.multiselect(
        "Filter Event Categories",
        categories,
        default=categories,
        key=f"{key_prefix}_filter"
    )

    filtered = valid_df[
        valid_df["Category"].isin(selected)
    ].copy()

    if filtered.empty:
        st.info("No matching timeline events.")
        return

    colors = {
        "Failed Activity": "#EF4444",
        "Successful Activity": "#22C55E",
        "Alert": "#F59E0B",
        "File Created": "#22C55E",
        "File Modified": "#F59E0B",
        "File Accessed": "#06B6D4",
        "File Activity": "#22D3EE",
        "Other Activity": "#818CF8"
    }

    # Interactive timeline
    st.subheader("⏳ Event Timeline")

    fig = px.scatter(
        filtered,
        x="Timeline Time",
        y="Category",
        color="Category",
        hover_data=[event_col],
        color_discrete_map=colors
    )

    fig.update_traces(
        marker=dict(size=12)
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111D2D",
        plot_bgcolor="#111D2D",
        height=400,
        xaxis_title="Event Timestamp (UTC)",
        yaxis_title="Event Category"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    # Event distribution chart
    st.subheader("📈 Event Distribution")

    event_counts = (
        filtered["Category"]
        .value_counts()
        .rename_axis("Category")
        .reset_index(name="Count")
    )

    bar = px.bar(
        event_counts,
        x="Category",
        y="Count",
        color="Category",
        text="Count",
        color_discrete_map=colors
    )

    bar.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111D2D",
        plot_bgcolor="#111D2D",
        showlegend=False,
        height=350
    )

    st.plotly_chart(
        bar,
        width="stretch"
    )

    # Filtered timeline records
    st.subheader("📋 Timeline Event Records")

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

    # CSV download
    csv_data = filtered.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Timeline CSV",
        data=csv_data,
        file_name="interactive_timeline.csv",
        mime="text/csv",
key=f"{key_prefix}_download"
    )
