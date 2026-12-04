
import streamlit as st
from MODULES.ui_design import apply_theme
from MODULES.dashboard_stats import get_dashboard_stats
from MODULES.dashboard_charts import render_dashboard_charts
from MODULES.timeline_charts import render_timeline_charts
from MODULES.result_tables import (
    render_result_table,
    load_custody_records
)
from MODULES.evidence_acquisition import acquire_evidence

from MODULES.case_manager import (
    initialize_database,
    create_case,
    view_cases
)
from MODULES.hash_checker import calculate_hashes
from MODULES.integrity_module import verify_integrity
from MODULES.file_analyzer import analyze_file
from MODULES.metadata_analyzer import extract_metadata
from MODULES.image_metadata import extract_image_metadata
from MODULES.gps_analyzer import extract_gps
from MODULES.log_analyzer import analyze_logs
from MODULES.memory_analyzer import analyze_memory
from MODULES.process_analyzer import analyze_processes
from MODULES.chain_of_custody import initialize_custody, add_custody_record
from MODULES.investigation_history import get_investigation_history
from MODULES.timeline_analyzer import analyze_timeline
from MODULES.file_timeline import analyze_file_timeline
from MODULES.combined_timeline import generate_combined_timeline
from MODULES.report_generator import generate_basic_report
from MODULES.professional_report import generate_professional_report
from MODULES.advanced_report import generate_advanced_report
# Page configuration
st.set_page_config(
    page_title="DFIT - Digital Forensics Investigation Toolkit",
    page_icon="🛡️",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(
        135deg, #050b14, #0b1728, #101d30
    );
    color: #e2e8f0;
}

/* Top header */
[data-testid="stHeader"] {
    background: #080f1c;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #07111f, #10243b
    );
    border-right: 1px solid #1e3a50;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 8px 10px;
    border-radius: 8px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #193b54;
}

/* Main heading */
h1 {
    color: #38bdf8 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

/* Subheadings */
h2, h3 {
    color: #7dd3fc !important;
    font-weight: 600 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(
        145deg, #14263d, #0c1829
    );
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #254762;
    border-top: 3px solid #38bdf8;
    box-shadow: 0 8px 24px #00000040;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        135deg, #0284c7, #0369a1
    );
    color: white;
    border: 1px solid #38bdf8;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #0ea5e9;
    color: white;
    box-shadow: 0 0 15px #38bdf855;
    border-color: #7dd3fc;
}

/* Text input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #101f32 !important;
    color: #e2e8f0 !important;
    border-radius: 8px;
}

/* File upload area */
[data-testid="stFileUploaderDropzone"] {
    background-color: #102238;
    border: 2px dashed #38bdf8;
    border-radius: 14px;
    padding: 20px;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #254762;
    border-radius: 12px;
    overflow: hidden;
}

/* JSON results */
[data-testid="stJson"] {
    background-color: #091422;
    border: 1px solid #254762;
    border-radius: 12px;
    padding: 15px;
}

/* Expandable sections */
[data-testid="stExpander"] {
    background-color: #102035;
    border: 1px solid #254762;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #254762 !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: #28516e;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
apply_theme()
# Sidebar
st.sidebar.title("🛡️ DFIT")

st.sidebar.caption(
    "Digital Forensics Investigation Toolkit"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "INVESTIGATION MODULES",
    [
        "Dashboard",
        "Case Management",
        "Evidence Acquisition",
        "Hash Analysis",
        "Integrity Checker",
        "File Signature Analysis",
        "File Metadata",
        "Image Metadata",
        "GPS Analysis",
        "Log Analysis",
        "Memory Triage",
        "Process Analysis",
        "Chain of Custody",
        "Investigation History",
        "Timeline Analysis",
        "Report Generation"
    ]
)

st.sidebar.divider()
st.sidebar.info("DFIT Version 1.0")
st.sidebar.caption("Educational Forensic Toolkit")


# Main Dashboard
if page == "Dashboard":
    st.html("""
<div style="background:linear-gradient(120deg,#071827,#123c56);padding:35px;border-radius:18px;border:1px solid #22d3ee;margin-bottom:25px;">
<p style="color:#22d3ee;letter-spacing:3px;">PORTABLE DIGITAL FORENSICS LABORATORY</p>
<h1 style="font-size:42px;color:white;">🛡️ Investigation Command Center</h1>
<p style="color:#cbd5e1;font-size:18px;">Digital Forensics Investigation Toolkit</p>
<p style="color:#94a3b8;">Acquire • Preserve • Analyze • Investigate • Report</p>
<span style="background:#064e3b;color:#6ee7b7;padding:8px 15px;border-radius:20px;">● Local Investigation Environment</span>
</div>
""")
    
    st.subheader("📊 Live Investigation Statistics")

    try:
        stats = get_dashboard_stats()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "📁 Total Cases",
            stats["total_cases"]
        )

        col2.metric(
            "🔍 Evidence Files",
            stats["evidence_files"]
        )

        col3.metric(
            "🔗 Custody Records",
            stats["custody_records"]
        )

        col4.metric(
            "📄 PDF Reports",
            stats["generated_reports"]
        )
        render_dashboard_charts(stats) 
    except Exception as error:
        st.error(
            f"Unable to load dashboard statistics: {error}"
        )

    
    
    
    st.divider()
    st.subheader("🔍 Investigation Workflow")
    steps = [
        ("01", "Acquire", "Collect digital evidence"),
        ("02", "Preserve", "Verify evidence integrity"),
        ("03", "Analyze", "Examine forensic artifacts"),
        ("04", "Report", "Document investigation findings"),
    ]
    columns = st.columns(4)
    for column, (number, title, description) in zip(columns, steps):
        with column:
            st.html(f"""
<div style="background:#12263a;border:1px solid #28516e;border-radius:14px;padding:20px;min-height:160px;">
<h2 style="color:#22d3ee;">{number}</h2>
<h3 style="color:white;">{title}</h3>
<p style="color:#94a3b8;">{description}</p>
</div>
""")
    st.divider()
    left, right = st.columns(2)
    with left:
        st.info("📁 Digital Evidence Acquisition")
        st.info("🔐 Cryptographic Hash Analysis")
        st.info("🛡️ Evidence Integrity Verification")
        st.info("🔍 File Signature Detection")
        st.info("📷 Image Metadata Extraction")
        st.info("🌍 GPS Metadata Analysis")
    with right:
        st.info("📊 Security Log Analysis")
        st.info("💻 Live Memory and Process Triage")
        st.info("📋 Case Management")
        st.info("🔗 Chain of Custody")
        st.info("⏳ Investigation Timeline")
        st.info("📄 Professional PDF Reports")
    st.divider()
    st.subheader("About DFIT")
    st.write(
        "DFIT is a portable digital forensics investigation toolkit designed to assist "
        "with digital evidence examination, integrity verification, investigation "
        "management and forensic reporting."
    )
    st.warning("For educational and authorized investigation purposes only.")


# Case Management Page
elif page == "Case Management":

    st.title("📁 Case Management")

    st.write(
        "Create and manage digital forensic investigations."
    )

    try:

        initialize_database()

        tab1, tab2 = st.tabs([
            "Create New Case",
            "View All Cases"
        ])

        # Create New Case
        with tab1:

            st.subheader("Create Investigation Case")

            with st.form("create_case_form"):

                title = st.text_input("Case Title")

                investigator = st.text_input(
                    "Investigator Name"
                )

                description = st.text_area(
                    "Case Description"
                )

                submitted = st.form_submit_button(
                    "Create Case"
                )

                if submitted:

                    if not title.strip() or not investigator.strip():

                        st.error(
                            "Please fill in the required fields."
                        )

                    else:

                        try:

                            result = create_case(
                                title.strip(),
                                investigator.strip(),
                                description.strip()
                            )

                            st.success(
                                "Case creation request completed."
                            )

                            if result is not None:
                                st.write(result)

                        except Exception as error:

                            st.error(str(error))

        # View All Cases
        with tab2:

            st.subheader("Saved Investigation Cases")

            cases = view_cases()

            if cases:

                st.dataframe(
                    cases,
                    width="stretch"
                )

            else:

                st.info("No investigation cases found.")

    except Exception as error:

        st.error(str(error))
# Evidence Acquisition Page
elif page == "Evidence Acquisition":

    st.title("📁 Evidence Acquisition")

    st.write(
        "Acquire digital evidence and verify "
        "its integrity using SHA-256 hashing."
    )

    st.divider()

    filepath = st.text_input(
        "Enter Evidence File Path",
        placeholder="PRACTICE/sample_document.txt"
    )

    st.info(
        "The evidence file will be copied "
        "to the DFIT EVIDENCE folder."
    )

    if st.button("Acquire Evidence"):

        if not filepath.strip():

            st.error("Please enter an evidence file path.")

        else:

            try:

                result = acquire_evidence(
                    filepath.strip().strip('"')
                )

                st.subheader("Acquisition Results")

                if isinstance(result, dict):

                    for key, value in result.items():

                        st.write(f"**{key}:**", value)

                    if result.get("Integrity Verified") is True:

                        st.success(
                            "Evidence acquired and integrity verified!"
                        )

                    else:

                        st.info(
                            "Review the acquisition results above."
                        )

                else:

                    st.write(result)

            except Exception as error:

                st.error(str(error))

    st.divider()

    st.warning(
        "Only acquire evidence from authorized sources."
    )
# Hash Analysis Page
elif page == "Hash Analysis":

    import tempfile
    from pathlib import Path

    st.title("🔐 Cryptographic Hash Analysis")

    st.write("Calculate hashes of digital evidence.")

    uploaded_file = st.file_uploader(
        "Select Evidence File",
        key="hash_upload"
    )

    st.markdown("### OR")

    filepath = st.text_input(
        "Enter Evidence File Path"
    )

    if st.button("Calculate Hashes"):

        try:

            if uploaded_file is not None:

                with tempfile.TemporaryDirectory() as folder:

                    temp_path = Path(folder) / Path(uploaded_file.name).name

                    temp_path.write_bytes(
                        uploaded_file.getvalue()
                    )

                    result = calculate_hashes(
                        str(temp_path)
                    )

            elif filepath.strip():

                result = calculate_hashes(
                    filepath.strip().strip('"')
                )

            else:

                st.error("Please select a file or enter a file path.")
                st.stop()

            st.subheader("Hash Analysis Results")

            st.write(result)

            st.success("Hash analysis completed!")

        except Exception as error:

            st.error(str(error))

                # Integrity Checker Page
elif page == "Integrity Checker":

    st.title("🛡️ Evidence Integrity Checker")

    st.write(
        "Check whether digital evidence has been modified."
    )

    filepath = st.text_input(
        "Enter Evidence File Path"
    )

    original_hash = st.text_input(
        "Enter Original SHA-256 Hash"
    )

    if st.button("Verify Integrity"):

        if not filepath.strip() or not original_hash.strip():

            st.error("Please fill in both fields.")

        else:

            try:

                result = verify_integrity(
                    filepath.strip().strip('"'),
                    original_hash.strip().lower()
                )

                st.subheader("Integrity Verification Results")

                st.write(result)

            except Exception as error:

                st.error(str(error))
# File Signature Analysis Page
elif page == "File Signature Analysis":

    st.title("🔍 File Signature Analysis")

    st.write(
        "Identify the actual file type and detect "
        "misleading file extensions."
    )

    filepath = st.text_input(
        "Enter Evidence File Path"
    )

    if st.button("Analyze File"):

        if not filepath.strip():

            st.error("Please enter a file path.")

        else:

            try:

                result = analyze_file(
                    filepath.strip().strip('"')
                )

                st.subheader("File Analysis Results")

                st.write(result)

                st.success("File analysis completed!")

            except Exception as error:

                st.error(str(error))  
# File Metadata Page
elif page == "File Metadata":

    st.title("📄 File Metadata Analysis")

    st.write(
        "Extract file information and timestamps "
        "for digital forensic investigation."
    )

    filepath = st.text_input(
        "Enter Evidence File Path"
    )

    if st.button("Extract Metadata"):

        if not filepath.strip():

            st.error("Please enter a file path.")

        else:

            try:

                result = extract_metadata(
                    filepath.strip().strip('"')
                )

                st.subheader("File Metadata Results")

                st.write(result)

                st.success("Metadata extracted successfully!")

            except Exception as error:

                st.error(str(error))    
# Image Metadata Page
elif page == "Image Metadata":

    st.title("📷 Image Metadata Analysis")

    st.write(
        "Extract image information and EXIF metadata "
        "for digital forensic investigation."
    )

    filepath = st.text_input(
        "Enter Image File Path"
    )

    if st.button("Extract Image Metadata"):

        if not filepath.strip():

            st.error("Please enter an image file path.")

        else:

            try:

                result = extract_image_metadata(
                    filepath.strip().strip('"')
                )

                st.subheader("Image Metadata Results")

                st.write(result)

                st.success(
                    "Image metadata extracted successfully!"
                )

            except Exception as error:

                st.error(str(error)) 
# GPS Analysis Page
elif page == "GPS Analysis":

    st.title("🌍 GPS Metadata Analysis")

    st.write(
        "Extract geographical coordinates from images."
    )

    filepath = st.text_input(
        "Enter Image File Path"
    )

    if st.button("Extract GPS Information"):

        if not filepath.strip():

            st.error("Please enter an image file path.")

        else:

            try:

                result = extract_gps(
                    filepath.strip().strip('"')
                )

                st.subheader("GPS Analysis Results")

                st.write(result)

            except Exception as error:

                st.error(str(error)) 
# Log Analysis Page
elif page == "Log Analysis":

    st.title("📊 Security Log Analysis")

    st.write(
        "Analyze security logs to identify suspicious activities."
    )

    filepath = st.text_input(
        "Enter Log File Path"
    )

    if st.button("Analyze Logs"):

        if not filepath.strip():

            st.error("Please enter a log file path.")

        else:

            try:

                result = analyze_logs(
                    filepath.strip().strip('"')
                )

                st.subheader("Log Analysis Results")

                st.write(result)

                st.success("Log analysis completed!")

            except Exception as error:

                st.error(str(error))  
# Memory Triage Page
elif page == "Memory Triage":

    st.title("💻 Live Memory Triage")

    st.write(
        "Examine current system memory information."
    )

    st.info(
        "This module analyzes the current computer."
    )

    if st.button("Analyze System Memory"):

        try:

            result = analyze_memory()

            st.subheader("Memory Analysis Results")

            st.write(result)

            st.success("Memory analysis completed!")

        except Exception as error:

            st.error(str(error))         
# Process Analysis Page
elif page == "Process Analysis":

    st.title("💻 Live Process Analysis")

    st.write(
        "Examine running processes on the current computer."
    )

    st.info(
        "This module collects live process information."
    )

    if st.button("Analyze Running Processes"):

        try:

            result = analyze_processes()

            st.subheader("Process Analysis Results")

            if isinstance(result, list):

                st.metric("Total Entries", len(result))

                st.dataframe(result)

            else:

                st.write(result)

            st.success("Process analysis completed!")

        except Exception as error:

            st.error(str(error))   
# Chain of Custody Page
elif page == "Chain of Custody":

    st.title("🔗 Chain of Custody")

    st.write(
        "Record and track digital evidence handling."
    )

    try:

        initialize_database()
        initialize_custody()

        case_id = st.text_input("Enter Case ID")

        filepath = st.text_input("Enter Evidence File Path")

        investigator = st.text_input("Investigator Name")

        action = st.selectbox(
            "Evidence Action",
            [
                "Acquired",
                "Examined",
                "Transferred",
                "Verified",
                "Stored"
            ]
        )

        remarks = st.text_area("Remarks")

        if st.button("Save Custody Record"):

            if not case_id.strip() or not filepath.strip() or not investigator.strip():

                st.error("Please fill in all required fields.")

            else:

                result = add_custody_record(
                    case_id.strip(),
                    filepath.strip().strip('"'),
                    investigator.strip(),
                    action,
                    remarks.strip()
                )

                st.subheader("Chain of Custody Record")

                st.write(result)

                st.success("Custody record saved successfully!")
                st.divider()

        if case_id.strip():
            custody_records = load_custody_records(
                case_id.strip()
            )

            render_result_table(
                custody_records,
                title="🔗 Chain of Custody Records",
                filename="custody_records.csv",
                key="custody_table"
            )

        else:
            st.info("Enter a Case ID to view custody records.")     
    except Exception as error:

        st.error(str(error))    
        # Investigation History Page
elif page == "Investigation History":

    import pandas as pd

    st.title("📋 Investigation History")

    st.write(
        "Retrieve, examine and export previous investigation records."
    )

    case_id = st.text_input(
        "Enter Case ID",
        key="history_case_id"
    )

    if st.button("View Investigation History"):

        if not case_id.strip():

            st.warning("Please enter a Case ID.")

        else:

            st.session_state["history_selected_case"] = case_id.strip()

    selected_case = st.session_state.get(
        "history_selected_case"
    )

    if selected_case:

        try:

            result = get_investigation_history(
                selected_case
            )

            if result:

                case_details = result.get("Case Details")
                custody_records = result.get("Custody Records")

                st.divider()

                st.subheader("📁 Investigation Overview")

                st.caption(f"Selected Case: {selected_case}")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Case Details",
                    "Available" if case_details else "Not Found"
                )

                col2.metric(
                    "Custody Records",
                    len(custody_records) if custody_records else 0
                )

                st.divider()

                tab1, tab2 = st.tabs([
                    "📁 Case Details",
                    "🔗 Custody Records"
                ])

                with tab1:

                    if case_details:

                        if isinstance(case_details, dict):

                            case_df = pd.DataFrame(
                                [case_details]
                            )

                        else:

                            case_df = pd.DataFrame(
                                case_details
                            )

                        render_result_table(
                            case_df,
                            title="Case Information",
                            filename="case_details.csv",
                            key="history_case_table"
                        )

                    else:

                        st.info("No case details found.")

                with tab2:

                    if custody_records:

                        custody_df = pd.DataFrame(
                            custody_records
                        )

                        render_result_table(
                            custody_df,
                            title="Chain of Custody History",
                            filename="investigation_custody.csv",
                            key="history_custody_table"
                        )

                    else:

                        st.info("No custody records found.")

            else:

                st.warning("No investigation records found.")

        except Exception as error:

            st.error(str(error))


# Timeline Analysis Page
elif page == "Timeline Analysis":

    st.title("⏳ Timeline Analysis")

    st.write(
        "Reconstruct digital events in chronological order."
    )

    tab1, tab2, tab3 = st.tabs([
        "Log Timeline",
        "File Timeline",
        "Combined Timeline"
    ])

    
    # Log Timeline
    with tab1:

        st.subheader("Security Log Timeline")

        log_path = st.text_input(
            "Enter Log File Path",
            key="timeline_log"
        )

        if st.button("Generate Log Timeline"):

            st.session_state.pop("log_timeline_results", None)

            try:

                result = analyze_timeline(
                    log_path.strip().strip('"')
                )

                st.session_state["log_timeline_results"] = result

                st.success("Log timeline generated!")

            except Exception as error:

                st.error(str(error))

        if "log_timeline_results" in st.session_state:

            st.subheader("Log Timeline Results")

            render_timeline_charts(
                st.session_state["log_timeline_results"],
                key_prefix="log_timeline"
            )



       # File Timeline
    with tab2:

        st.subheader("File Activity Timeline")

        filepath = st.text_input(
            "Enter Evidence File Path",
            key="timeline_file"
        )

        if st.button("Generate File Timeline"):

            st.session_state.pop(
                "file_timeline_result", None
            )

            try:

                result = analyze_file_timeline(
                    filepath.strip().strip('"')
                )

                st.session_state[
                    "file_timeline_result"
                ] = result

            except Exception as error:

                st.error(str(error))

            if "file_timeline_result" in st.session_state:

             st.subheader("File Timeline Results")

             render_timeline_charts(
                st.session_state["file_timeline_result"],
                key_prefix="file_timeline"
            )

             st.success("File timeline generated!")
    # Combined Timeline
    with tab3:

        st.subheader("Combined Investigation Timeline")

        combined_log = st.text_input(
            "Enter Log File Path",
            key="combined_log"
        )

        combined_evidence = st.text_input(
            "Enter Evidence File Path",
            key="combined_evidence"
        )

       
        if st.button("Generate Combined Timeline"):

            st.session_state.pop("combined_timeline_result", None)

            try:
                import pandas as pd

                result = generate_combined_timeline(
                    combined_log.strip().strip('"'),
                    combined_evidence.strip().strip('"')
                )

                records = pd.read_csv(
                    result["Report Path"]
                ).to_dict("records")

                st.session_state["combined_timeline_result"] = {
                    "summary": result,
                    "records": records
                }

            except Exception as error:
                st.error(str(error))

        if "combined_timeline_result" in st.session_state:

            combined_data = st.session_state[
                "combined_timeline_result"
            ]

            summary = combined_data["summary"]

            st.subheader("Combined Timeline Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Log Events",
                summary["Log Events"]
            )

            col2.metric(
                "File Events",
                summary["File Events"]
            )

            col3.metric(
                "Total Events",
                summary["Total Events"]
            )

            render_timeline_charts(
                combined_data["records"],
                key_prefix="combined_timeline"
            )

            st.caption(
                f"Report saved at: {summary['Report Path']}"
            )

            st.success("Combined timeline generated!")

                # Report Generation
elif page == "Report Generation":

    st.title("📑 Forensic Report Generation")

    st.write(
        "Generate digital forensic investigation reports."
    )

    st.divider()

    report_type = st.selectbox(
        "Select Report Type",
        [
            "Basic Report",
            "Professional Report",
            "Advanced Report"
        ]
    )

    case_id = st.text_input("Enter Case ID")

    if report_type == "Basic Report":

        case_title = st.text_input("Enter Case Title")

        investigator = st.text_input(
            "Enter Investigator Name"
        )

        findings = st.text_area(
            "Enter Investigation Findings"
        )

        if st.button("Generate Basic Report"):

            try:

                result = generate_basic_report(
                    case_id.strip(),
                    case_title.strip(),
                    investigator.strip(),
                    findings.strip()
                )

                st.subheader("Report Results")

                st.write(result)

                st.success(
                    "Basic report generated!"
                )

            except Exception as error:

                st.error(str(error))

    else:

        evidence_path = st.text_input(
            "Enter Evidence File Path"
        )

        log_path = st.text_input(
            "Enter Security Log File Path"
        )

        if st.button("Generate Report"):

            try:

                if report_type == "Professional Report":

                    result = generate_professional_report(
                        case_id.strip(),
                        evidence_path.strip().strip('"'),
                        log_path.strip().strip('"')
                    )

                else:

                    result = generate_advanced_report(
                        case_id.strip(),
                        evidence_path.strip().strip('"'),
                        log_path.strip().strip('"')
                    )

                st.subheader("Report Results")

                st.write(result)

                st.success(
                    "Forensic report generated!"
                )

            except Exception as error:

                st.error(str(error))

    st.info(
        "Check the DFIT REPORTS folder "
        "for generated reports."
    )                                                                                            
# Other module pages
else:

    st.title(page)

    st.info(
        "This module will be connected "
        "to the forensic backend in the next step."
    )


# Footer
st.divider()

st.caption(
    "DFIT | Digital Forensics Investigation Toolkit | Version 1.0"
)
