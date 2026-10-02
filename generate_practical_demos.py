"""
Generates 6 distinct practical demo files for BossGuard college presentation.
100% harmless dummy files covering the full spectrum from LOW to HIGH risk.
"""

import os
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_DIR = os.path.join(BASE_DIR, "practical_demo_files")
os.makedirs(DEMO_DIR, exist_ok=True)

# -------------------------------------------------------------------------
# Demo 1: Safe Plain Text Document (Expected: 0/100 - LOW)
# -------------------------------------------------------------------------
d1_path = os.path.join(DEMO_DIR, "Demo_1_Annual_Meeting_Minutes.txt")
with open(d1_path, "w", encoding="utf-8") as f:
    f.write("Annual Board Meeting Minutes - March 2026.\nAttendees: Executive Committee.\nStatus: Approved.\n")

# -------------------------------------------------------------------------
# Demo 2: Standalone Dummy DLL (Expected: 20/100 - LOW)
# -------------------------------------------------------------------------
d2_path = os.path.join(DEMO_DIR, "Demo_2_Standalone_Library.dll")
with open(d2_path, "wb") as f:
    f.write(b"MZ\x90\x00DUMMY_BENIGN_DLL_FOR_DEMONSTRATION_ONLY\x00")

# -------------------------------------------------------------------------
# Demo 3: Legitimate Office ZIP with No Binaries (Expected: 10/100 - LOW)
# -------------------------------------------------------------------------
d3_path = os.path.join(DEMO_DIR, "Demo_3_Project_Documentation.zip")
with zipfile.ZipFile(d3_path, "w") as zf:
    zf.writestr("overview.txt", "Project documentation notes and specifications.")
    zf.writestr("architecture_diagram.txt", "Text-based diagram description.")
    zf.writestr("license.txt", "MIT License - Academic Use.")

# -------------------------------------------------------------------------
# Demo 4: Script Dropper Archive (Expected: 40/100 - MEDIUM)
# ZIP(+10) + Script in ZIP(+20) + Keyword 'urgent'/'payment'(+10) = 40 pts
# -------------------------------------------------------------------------
d4_path = os.path.join(DEMO_DIR, "Demo_4_Urgent_Payment_Instructions.zip")
with zipfile.ZipFile(d4_path, "w") as zf:
    zf.writestr("update_payment_registry.bat", "@echo off\r\necho Dummy benign script\r\n")
    zf.writestr("instructions.txt", "Please execute update script before RTGS cutoff.")

# -------------------------------------------------------------------------
# Demo 5: Statutory Compliance Archive (Expected: 50/100 - MEDIUM)
# Matches I4C MCA.zip advisory: ZIP(+10) + Nested EXE(+30) + Keyword 'mca'(+10) = 50 pts
# -------------------------------------------------------------------------
d5_path = os.path.join(DEMO_DIR, "Demo_5_MCA_Compliance_Audit.zip")
with zipfile.ZipFile(d5_path, "w") as zf:
    zf.writestr("MCA_Form_Portal.exe", b"MZ\x90\x00DUMMY_BENIGN_EXECUTABLE\x00")
    zf.writestr("filing_notice.txt", "Ministry of Corporate Affairs annual filing notice.")

# -------------------------------------------------------------------------
# Demo 6: Full I4C Boss Scam Simulation Archive (Expected: 80/100 - HIGH)
# Exact match: ZIP(+10) + Nested EXE(+30) + Nested DLL(+30) + Keyword 'statement'/'account'(+10) = 80 pts
# -------------------------------------------------------------------------
d6_path = os.path.join(DEMO_DIR, "Demo_6_Statement_of_Account.zip")
with zipfile.ZipFile(d6_path, "w") as zf:
    zf.writestr("Statement_of_Account.exe", b"MZ\x90\x00DUMMY_BENIGN_EXE_DATA_BOSSGUARD\x00")
    zf.writestr("helper.dll", b"MZ\x90\x00DUMMY_BENIGN_DLL_DATA_BOSSGUARD\x00")
    zf.writestr("bank_letter.txt", "Official statement of account as requested by management.")

print(f"Generated 6 practical demo files in:\n{DEMO_DIR}\n")
for idx, f in enumerate(sorted(os.listdir(DEMO_DIR)), 1):
    print(f"[{idx}] {f}")
