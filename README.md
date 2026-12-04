![DFIT Project Banner](assets/banner.png)


# 🛡️ DFIT – Digital Forensics Investigation Toolkit

### From Digital Evidence to Investigation

![Python](https://img.shields.io/badge/Python-Programming-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red)
![Platform](https://img.shields.io/badge/Platform-Windows-green)
![Modules](https://img.shields.io/badge/Investigation_Modules-15-orange)
![Project](https://img.shields.io/badge/Project-Academic-purple)

## 📌 Project Overview

DFIT (Digital Forensics Investigation Toolkit) is a portable,
Python-based forensic investigation application designed to
simplify preliminary digital forensic investigations.

It integrates 15 investigation modules into a centralized,
user-friendly interface for evidence acquisition, integrity
verification, forensic analysis, investigation tracking,
timeline reconstruction and report generation.

DFIT was developed as an individual B.Tech Cybersecurity
minor project.

## 🎯 Project Objectives

- Simplify digital forensic investigations.
- Integrate multiple forensic tools into one platform.
- Verify digital evidence integrity.
- Identify potentially suspicious activities.
- Maintain evidence-handling records.
- Generate structured forensic investigation reports.
- Support portable and offline investigations.

## 🚀 Key Features

| Module | Function |
|---|---|
| Dashboard | Investigation statistics and overview |
| Case Management | Create and manage investigation cases |
| Evidence Acquisition | Collect file-based evidence copies |
| Hash Analysis | Generate MD5, SHA-1 and SHA-256 hashes |
| Integrity Checker | Detect changes in file contents |
| File Signature Analysis | Identify recognized file formats |
| File Metadata | Extract file properties and timestamps |
| Image Metadata | Extract available EXIF information |
| GPS Analysis | Extract available image coordinates |
| Log Analysis | Identify suspicious log activities |
| Memory Triage | Examine live system information |
| Process Analysis | Examine running processes |
| Chain of Custody | Document evidence handling |
| Investigation History | Review investigation records |
| Timeline Analysis | Reconstruct chronological events |
| Report Generation | Generate PDF investigation reports |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Investigator] --> B[Streamlit Interface]
    B --> C[Python Application Engine]
    C --> D[Case Management]
    C --> E[Evidence Acquisition]
    C --> F[Forensic Analysis]
    D --> G[Local Investigation Storage]
    E --> G
    F --> G
    G --> H[Timeline and Report Generation]
```

## 🔄 Investigation Workflow

```mermaid
flowchart TD
    A[Create Investigation Case] --> B[Acquire Evidence]
    B --> C[Calculate Hash Values]
    C --> D[Verify Evidence Integrity]
    D --> E[Perform Forensic Analysis]
    E --> F[Record Chain of Custody]
    F --> G[Reconstruct Timeline]
    G --> H[Generate Investigation Report]
```

## 💻 Technologies Used

- Python
- Streamlit
- Pandas
- Hashlib
- Pillow
- ExifRead
- Psutil
- Plotly
- ReportLab
- Filetype
- Python-dateutil
- JSON and CSV
- Visual Studio Code

## 📂 Project Structure

```
DFIT/
├── MODULES/
├── DATABASE/
├── EVIDENCE/
├── PRACTICE/
├── REPORTS/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

Investigation data and generated reports are excluded
from the public source-code repository for privacy.

## ⚙️ Installation and Setup

### Prerequisites

- Windows operating system
- Compatible Python installation
- Internet connection for initial dependency installation

### Step 1: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 2: Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Step 3: Create local storage folders if missing

```powershell
New-Item -ItemType Directory -Force -Path DATABASE,EVIDENCE,REPORTS,PRACTICE
```

### Step 4: Launch DFIT

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The application should open in your web browser.

These setup instructions are pending final clean-install testing.

## 🖥️ Application Screenshots

Explore the working interface of DFIT, including
its dashboard and all 15 investigation modules.

### 1. Investigation Overview

| Dashboard | Case Management |
|---|---|
| ![Dashboard](screenshots/dashboard.png) | ![Case Management](screenshots/case_management.png) |

### 2. Evidence Acquisition and Integrity

| Evidence Acquisition | Hash Analysis |
|---|---|
| ![Evidence Acquisition](screenshots/evidence_acquisition.png) | ![Hash Analysis](screenshots/hash_analysis.png) |

| Integrity Checker | File Signature Analysis |
|---|---|
| ![Integrity Checker](screenshots/integrity_checker.png) | ![File Signature](screenshots/file_signature.png) |

### 3. Digital Evidence Examination

| File Metadata | Image Metadata |
|---|---|
| ![File Metadata](screenshots/file_metadata.png) | ![Image Metadata](screenshots/image_metadata.png) |

| GPS Analysis | Log Analysis |
|---|---|
| ![GPS Analysis](screenshots/gps_analysis.png) | ![Log Analysis](screenshots/log_analysis.png) |

### 4. Live System Investigation

| Memory Triage | Process Analysis |
|---|---|
| ![Memory Triage](screenshots/memory_triage.png) | ![Process Analysis](screenshots/process_analysis.png) |

### 5. Investigation Documentation

| Chain of Custody | Investigation History |
|---|---|
| ![Chain of Custody](screenshots/chain_of_custody.png) | ![Investigation History](screenshots/investigation_history.png) |

| Timeline Analysis | Report Generation |
|---|---|
| ![Timeline Analysis](screenshots/timeline.png) | ![Report Generation](screenshots/report.png) |

> All screenshots demonstrate academic and
> simulated forensic investigation activities.

---

## 🔍 Practical Case Study

### Suspicious Login Investigation

DFIT was tested using a simulated security log file.

| Analysis Result | Count |
|---|---:|
| Total log entries | 10 |
| Successful activities | 3 |
| Failed login attempts | 4 |
| Warnings | 2 |
| Errors | 1 |
| Combined timeline events | 13 |

The toolkit identified repeated failed login attempts
that required further investigation.

## 🔌 Portable Implementation

A separate USB-based version of DFIT was developed
with a bundled Python runtime.

The portable version was successfully tested on another
Windows laptop without a separately installed Python
environment.

The bundled portable runtime is not included in this
source-code repository.

## 🧪 Testing

The original DFIT application was tested for:

- Case creation
- Evidence acquisition
- Hash calculation
- Evidence integrity verification
- Metadata extraction
- Log analysis
- Process analysis
- Timeline visualization
- PDF report generation
- Offline portable execution

## 📚 Applications

- Cybersecurity education
- Digital forensics training
- Preliminary cybercrime investigation
- File tampering detection
- Evidence integrity verification
- Suspicious login investigation
- Incident response training

## ⚠️ Current Limitations

- Primarily developed and tested on Windows.
- Does not perform full physical disk imaging.
- Does not provide complete forensic RAM acquisition.
- Does not automatically recover deleted files.
- Suspicious indicators require human interpretation.
- Not independently certified for courtroom forensic use.

## 🔮 Future Enhancements

- Advanced memory forensics
- Deleted file recovery
- Network packet analysis
- Email forensics
- Mobile device forensics
- Cloud forensics
- Encrypted evidence storage
- AI-assisted suspicious activity detection
- Cross-platform compatibility

## 👩‍💻 Developer

**Ritika Sharma**

B.Tech Cybersecurity

Sagar Institute of Research & Technology, Bhopal

Areas of Interest:

- Digital Forensics
- Cybercrime Investigation
- Cybersecurity
- Governance, Risk and Compliance

## ⚖️ Disclaimer

DFIT is an academic and educational digital forensic
investigation toolkit.

Use this software only on systems and evidence that
you own or have explicit authorization to examine.

## ⭐ Support

Feedback and suggestions from the cybersecurity
community are welcome.

---

**DFIT — From Digital Evidence to Investigation.**
