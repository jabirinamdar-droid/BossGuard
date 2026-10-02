# BossGuard – Technical Architecture & Module Walkthrough Guide
**Educational Defensive Cybersecurity Prototype (Zero-Execution Architecture)**

---

## 1. Quick Start: How to Run on Windows

Open Command Prompt (`cmd`) and run:
```cmd
cd C:\Users\ADMIN\.gemini\antigravity\scratch\BossGuard
.venv\Scripts\activate.bat
streamlit run app.py
```
Streamlit will launch locally in your browser at `http://localhost:8501`.

---

## 2. Directory Structure & File Roles

```
BossGuard/
│
├── app.py                     # Main Streamlit application & SOC Console logic
├── requirements.txt           # Dependencies (Streamlit)
├── verify_engine.py           # Automated unit test suite verifying scoring logic
│
├── uploads/                   # Staging folder for ingested files
├── quarantine/                # Isolated storage for high-risk files (.isolated extension)
├── reports/                   # Saved security audit reports (.txt)
│
├── test_samples/              # 100% Harmless dummy files for demonstration
│   ├── test.txt               # TC-1: Normal document (Score: 0, LOW)
│   ├── helper.dll             # TC-2: Standalone DLL (Score: 20, LOW)
│   ├── Account_Audit.zip      # TC-3: ZIP with EXE (Score: 50, MEDIUM)
│   ├── Statement_of_Account.zip # TC-4: Full I4C Boss Scam simulation (Score: 80, HIGH)
│   └── generate_samples.py    # Script to regenerate dummy test files
│
├── .streamlit/
│   └── config.toml            # Dark SOC Theme configuration
│
└── .venv/                     # Isolated Python virtual environment
```

---

## 3. Core Module Engineering & Logic (English + Hinglish)

### Module 1: File Ingestion & Memory Handling
* **In English:** Streamlit's `st.file_uploader` receives the raw file buffer as an in-memory `UploadedFile` object. We read bytes directly via `uploaded_file.read()`. The file is never saved as an active executable on the host file system.
* **In Hinglish:** *Jab user file upload karta hai, hum use hard drive par save karke launch nahi karte. Hum file ke bytes direct memory (RAM) me read karte hain. Isse file operating system se bilkul isolated rehti hai aur accidental execution ka zero chance hota hai.*

### Module 2: SHA-256 Cryptographic Hashing
* **In English:** We use Python’s built-in `hashlib.sha256()`. A cryptographic hash generates an irreversible 64-character hexadecimal digest representing the file's unique digital fingerprint. If even 1 bit of the file changes, the hash changes completely (Avalanche effect).
* **In Hinglish:** *SHA-256 file ka digital fingerprint (Aadhaar card) hai. Chahe attacker file ka naam badal de, uske SHA-256 hash se file ko uniquely identify aur forensic report me record kiya ja sakta hai.*

### Module 3: Safe ZIP Archive Inspection
* **In English:** Using Python's standard `zipfile.ZipFile(io.BytesIO(file_bytes), 'r')`, BossGuard inspects the container table of contents (`zf.namelist()`) without extracting files to disk. It detects nested `.exe`, `.dll`, and script extensions (`.bat`, `.cmd`, `.ps1`, `.vbs`).
* **In Hinglish:** *Real-world Boss Scam me attacker `.zip` file bhejte hain jisme `.exe` aur `.dll` chhupe hote hain. BossGuard Python ke `zipfile` module se archive ko un-zip kiye bina andar ki file list scan karta hai. File extract nahi hoti, isliye malware execute nahi ho sakta.*

### Module 4: Heuristic Risk Scoring Engine
* **Formula:** $\text{Risk Score} = \min(100, \sum \text{Indicators})$
* **Breakdown:**
  * Archive Container (`.zip`): **+10 pts**
  * Executable inside ZIP (`.exe`): **+30 pts**
  * Dynamic Link Library inside ZIP (`.dll`): **+30 pts** (DLL Sideloading risk)
  * Script inside ZIP (`.bat`, `.cmd`, `.ps1`, `.vbs`): **+20 pts**
  * Direct Executable (`.exe`): **+20 pts**
  * Direct Library (`.dll`): **+20 pts**
  * Keyword Lure (`statement`, `account`, `rbi`, `mca`, `payment`, `invoice`, `urgent`): **+10 pts**
* **Classification:**
  * `0 - 29`: **LOW** (Routine handling)
  * `30 - 59`: **MEDIUM** (Elevated suspicion)
  * `60 - 100`: **HIGH** (Critical threat; quarantine immediately)

### Module 5: Safe Quarantine & Neutralization
* **In English:** High-risk files are transferred into the local `quarantine/` repository and appended with an `.isolated` extension (e.g., `QUARANTINED_<timestamp>_<name>.isolated`). This prevents Windows File Explorer from recognizing it as a runnable executable even if double-clicked.
* **In Hinglish:** *Quarantine ka matlab hai sandigdha file ko alag lock-up me daalna. BossGuard file ke aage `.isolated` extension laga deta hai taaki agar koi galti se double click bhi kar de, toh Windows use run na kar sake.*

### Module 6: Incident Audit Report Generator
* **In English:** Generates a timestamped forensic-style audit report containing the file name, byte size, SHA-256 checksum, individual indicator scores, internal archive tree, and recommended containment actions.
* **In Hinglish:** *Ek formal incident report generate hoti hai jise student ya tier-1 analyst download kar sakta hai documentation aur presentation ke liye.*
