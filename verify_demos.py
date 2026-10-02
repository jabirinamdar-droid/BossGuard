import os
from app import inspect_zip_safe, compute_risk_score

demo_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "practical_demo_files")
files = sorted([f for f in os.listdir(demo_dir) if f.startswith("Demo_")])

print("=" * 75)
print("VERIFYING 6 PRACTICAL DEMO FILES FOR PRESENTATION")
print("=" * 75)
for f in files:
    path = os.path.join(demo_dir, f)
    ext = os.path.splitext(f)[1].lower()
    is_zip = (ext == ".zip")
    with open(path, "rb") as fp:
        data = fp.read()
    zip_data = inspect_zip_safe(data) if is_zip else {}
    res = compute_risk_score(f, ext, is_zip, zip_data)
    print(f"{f:<42} | Score: {res['score']:>2}/100 | Tier: {res['level']:<6} | Indicators: {len(res['indicators'])}")
print("=" * 75)
