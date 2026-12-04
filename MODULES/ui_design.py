import streamlit as st


def apply_theme():

    st.html("""
<style>

.stApp {
    background: #080f1c;
    color: #e2e8f0;
}

[data-testid="stHeader"] {
    background: #080f1c;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar design */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #0b1525, #14283e
    );
    border-right: 1px solid #254762;
}

[data-testid="stSidebar"] label {
    padding: 7px;
    border-radius: 8px;
}

[data-testid="stSidebar"] label:hover {
    background: #16405b;
}
/* Professional sidebar navigation */

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 8px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #16405b;
}

[data-testid="stSidebar"] label:has(input:checked) {
    background: #16405b;
    border-left: 3px solid #22d3ee;
}

[data-testid="stSidebar"] label:has(input:checked) p {
    color: #22d3ee !important;
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radio"][aria-checked="true"] {
    background-color: #22d3ee !important;
}
/* Headings */

h1 {
    color: #22d3ee !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #7dd3fc !important;
}

/* Dashboard metric cards */

[data-testid="stMetric"] {
    background: #111e30;
    padding: 22px;
    border: 1px solid #254762;
    border-top: 3px solid #22d3ee;
    border-radius: 14px;
    box-shadow: 0 5px 20px #00000040;
}

[data-testid="stMetricValue"] {
    color: #22d3ee !important;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    background: #0369a1;
    color: white;
    border: 1px solid #38bdf8;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #0284c7;
    color: white;
    border-color: #67e8f9;
}

/* Input fields */

.stTextInput input,
.stTextArea textarea {
    background: #111e30 !important;
    color: #e2e8f0 !important;
    border-radius: 8px;
}

/* File upload section */

[data-testid="stFileUploaderDropzone"] {
    background: #111e30;
    border: 2px dashed #22d3ee;
    border-radius: 14px;
    padding: 20px;
}

/* Tables */

[data-testid="stDataFrame"] {
    border: 1px solid #254762;
    border-radius: 12px;
}

/* Expandable sections */

[data-testid="stExpander"] {
    background: #111e30;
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
""")