# BOSSGUARD TOOL: COMPLETE COMPONENT & FEATURE GUIDE
**How Every Single Part of the BossGuard Console Works (Simple English + Hinglish)**

---

## 1. Top Header & Live Telemetry Badges

```
[● TELEMETRY: ONLINE]  [● ENGINE: STATIC SAFE (ZERO EXECUTION)]  [● EXECUTION GUARD: ACTIVE]
```

### What is it?
The top header provides real-time system status indicators confirming the defensive console is operating securely.

### How does it work?
* **Telemetry: Online:** Confirms the Python web server is listening and ready to receive uploads.
* **Engine: Static Safe:** Confirms that dynamic execution is disabled. All analysis functions parse byte data without invoking operating system loaders.
* **Execution Guard: Active:** Confirms that child processes (`subprocess.Popen`, `os.system`) are prohibited.

### In Hinglish:
* *Ye top bar examiner ko batata hai ki tool safe mode me hai. 'Execution Guard: Active' ka matlab hai ki system me koi bhi binary ya script launch nahi hogi — sab kuch RAM ke andar memory me inspect hoga.*

---

## 2. Top KPI Statistics Cards

```
[ INGESTED ARTIFACTS ]  [ CRITICAL THREATS (HIGH) ]  [ QUARANTINE VAULTED ]  [ DETONATION GUARD ]
```

### What is it?
Live session performance counters displaying analysis activity during the active browser session.

### How does it work?
* **Ingested Artifacts:** Counts total files evaluated in `st.session_state.scan_history`.
* **Critical Threats:** Filter query that counts how many scans resulted in `level == 'HIGH'`.
* **Quarantine Vaulted:** Reads the `quarantine/` folder on disk and counts files with the `.isolated` extension.
* **Detonation Guard:** Displays `100% BLOCKED` reflecting zero child-process execution.

### In Hinglish:
* *Ye live counters hain jo batate hain ki is session me kitni files scan huin, kitni High Risk nikli, aur kitni files quarantine locker me band hain.*

---

## 3. File Ingestion Dropzone (`st.file_uploader`)

### What is it?
The file upload interface where users select or drag-and-drop suspicious files.

### How does it work safely?
1. The user selects a file (e.g., `Statement_of_Account.zip`).
2. Streamlit reads the raw bytes into memory (`uploaded_file.read()`).
3. **Safety Guarantee:** The file is NOT saved as an active `.exe` on the desktop or Windows disk. It remains an in-memory buffer (`io.BytesIO`).

### In Hinglish:
* *File uploader se file hard drive par save nahi hoti. Ye Python ke memory buffer me aati hai taaki agar koi real malware bhi daale, toh Windows use run na kar sake.*

---

## 4. Cryptographic Fingerprint (SHA-256 Digest)

### What is it?
A 64-character unique hexadecimal string representing the exact mathematical fingerprint of the file.

### How does it work?
* We use Python's built-in `hashlib.sha256()`.
* Every byte of the file is processed through the Secure Hash Algorithm (SHA-256).
* **Properties:**
  * **Deterministic:** The same file always produces the exact same hash.
  * **Avalanche Effect:** If an attacker changes even 1 letter or byte in the file, the entire hash changes completely.
  * **Irreversible:** You cannot reverse a hash back into the original file.

### In Hinglish:
* *SHA-256 file ka digital fingerprint (Aadhaar number) hai. Chahe attacker file ka naam badal kar `Invoice.pdf` kar de, uska hash wahi rahega aur hum use uniquely identify kar sakte hain.*

---

## 5. Dynamic Speedometer Threat Gauge (Plotly Gauge)

### What is it?
An interactive circular dial meter indicating the computed heuristic threat level from $0$ to $100$.

### How does it work?
* Built using `plotly.graph_objects.Indicator(mode="gauge+number")`.
* It takes the integer score calculated by `compute_risk_score()` and renders a color-coded gauge:
  * `0 - 30`: Green zone (LOW)
  * `30 - 60`: Amber zone (MEDIUM)
  * `60 - 100`: Red zone (HIGH)

### In Hinglish:
* *Jaise car ka speedometer hota hai, waise hi ye threat meter hai. Agar score 80 hai, toh needle 80 par jaati hai aur dial red color me glow karta hai.*

---

## 6. Multi-Vector Attack Radar (Spider Chart)

### What is it?
A glowing polygon chart that evaluates the uploaded file across 5 distinct threat dimensions.

### The 5 Dimensions:
1. **Container Evasion:** Evaluates if the file is hidden inside an archive (`.zip`).
2. **Executable Threat:** Evaluates if a Windows PE executable (`.exe`) is present.
3. **Sideloading Risk:** Evaluates if a companion library (`.dll`) is co-located with an executable.
4. **Script Dropper:** Evaluates if automated scripts (`.bat`, `.cmd`, `.ps1`, `.vbs`) are present.
5. **Social Engineering:** Evaluates if lure keywords (`statement`, `rbi`, `mca`, `urgent`) are in the filename.

### How does it work?
* Built using `plotly.graph_objects.Scatterpolar`.
* Generates an attack profile polygon visualizing which vectors are being actively targeted.

### In Hinglish:
* *Ye chart dikhata hai ki attack kis category ka hai. For example, `Statement_of_Account.zip` me Container Evasion, Executable Threat, Sideloading, aur Social Engineering sab 100% trigger hote hain, isliye bada polygon banta hai.*

---

## 7. Container Decomposition Tree (Archive Inspection)

### What is it?
An automated file explorer tree that displays all files hidden inside a ZIP archive.

### How does it work safely?
* Uses `zipfile.ZipFile(io.BytesIO(file_bytes), 'r')`.
* Calls `zf.namelist()` to extract only the directory metadata.
* It parses names without extracting files to the file system.
* It flags files with color-coded pills:
  * 🔴 `[EXECUTABLE]` for `.exe`
  * 🟠 `[LIBRARY (DLL)]` for `.dll`
  * 🟡 `[SCRIPT]` for `.bat`, `.cmd`, `.ps1`, `.vbs`
  * 📄 `[DOCUMENT]` for `.txt`, `.pdf`, `.docx`

### In Hinglish:
* *Ye archive ka X-Ray machine hai. Bina ZIP file ko extract kiye, ye andar ke saare files list karta hai aur red/orange tags se dikhata hai ki andar executable ya DLL chhupa hua hai.*

---

## 8. Heuristic Scoring Engine Formula

### The Formula:
$$\text{Risk Score} = \min\left(100, \sum \text{Indicators}\right)$$

### Point Breakdown Table:
| Indicator | Points | Why this score? |
| :--- | :---: | :--- |
| **Archive Container (`.zip`)** | **+10** | Archives obscure contents from immediate OS file checks. |
| **Nested Executable (`.exe`) in ZIP** | **+30** | Very common malware delivery technique. |
| **Nested DLL (`.dll`) in ZIP** | **+30** | Directly models the I4C DLL Sideloading attack pattern. |
| **Nested Script (`.bat`, `.ps1`) in ZIP** | **+20** | Automates malicious execution. |
| **Direct Executable (`.exe`)** | **+20** | Direct standalone binary ingestion. |
| **Direct Dynamic Library (`.dll`)** | **+20** | Direct standalone library ingestion. |
| **Campaign Keyword Match** | **+10** | Matches words: `statement`, `account`, `rbi`, `mca`, `payment`, `urgent`. |

### Upper Bound:
* The score is capped at `100` using Python's `min(100, score)`.

### In Hinglish:
* *Ye transparent rule-based formula hai. Har indicator ke points judte hain. Jaise `Statement_of_Account.zip` me: ZIP container (+10) + EXE inside (+30) + DLL inside (+30) + Keyword statement/account (+10) = 80 Points (High Risk).*

---

## 9. Quarantine Isolation Action (`🔒 ISOLATE TO QUARANTINE`)

### What is it?
A defensive containment mechanism that safely moves suspicious files out of harm's way.

### How does it work safely?
1. The user clicks "Isolate to Quarantine".
2. The file bytes are written into the `quarantine/` directory.
3. **The Neutralization Technique:** The file is renamed to:  
   `QUARANTINED_<timestamp>_<original_name>.isolated`
4. The `.isolated` extension prevents Windows from recognizing it as a program or archive, ensuring it cannot execute even if accidentally double-clicked.

### In Hinglish:
* *Quarantine ka matlab hai jail. File ke aage `.isolated` extension lag jaata hai. Agar koi user galti se us file par double click bhi kare, toh Windows use launch nahi kar sakta kyunki uski extension badal chuki hai.*

---

## 10. Incident Audit Dossier (`📋 EXPORT AUDIT DOSSIER`)

### What is it?
A downloadable, formal incident response security report (`.txt`).

### What does it contain?
* Execution Timestamp (UTC).
* Target Filename and Byte Size.
* Cryptographic SHA-256 Digest.
* Computed Heuristic Score and Risk Tier.
* Itemized Threat Indicators list with point values and context.
* Container Decomposition File Tree.
* Recommended Containment Directives.

### In Hinglish:
* *Ye formal audit report hai jo forensics ya management ke documentation ke liye download ho sakti hai.*

---

## 11. Sidebar Navigation Views

1. **Threat Analyzer:** The main operational console where files are uploaded and analyzed.
2. **Threat Radar & Metrics:** Global session analytics showing threat index comparisons and tier ratios.
3. **Scan History:** Audit trail of all files scanned in the current session.
4. **Quarantine Locker:** File vault where isolated artifacts can be inspected or purged.
5. **About & Threat Context:** Detailed academic background explaining the I4C 2026 advisories.
