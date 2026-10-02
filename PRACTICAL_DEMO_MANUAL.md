# BossGuard – Practical Demo Manual & Viva Presentation Script
**Course:** TY CDS / Cybersecurity Project  
**Tool:** BossGuard Threat Analysis Console  

---

## 📁 Practical Demo Folder Overview
All 6 demo files are located in:  
`C:\Users\ADMIN\.gemini\antigravity\scratch\BossGuard\practical_demo_files\`

```
practical_demo_files/
│
├── Demo_1_Annual_Meeting_Minutes.txt       (Score:  0/100 -> LOW RISK)
├── Demo_2_Standalone_Library.dll           (Score: 20/100 -> LOW RISK)
├── Demo_3_Project_Documentation.zip        (Score: 10/100 -> LOW RISK)
├── Demo_4_Urgent_Payment_Instructions.zip  (Score: 40/100 -> MEDIUM RISK)
├── Demo_5_MCA_Compliance_Audit.zip         (Score: 50/100 -> MEDIUM RISK)
└── Demo_6_Statement_of_Account.zip         (Score: 80/100 -> HIGH RISK)
```

---

## 🎯 6 Practical Demonstration Scenarios (Script for Teacher)

### 🟢 Scenario 1: Normal Office Document
* **File to Upload:** `Demo_1_Annual_Meeting_Minutes.txt`
* **Score:** **0 / 100 (LOW RISK - Green)**
* **What to Show:**
  * File Intelligence shows SHA-256 fingerprint.
  * Zero indicators flagged.
  * System recommends: *"Routine handling"*.
* **English Explanation:**
  > *"Ma'am/Sir, this is our control test. It proves BossGuard does not generate false alarms on standard corporate documents. Since it is a plain text file without binaries or suspicious keywords, the score is 0/100."*
* **Hinglish Explanation:**
  > *"Ma'am, ye baseline test hai jo dikhata hai ki normal office document par false positive nahi aata. Isme koi executable ya script nahi hai, isliye score 0/100 LOW hai."*

---

### 🟢 Scenario 2: Standalone Dynamic Link Library (Direct DLL)
* **File to Upload:** `Demo_2_Standalone_Library.dll`
* **Score:** **20 / 100 (LOW RISK - Green)**
* **Indicators Flagged:**
  * Direct Dynamic Link Library (`.dll`) = **+20 pts**
* **English Explanation:**
  > *"When an uncompressed `.dll` is uploaded directly, BossGuard flags an informational indicator (+20 pts). Because it is not packaged inside an evasive archive or paired with an executable, it remains in the LOW tier."*
* **Hinglish Explanation:**
  > *"Agar koi direct `.dll` file upload kare, toh system 20 points add karta hai. Ye developer ya staging file ho sakti hai, isliye bina archive ke ye low risk informational alert rehta hai."*

---

### 🟢 Scenario 3: Legitimate Benign ZIP Archive
* **File to Upload:** `Demo_3_Project_Documentation.zip`
* **Score:** **10 / 100 (LOW RISK - Green)**
* **Indicators Flagged:**
  * Compressed Archive Container (`.zip`) = **+10 pts**
* **Archive Decomposition Panel:** Shows benign files (`overview.txt`, `architecture_diagram.txt`, `license.txt`).
* **English Explanation:**
  > *"This test proves BossGuard does not penalize every ZIP file indiscriminately. The archive container adds a baseline 10 points for encapsulation, but since all internal files are benign text files, it is classified safely as LOW RISK."*
* **Hinglish Explanation:**
  > *"Ye test dikhata hai ki BossGuard har ZIP file ko virus nahi bolta. ZIP container ka baseline 10 points milta hai, par andar saari harmless files hain, isliye overall score sirf 10/100 LOW rehta hai."*

---

### 🟡 Scenario 4: Urgent Script Dropper Archive
* **File to Upload:** `Demo_4_Urgent_Payment_Instructions.zip`
* **Score:** **40 / 100 (MEDIUM RISK - Amber)**
* **Indicators Flagged:**
  * Compressed Archive (`+10 pts`)
  * Script inside ZIP: `update_payment_registry.bat` (`+20 pts`)
  * Suspicious Social-Engineering Keywords: `urgent`, `payment` (`+10 pts`)
* **English Explanation:**
  > *"In this scenario, an attacker tries to drop an automated batch script inside a ZIP file using payment-related urgency. BossGuard detects the hidden `.bat` file and social engineering keywords without executing the script, resulting in 40/100 MEDIUM RISK."*
* **Hinglish Explanation:**
  > *"Yahan attacker ne urgent payment ka bahana banakar archive ke andar `.bat` script bheji hai. BossGuard ne script ko run kiye bina detect kiya, keywords match kiye, aur 40/100 MEDIUM RISK alert diya."*

---

### 🟡 Scenario 5: Statutory Compliance Impersonation (I4C Advisory)
* **File to Upload:** `Demo_5_MCA_Compliance_Audit.zip`
* **Score:** **50 / 100 (MEDIUM RISK - Amber)**
* **Indicators Flagged:**
  * Compressed Archive (`+10 pts`)
  * Executable inside ZIP: `MCA_Form_Portal.exe` (`+30 pts`)
  * Regulatory Keyword: `mca` (`+10 pts`)
* **English Explanation:**
  > *"This simulates I4C's August 2026 advisory where attackers distributed fake 'MCA.zip' (Ministry of Corporate Affairs) files to accounting teams. An executable is disguised as an MCA compliance portal. BossGuard flags the hidden `.exe` and the keyword, scoring 50/100 MEDIUM RISK."*
* **Hinglish Explanation:**
  > *"Ye I4C ke MCA.zip advisory ka direct simulation hai. Accounts department ko lagta hai ki Ministry of Corporate Affairs ka form hai, par andar `.exe` hota hai. BossGuard ne ise 50/100 score dekar flag kiya."*

---

### 🔴 Scenario 6: The Full I4C Boss Scam Campaign Attack Simulation
* **File to Upload:** `Demo_6_Statement_of_Account.zip`
* **Score:** **80 / 100 (HIGH RISK - Crimson)**
* **Indicators Flagged:**
  * Compressed Archive Container (`+10 pts`)
  * Executable inside ZIP: `Statement_of_Account.exe` (`+30 pts`)
  * Dynamic Link Library inside ZIP: `helper.dll` (`+30 pts`)
  * Campaign Keywords: `statement`, `account` (`+10 pts`)
  * **Total:** **80 / 100 (CRITICAL ALERT)**
* **Practical Actions to Demo:**
  1. Show the crimson **HIGH RISK** alert.
  2. Point out the internal archive tree with 🔴 `EXECUTABLE` and 🟠 `LIBRARY (DLL)` badges.
  3. Click **`🔒 Quarantine File`**: Show that the file is safely copied to `quarantine/` with the `.isolated` extension.
  4. Click **`📥 Export Report`**: Download and open the incident audit report.
* **English Explanation:**
  > *"Ma'am/Sir, this is our primary case study demonstration based on the June & August 2026 I4C advisories. The attacker sends a fake bank statement archive containing an EXE and companion DLL to trigger DLL Sideloading. BossGuard safely decomposes the archive in memory, identifies all components, calculates an 80/100 HIGH RISK score, isolates the payload in quarantine, and generates a forensic report—completely without executing the file."*
* **Hinglish Explanation:**
  > *"Ma'am, ye hamara main Boss Scam test hai. Real attack me victim ko fake 'Statement of Account.zip' bheja gaya tha jisme `.exe` aur companion `.dll` tha DLL Sideloading ke liye. BossGuard ne ise bina execute kiye scan kiya, 80/100 HIGH RISK flag kiya, quarantine me isolate kiya, aur complete incident audit report generate kar di."*
