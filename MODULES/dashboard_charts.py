
import streamlit as st
import pandas as pd
import plotly.express as px


def render_dashboard_charts(stats):

    st.divider()

    st.subheader("📊 Investigation Analytics")

    left, right = st.columns(2)

    # Case Status Donut Chart

    with left:

        st.markdown("### Case Status")

        if stats["case_status"]:

            status_df = pd.DataFrame(
                list(stats["case_status"].items()),
                columns=["Status", "Count"]
            )

            fig = px.pie(
                status_df,
                names="Status",
                values="Count",
                hole=0.65,
                color_discrete_sequence=[
                    "#22d3ee",
                    "#34d399",
                    "#818cf8",
                    "#f59e0b"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#111e30",
                plot_bgcolor="#111e30",
                font_color="#e2e8f0",
                height=350,
                margin=dict(t=30, b=30, l=20, r=20),
                annotations=[
                    dict(
                        text=str(stats["total_cases"]),
                        x=0.5,
                        y=0.5,
                        font_size=28,
                        showarrow=False
                    )
                ]
            )

            st.plotly_chart(
                fig,
                width="stretch",
                theme=None,
                key="case_status_chart"
            )

        else:

            st.info("No investigation cases available.")

    # Investigation Overview Bar Chart

    with right:

        st.markdown("### Investigation Overview")

        activity_df = pd.DataFrame({
            "Category": [
                "Cases",
                "Evidence",
                "Custody",
                "Reports"
            ],
            "Count": [
                stats["total_cases"],
                stats["evidence_files"],
                stats["custody_records"],
                stats["generated_reports"]
            ]
        })

        fig = px.bar(
            activity_df,
            x="Category",
            y="Count",
            text="Count",
            color="Category",
            color_discrete_sequence=[
                "#22d3ee",
                "#38bdf8",
                "#818cf8",
                "#34d399"
            ]
        )

        fig.update_traces(
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#111e30",
            plot_bgcolor="#111e30",
            font_color="#e2e8f0",
            showlegend=False,
            height=350,
            margin=dict(t=30, b=30, l=20, r=20),
            xaxis_title=None,
            yaxis_title="Total Records / Files"
        )

        fig.update_yaxes(
            rangemode="tozero"
        )

        st.plotly_chart(
            fig,
            width="stretch",
            theme=None,
            key="investigation_overview_chart"
        )

    # Recent Investigations Table

    st.divider()

    st.subheader("📋 Recent Investigations")

    if stats["recent_cases"]:

        recent_df = pd.DataFrame(
            stats["recent_cases"]
        )

        recent_df = recent_df.rename(columns={
            "case_id": "Case ID",
            "title": "Investigation Title",
            "investigator": "Investigator",
            "created_at": "Created At",
            "status": "Status"
        })

        st.dataframe(
            recent_df,
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No recent investigations found.")
