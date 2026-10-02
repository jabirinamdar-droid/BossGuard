"""
Automated validation script to verify BossGuard analysis engine
against the 4 test cases without needing the web UI.
"""

import os
import sys

# Test logic verification
from app import (
    calculate_sha256,
    inspect_zip_safe,
    compute_risk_score,
    generate_security_report,
    quarantine_file,
    format_file_size,
    QUARANTINE_DIR,
)

samples_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_samples")

test_cases = [
    {
        "name": "test.txt",
        "expected_score": 0,
        "expected_level": "LOW",
        "is_zip": False
    },
    {
        "name": "helper.dll",
        "expected_score": 20,
        "expected_level": "LOW",
        "is_zip": False
    },
    {
        "name": "Account_Audit.zip",
        "expected_score": 50,
        "expected_level": "MEDIUM",
        "is_zip": True
    },
    {
        "name": "Statement_of_Account.zip",
        "expected_score": 80,
        "expected_level": "HIGH",
        "is_zip": True
    }
]

print("=" * 60)
print("RUNNING BOSSGUARD ENGINE VERIFICATION SUITE")
print("=" * 60)

passed = 0
for tc in test_cases:
    file_path = os.path.join(samples_dir, tc["name"])
    with open(file_path, "rb") as f:
        data = f.read()
    
    file_ext = os.path.splitext(tc["name"])[1].lower()
    zip_data = inspect_zip_safe(data) if tc["is_zip"] else {}
    risk = compute_risk_score(tc["name"], file_ext, tc["is_zip"], zip_data)
    digest = calculate_sha256(data)
    
    score_ok = (risk["score"] == tc["expected_score"])
    level_ok = (risk["level"] == tc["expected_level"])
    
    status = "PASS" if (score_ok and level_ok) else "FAIL"
    if status == "PASS":
        passed += 1
        
    print(f"[{status}] File: {tc['name']:<25} | Score: {risk['score']}/100 (Exp: {tc['expected_score']}) | Level: {risk['level']} (Exp: {tc['expected_level']}) | Hash: {digest[:12]}...")

print("-" * 60)
print(f"Verification Summary: {passed}/{len(test_cases)} tests passed.")

if passed == len(test_cases):
    print(">>> ALL MATHEMATICAL & HEURISTIC ENGINE TESTS PASSED PERFECTLY! <<<")
else:
    print(">>> SOME TESTS FAILED! CHECK SCORING MATRIX! <<<")
    sys.exit(1)
