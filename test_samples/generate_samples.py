"""
Script to generate harmless, non-malicious dummy test files
for demonstrating BossGuard's static triage capabilities.
NO REAL MALWARE - 100% SAFE DUMMY FILES.
"""

import os
import zipfile

SAMPLES_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Test Case 1: Normal text file (Expected: LOW, 0 pts)
tc1_path = os.path.join(SAMPLES_DIR, "test.txt")
with open(tc1_path, "w", encoding="utf-8") as f:
    f.write("This is a benign corporate memorandum. No macros, no executables, no scripts.\n")

# 2. Test Case 2: Standalone dummy DLL (Expected: LOW, 20 pts)
tc2_path = os.path.join(SAMPLES_DIR, "helper.dll")
with open(tc2_path, "wb") as f:
    f.write(b"DUMMY_BENIGN_DLL_BYTES_FOR_BOSSGUARD_TESTING\x00\x01\x02\x03")

# 3. Test Case 3: ZIP with EXE only (Expected: MEDIUM, 50 pts)
# ZIP(+10) + Nested EXE(+30) + Keyword(+10) = 50 pts
tc3_path = os.path.join(SAMPLES_DIR, "Account_Audit.zip")
with zipfile.ZipFile(tc3_path, "w") as zf:
    zf.writestr("Audit_Tool.exe", b"DUMMY_BENIGN_EXE_DATA")
    zf.writestr("readme.txt", "Dummy instruction text.")

# 4. Test Case 4: Full Boss Scam Simulation ZIP (Expected: HIGH, 80 pts)
# ZIP(+10) + Nested EXE(+30) + Nested DLL(+30) + Keyword 'statement'/'account'(+10) = 80 pts
tc4_path = os.path.join(SAMPLES_DIR, "Statement_of_Account.zip")
with zipfile.ZipFile(tc4_path, "w") as zf:
    zf.writestr("Statement_of_Account.exe", b"DUMMY_BENIGN_EXE_FOR_TESTING")
    zf.writestr("helper.dll", b"DUMMY_BENIGN_DLL_FOR_TESTING")
    zf.writestr("instructions.txt", "Please review statement attached.")

print("All harmless dummy sample files generated successfully:")
print(f"1. {tc1_path} -> Expected: LOW (0/100)")
print(f"2. {tc2_path} -> Expected: LOW (20/100)")
print(f"3. {tc3_path} -> Expected: MEDIUM (50/100)")
print(f"4. {tc4_path} -> Expected: HIGH (80/100)")
