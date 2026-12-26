# 🛡️ BossGuard — Cyber Threat Analysis Console

> **Educational Defensive Cybersecurity Tool** | Pre-Execution Static File Inspection & Risk Triage Prototype

![Python](https://img.shields.io/badge/Python-3.14-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.64-red?style=flat-square&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-7.1-green?style=flat-square&logo=plotly)
![Status](https://img.shields.io/badge/Status-Educational%20Prototype-orange?style=flat-square)
![License](https://img.shields.io/badge/License-Academic%20Use-lightgrey?style=flat-square)

---

## Problem Statement
Threat actors increasingly target professionals on messaging platforms (such as the **2026 I4C WhatsApp "Boss Scam" advisory**) using social engineering and disguised executable/archive payloads (`EXE`, `DLL`, double extensions, weaponized archives). Opening or testing suspicious attachments directly on a host risks immediate execution or DLL sideloading compromise.

## Solution
**BossGuard** provides a **zero-execution pre-execution static threat triage console** built with Python and Streamlit:
- Inspects files strictly in memory using `io.BytesIO` (never executes payloads, never calls `os.system`/`subprocess`, never loads DLLs).
- Computes SHA-256 cryptographic hashes, detects disguised EXE/DLL structures, evaluates heuristic risk on a `0–100` scale (`LOW`, `MEDIUM`, `HIGH`), isolates threats in a quarantine vault, and generates forensic audit reports (`.docx` / `.pptx`) with Plotly visual gauges.

## MITRE ATT&CK Coverage
| Technique ID | Tactic / Technique | How BossGuard Detects / Mitigates It |
| :--- | :--- | :--- |
| **T1566 / T1566.002** | Initial Access: Phishing / Spearphishing Link & Attachment | Designed around WhatsApp/messaging executive impersonation lures delivering malicious files. |
| **T1204.002** | Execution: User Execution (Malicious File) | Pre-execution static in-memory triage flags suspicious executables before a user opens them. |
| **T1036** | Defense Evasion: Masquerading | Flags misleading filenames, double extensions, and PE/executable headers disguised as routine documents. |
| **T1574.002** | Persistence / Privilege Escalation: DLL Side-Loading | Specifically detects `.dll` and archive payloads matching weaponized archive campaigns. |

---

## 📸 Screenshots

### Dashboard — SOC Console
![Dashboard](screenshots/Dashboard.png.png)

### High Risk Scan — Boss Scam Simulation
![High Risk Scan](screenshots/High%20Risk%20Scan.png.png)

### Threat Gauge
![Threat Gauge](screenshots/Threat_gauge.png.png)

### Scan History
![Scan History](screenshots/scan_history.png.png)

---

## 🎯 What is BossGuard?

BossGuard is an **educational defensive cybersecurity web application** built using Python and Streamlit.

It was developed as a practical academic project to demonstrate a complete **pre-execution static file analysis workflow** — inspired by the **2026 I4C WhatsApp Boss Scam Advisory** issued by the Ministry of Home Affairs, Government of India.

> ⚠️ **BossGuard is NOT an antivirus. It is a student-built educational prototype for safe pre-execution file triage.**

---

## 🚨 Case Study — I4C Boss Scam 2026

This tool is based on two real government advisories:

| Advisory | Date | Issued By |
|---|---|---|
| WhatsApp CEO Impersonation Fraud | 22 June 2026 | I4C / MHA, Govt. of India |
| Weaponized Archive Campaign | 7 August 2026 | I4C / MHA, Govt. of India |

**Attack Method:**
- Attacker scrapes company org charts via LinkedIn
- Creates fake WhatsApp profile with CEO photo
- Sends urgent message: *"Review Statement_of_Account.zip immediately"*
- Archive contains `.exe` + `.dll` → DLL Sideloading (MITRE T1574.002)
- Result: Endpoint compromise → WhatsApp Web session hijack → Financial fraud

---

## ✅ Features

| Feature | Description |
|---|---|
| 🔑 SHA-256 Hashing | Cryptographic fingerprint of every uploaded file |
| 📦 ZIP Inspection | Safe in-memory archive decomposition (no extraction) |
| 🔴 EXE/DLL Detection | Identifies executable and library payloads |
| 📜 Script Detection | Flags `.bat`, `.cmd`, `.ps1`, `.vbs` files |
| 🔑 Keyword Analysis | Detects social engineering lure filenames |
| 📊 Risk Scoring Engine | Transparent heuristic 0–100 score |
| 🎛️ Threat Gauge | Live Plotly speedometer visualization |
| 🕸️ Attack Radar Chart | Multi-vector spider chart threat map |
| 🔒 Quarantine Vault | Isolates files with `.isolated` extension |
| 📋 Incident Report | Downloadable forensic audit dossier |
| 📈 Scan History | Session-level scan analytics |

---

## 📊 Risk Scoring Formula

```
Risk Score = min(100, Σ Weight_i × Indicator_i)
```

| Indicator | Points |
|---|---|
| Archive Container (.zip) | +10 |
| Nested EXE inside ZIP | +30 |
| Nested DLL inside ZIP | +30 |
| Script (.bat/.cmd/.ps1/.vbs) in ZIP | +20 |
| Direct EXE upload | +20 |
| Direct DLL upload | +20 |
| Social Engineering Keyword Match | +10 |

| Score | Classification | Action |
|---|---|---|
| 0 – 29 | 🟢 LOW | Routine handling |
| 30 – 59 | 🟡 MEDIUM | Quarantine advised |
| 60 – 100 | 🔴 HIGH | Critical alert |

---

## 🧪 Practical Demo Files — Test Cases

| Test Case | File | Score | Result |
|---|---|---|---|
| TC-1 | `Demo_1_Annual_Meeting_Minutes.txt` | 0/100 | 🟢 LOW |
| TC-2 | `Demo_2_Standalone_Library.dll` | 20/100 | 🟢 LOW |
| TC-3 | `Demo_3_Project_Documentation.zip` | 10/100 | 🟢 LOW |
| TC-4 | `Demo_4_Urgent_Payment_Instructions.zip` | 40/100 | 🟡 MEDIUM |
| TC-5 | `Demo_5_MCA_Compliance_Audit.zip` | 50/100 | 🟡 MEDIUM |
| TC-6 | `Demo_6_Statement_of_Account.zip` | 80/100 | 🔴 HIGH |

> All demo files are **100% harmless dummy files** — no real malware.

---

## 🔒 Zero-Execution Guarantee

```
File bytes → io.BytesIO (RAM only)
         ↓
    NO subprocess
    NO os.system()
    NO DLL loading
    NO shell execution
    NO file extraction to disk
```

BossGuard **never executes** any uploaded file under any condition.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Core language |
| Streamlit 1.64 | SOC Web Interface |
| Plotly 7.1 | Interactive threat gauges & charts |
| hashlib | SHA-256 cryptographic digest |
| zipfile | Safe in-memory archive inspection |
| python-docx | Case study & report generation |
| python-pptx | Presentation generation |

---

## 🚀 How to Run

### Step 1 — Clone Repository
```bash
git clone https://github.com/jabirinamdar-droid/BossGuard.git
cd BossGuard
```

### Step 2 — Create Virtual Environment
```bash
python -m venv .venv
```

### Step 3 — Activate Environment
```bash
# Windows Command Prompt
.venv\Scripts\activate.bat

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

### Step 4 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5 — Run BossGuard
```bash
streamlit run app.py
```

Then open **http://127.0.0.1:8501** in your browser.

**OR — One-Click Launch (Windows):**
```
Double-click: run_bossguard.bat
```

---

## 📁 Project Structure

```
BossGuard/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── run_bossguard.bat               # One-click Windows launcher
│
├── practical_demo_files/           # 6 harmless demo files (TC-1 to TC-6)
│   ├── Demo_1_Annual_Meeting_Minutes.txt
│   ├── Demo_2_Standalone_Library.dll
│   ├── Demo_3_Project_Documentation.zip
│   ├── Demo_4_Urgent_Payment_Instructions.zip
│   ├── Demo_5_MCA_Compliance_Audit.zip
│   └── Demo_6_Statement_of_Account.zip
│
├── screenshots/                    # Tool screenshots
│
├── BossGuard_Case_Study.docx       # Full academic case study
├── BossGuard_Presentation.pptx     # PowerPoint presentation
├── BossGuard_Tool_Explanation_and_Viva_Guide.docx
│
├── .streamlit/
│   └── config.toml                 # Dark SOC theme config
│
└── .venv/                          # Virtual environment (not in repo)
```

---

## 👨‍💻 Developed By

| Name | Class |
|---|---|
| **Jabir Inamdar** | TY BSC CDS — H3 |
| **Prathamesh Thakur** | TY BSC CDS — H3 |

---

## 📚 References

- I4C Advisory — WhatsApp Boss Scam, 22 June 2026, Ministry of Home Affairs, Govt. of India
- I4C Advisory — Weaponized Archive Campaign, 7 August 2026, Ministry of Home Affairs, Govt. of India
- MITRE ATT&CK — T1574.002: DLL Side-Loading
- DPDPA 2023 — Digital Personal Data Protection Act

---

> *This tool was developed purely for academic and educational purposes. It demonstrates defensive cybersecurity concepts and should not be used as a replacement for commercial security solutions.*
