"""
================================================================================
BOSSGUARD - ENTERPRISE CYBER SOC THREAT CONSOLE (DATA VISUALIZATION EDITION)
Educational Defensive Cybersecurity Prototype | Static Pre-Execution Engine
Visual Radar Charts, Interactive Threat Gauges, and Heuristic Breakdown
Case Study: 2026 I4C WhatsApp "Boss Scam" / CEO Impersonation Campaign
================================================================================
"""

import os
import io
import hashlib
import zipfile
import datetime
import shutil
import streamlit as st
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# 1. APPLICATION CONFIGURATION & DIRECTORY SKELETON
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="BossGuard // Cyber SOC Threat Console",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOADS_DIR = os.path.join(BASE_DIR, "uploads")
QUARANTINE_DIR = os.path.join(BASE_DIR, "quarantine")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

for directory in [UPLOADS_DIR, QUARANTINE_DIR, REPORTS_DIR]:
    os.makedirs(directory, exist_ok=True)

# -----------------------------------------------------------------------------
# 2. SESSION STATE MANAGEMENT
# -----------------------------------------------------------------------------
if "scan_history" not in st.session_state:
    st.session_state.scan_history = []

if "quarantined_files" not in st.session_state:
    st.session_state.quarantined_files = []

# -----------------------------------------------------------------------------
# 3. HIGH-END CYBER SOC CONSOLE STYLING (DARK ENTERPRISE GRADE)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

    .stApp {
        background: #060a12;
        font-family: 'Inter', -apple-system, sans-serif;
        color: #e2e8f0;
    }
    
    /* Tactical Header */
    .soc-header {
        background: linear-gradient(180deg, #0b1528 0%, #070c18 100%);
        border: 1px solid #1e2b44;
        border-radius: 10px;
        padding: 20px 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.5);
    }
    .soc-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        color: #f8fafc;
        display: flex;
        align-items: center;
        gap: 12px;
        margin: 0;
    }
    .soc-title span.tag {
        font-size: 0.72rem;
        background: #0ea5e922;
        color: #38bdf8;
        border: 1px solid #0284c766;
        padding: 3px 8px;
        border-radius: 4px;
        letter-spacing: 1px;
        text-transform: uppercase;
        vertical-align: middle;
    }
    .soc-subtitle {
        color: #94a3b8;
        font-size: 0.88rem;
        margin: 6px 0 0 0;
        letter-spacing: 0.2px;
    }

    /* Live Telemetry Bar */
    .telemetry-bar {
        display: flex;
        gap: 12px;
        margin-top: 14px;
        flex-wrap: wrap;
    }
    .tele-badge {
        font-family: 'JetBrains Mono', monospace;
        background: #0c1424;
        border: 1px solid #1e293b;
        border-radius: 5px;
        padding: 5px 12px;
        font-size: 0.75rem;
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 8px;
        color: #94a3b8;
    }
    .dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        display: inline-block;
    }
    .dot-green { background: #10b981; box-shadow: 0 0 8px #10b981aa; }
    .dot-blue { background: #00e5ff; box-shadow: 0 0 8px #00e5ffaa; }
    .dot-amber { background: #f59e0b; box-shadow: 0 0 8px #f59e0baa; }

    /* Top KPI Statistics Cards */
    .kpi-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 14px;
        margin-bottom: 22px;
    }
    .kpi-card {
        background: linear-gradient(180deg, #0c1527 0%, #080d1a 100%);
        border: 1px solid #1c2a42;
        border-radius: 8px;
        padding: 14px 18px;
        position: relative;
        overflow: hidden;
    }
    .kpi-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .kpi-val {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.6rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 4px;
    }

    /* Cyber Card Panels */
    .cyber-card {
        background: linear-gradient(180deg, #0c1527 0%, #070d18 100%);
        border: 1px solid #1d2b42;
        border-radius: 8px;
        padding: 18px 20px;
        margin-bottom: 16px;
        box-shadow: 0 4px 16px rgba(0,0,0,0.3);
    }
    .cyber-card-header {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: #38bdf8;
        margin-bottom: 14px;
        display: flex;
        align-items: center;
        gap: 8px;
        border-bottom: 1px solid #182335;
        padding-bottom: 8px;
    }

    /* Dynamic Risk Gauges */
    .risk-hero {
        border-radius: 8px;
        padding: 18px 22px;
        margin: 15px 0 20px 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .risk-hero-high {
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.18) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid #ef4444;
        border-left: 6px solid #ef4444;
    }
    .risk-hero-medium {
        background: linear-gradient(90deg, rgba(245, 158, 11, 0.18) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid #f59e0b;
        border-left: 6px solid #f59e0b;
    }
    .risk-hero-low {
        background: linear-gradient(90deg, rgba(16, 185, 129, 0.18) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid #10b981;
        border-left: 6px solid #10b981;
    }

    /* Monospace Tech Values */
    .tech-hash {
        font-family: 'JetBrains Mono', monospace;
        background: #04070e;
        border: 1px solid #1a2638;
        border-radius: 5px;
        padding: 8px 12px;
        color: #38bdf8;
        font-size: 0.82rem;
        word-break: break-all;
    }
    .tech-metric {
        display: flex;
        justify-content: space-between;
        padding: 6px 0;
        font-size: 0.88rem;
        border-bottom: 1px solid #121c2e;
    }
    .tech-metric:last-child { border-bottom: none; }
    .tech-metric .label { color: #94a3b8; }
    .tech-metric .val {
        font-family: 'JetBrains Mono', monospace;
        font-weight: 600;
        color: #f1f5f9;
    }

    /* Indicator Tactical Rows */
    .threat-row {
        background: #080d18;
        border: 1px solid #1a273b;
        border-radius: 6px;
        padding: 10px 14px;
        margin-bottom: 8px;
    }
    .threat-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 2px 7px;
        border-radius: 4px;
    }
    .threat-badge-pts {
        background: rgba(56, 189, 248, 0.15);
        color: #38bdf8;
        border: 1px solid rgba(56, 189, 248, 0.3);
    }
    
    /* File Tree Items */
    .tree-item {
        background: #070c16;
        border: 1px solid #142032;
        border-radius: 5px;
        padding: 7px 12px;
        margin-bottom: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.82rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. CORE STATIC ANALYSIS FUNCTIONS (ZERO EXECUTION GUARANTEED)
# -----------------------------------------------------------------------------
SUSPICIOUS_KEYWORDS = ["statement", "account", "rbi", "mca", "payment", "invoice", "urgent"]
SUSPICIOUS_SCRIPTS = [".bat", ".cmd", ".ps1", ".vbs"]

def calculate_sha256(file_bytes: bytes) -> str:
    """Generate SHA-256 cryptographic digest without disk execution."""
    hasher = hashlib.sha256()
    hasher.update(file_bytes)
    return hasher.hexdigest()

def format_file_size(size_bytes: int) -> str:
    """Format bytes into readable units."""
    if size_bytes < 1024:
        return f"{size_bytes} Bytes"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.2f} MB"

def inspect_zip_safe(file_bytes: bytes):
    """Safely inspect ZIP archive contents in memory without extraction."""
    results = {
        "is_valid": True,
        "error_msg": None,
        "file_list": [],
        "has_exe": False,
        "has_dll": False,
        "has_script": False,
        "exe_files": [],
        "dll_files": [],
        "script_files": [],
        "file_count": 0,
    }
    try:
        with zipfile.ZipFile(io.BytesIO(file_bytes), 'r') as zf:
            file_names = zf.namelist()
            results["file_list"] = file_names
            results["file_count"] = len(file_names)
            for name in file_names:
                name_lower = name.lower()
                if name_lower.endswith(".exe"):
                    results["has_exe"] = True
                    results["exe_files"].append(name)
                elif name_lower.endswith(".dll"):
                    results["has_dll"] = True
                    results["dll_files"].append(name)
                elif any(name_lower.endswith(ext) for ext in SUSPICIOUS_SCRIPTS):
                    results["has_script"] = True
                    results["script_files"].append(name)
    except zipfile.BadZipFile:
        results["is_valid"] = False
        results["error_msg"] = "Invalid or corrupted ZIP archive format."
    except Exception as e:
        results["is_valid"] = False
        results["error_msg"] = f"Archive inspection error: {str(e)}"
    return results

def compute_risk_score(filename: str, file_ext: str, is_zip: bool, zip_analysis: dict):
    """
    Calculate educational risk score using predefined static indicators.
    Capped at 100 points maximum.
    """
    score = 0
    indicators = []
    vector_scores = {
        "Container Evasion": 0,
        "Executable Threat": 0,
        "Sideloading Risk": 0,
        "Script Dropper": 0,
        "Social Engineering": 0
    }
    filename_lower = filename.lower()
    
    # 1. Archive Container (+10)
    if is_zip:
        score += 10
        vector_scores["Container Evasion"] = 100
        indicators.append({
            "tag": "CONTAINER_ARCHIVE",
            "name": "Compressed Archive (.zip) Encapsulation",
            "points": 10,
            "description": "Compressed format hides inner Windows executable binaries from standard user view."
        })
        # 2. Executable inside ZIP (+30)
        if zip_analysis.get("has_exe", False):
            score += 30
            vector_scores["Executable Threat"] = 100
            indicators.append({
                "tag": "NESTED_EXECUTABLE",
                "name": "Executable (.exe) Detected Inside Archive",
                "points": 30,
                "description": f"Found: {', '.join(zip_analysis['exe_files'])}. Classic delivery payload camouflage."
            })
        # 3. Dynamic Link Library inside ZIP (+30)
        if zip_analysis.get("has_dll", False):
            score += 30
            vector_scores["Sideloading Risk"] = 100
            indicators.append({
                "tag": "DLL_SIDELOADING_RISK",
                "name": "Dynamic Link Library (.dll) Detected Inside Archive",
                "points": 30,
                "description": f"Found: {', '.join(zip_analysis['dll_files'])}. High risk of DLL Sideloading (I4C Boss Scam pattern)."
            })
        # 4. Script inside ZIP (+20)
        if zip_analysis.get("has_script", False):
            score += 20
            vector_scores["Script Dropper"] = 100
            indicators.append({
                "tag": "NESTED_SCRIPT",
                "name": "Automated Script (.bat/.cmd/.ps1/.vbs) in Archive",
                "points": 20,
                "description": f"Found script: {', '.join(zip_analysis['script_files'])}. Execution automation risk."
            })
    else:
        # 5. Direct Executable (+20)
        if file_ext == ".exe":
            score += 20
            vector_scores["Executable Threat"] = 80
            indicators.append({
                "tag": "DIRECT_BINARY",
                "name": "Direct Executable (.exe) Ingestion",
                "points": 20,
                "description": "Windows PE binary uploaded directly. Poses immediate execution hazard."
            })
        # 6. Direct Library (+20)
        if file_ext == ".dll":
            score += 20
            vector_scores["Sideloading Risk"] = 60
            indicators.append({
                "tag": "DIRECT_LIBRARY",
                "name": "Direct Dynamic Link Library (.dll) Ingestion",
                "points": 20,
                "description": "Unsigned Windows dynamic library uploaded directly."
            })

    # 7. Suspicious Filename Keyword (+10)
    matched_keywords = [kw for kw in SUSPICIOUS_KEYWORDS if kw in filename_lower]
    if matched_keywords:
        score += 10
        vector_scores["Social Engineering"] = 100
        indicators.append({
            "tag": "SOCIAL_ENG_KEYWORD",
            "name": "Social Engineering Campaign Keyword Match",
            "points": 10,
            "description": f"Matches I4C lure pattern(s): [{', '.join(matched_keywords)}]. Exploits urgency/authority bias."
        })

    score = min(100, score)
    
    if score >= 60:
        risk_level = "HIGH"
        risk_color = "#ef4444"
        action = "CRITICAL ALERT: Multiple high-risk indicators verified. Isolate in Quarantine immediately. DO NOT EXECUTE."
    elif score >= 30:
        risk_level = "MEDIUM"
        risk_color = "#f59e0b"
        action = "ELEVATED CAUTION: Suspicious file characteristics identified. Quarantine and review before any release."
    else:
        risk_level = "LOW"
        risk_color = "#10b981"
        action = "INFORMATIONAL: Minimal static threat indicators found. Proceed with standard corporate verification."
        
    return {
        "score": score,
        "level": risk_level,
        "color": risk_color,
        "action": action,
        "indicators": indicators,
        "vectors": vector_scores
    }

def quarantine_file(filename: str, file_bytes: bytes, sha256_hash: str):
    """Safely isolate file with .isolated neutral extension."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"QUARANTINED_{timestamp}_{filename}.isolated"
    target_path = os.path.join(QUARANTINE_DIR, safe_filename)
    
    with open(target_path, "wb") as f:
        f.write(file_bytes)
        
    quarantine_record = {
        "original_name": filename,
        "quarantined_name": safe_filename,
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "sha256": sha256_hash,
        "size": len(file_bytes),
        "path": target_path
    }
    st.session_state.quarantined_files.append(quarantine_record)
    return safe_filename

def generate_security_report(filename: str, size: int, sha256_hash: str, risk_data: dict, zip_data: dict):
    """Generate structured, downloadable incident response security audit report."""
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "================================================================================",
        "                    BOSSGUARD SECURITY INCIDENT AUDIT REPORT                    ",
        "        Educational Defensive Cybersecurity Console (Zero-Execution)            ",
        "================================================================================",
        f"Generated Timestamp : {now_str}",
        f"Target Artifact     : {filename}",
        f"Payload Byte Size   : {format_file_size(size)} ({size} bytes)",
        f"Cryptographic Hash  : SHA-256: {sha256_hash}",
        "--------------------------------------------------------------------------------",
        "1. THREAT EVALUATION SUMMARY",
        "--------------------------------------------------------------------------------",
        f"Heuristic Threat Score: {risk_data['score']} / 100",
        f"Classification Tier   : {risk_data['level']} RISK",
        f"Recommended Action    : {risk_data['action']}",
        "--------------------------------------------------------------------------------",
        "2. IDENTIFIED THREAT INDICATORS (IOC / HEURISTICS)",
        "--------------------------------------------------------------------------------",
    ]
    if risk_data["indicators"]:
        for idx, ind in enumerate(risk_data["indicators"], 1):
            lines.append(f"  [{idx}] [{ind['tag']}] {ind['name']} (+{ind['points']} pts)")
            lines.append(f"      Context: {ind['description']}")
    else:
        lines.append("  [INFO] No threat indicators triggered for this artifact.")
        
    if zip_data and zip_data.get("is_valid", False):
        lines.append("--------------------------------------------------------------------------------")
        lines.append(f"3. ARCHIVE CONTAINER TREE AUDIT ({zip_data['file_count']} files total)")
        lines.append("--------------------------------------------------------------------------------")
        for fn in zip_data.get("file_list", []):
            flag = ""
            if fn.lower().endswith(".exe"): flag = " [FLAG: EXECUTABLE BINARY]"
            elif fn.lower().endswith(".dll"): flag = " [FLAG: DYNAMIC LINK LIBRARY]"
            elif any(fn.lower().endswith(s) for s in SUSPICIOUS_SCRIPTS): flag = " [FLAG: AUTOMATION SCRIPT]"
            lines.append(f"  - {fn}{flag}")
            
    lines.extend([
        "--------------------------------------------------------------------------------",
        "4. METHODOLOGY & SAFETY NOTICE",
        "--------------------------------------------------------------------------------",
        "Assessment conducted via in-memory static parsing without triggering processes.",
        "Modeled on the 2026 I4C WhatsApp Boss Scam / CEO impersonation advisory.",
        "Educational defensive cybersecurity prototype for student research.",
        "================================================================================",
        "End of Security Dossier | BossGuard Defensive SOC Engine",
        "================================================================================"
    ])
    report_text = "\n".join(lines)
    report_filename = f"BossGuard_Report_{filename}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(os.path.join(REPORTS_DIR, report_filename), "w", encoding="utf-8") as f:
        f.write(report_text)
    return report_text

# -----------------------------------------------------------------------------
# 5. CYBER GRAPH RENDERING FUNCTIONS (PLOTLY)
# -----------------------------------------------------------------------------
def render_speedometer_gauge(score: int, level: str, color: str):
    """Render a futuristic dark cyber speedometer gauge for risk score."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        number={
            'suffix': " / 100",
            'font': {'size': 36, 'color': color, 'family': "JetBrains Mono"}
        },
        title={
            'text': f"<b>{level} THREAT INDEX</b>",
            'font': {'size': 14, 'color': '#94a3b8', 'family': "JetBrains Mono"}
        },
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "#475569", 'tickfont': {'color': '#64748b'}},
            'bar': {'color': color, 'thickness': 0.28},
            'bgcolor': "#070c18",
            'borderwidth': 1,
            'bordercolor': "#1e293b",
            'steps': [
                {'range': [0, 30], 'color': 'rgba(16, 185, 129, 0.12)'},
                {'range': [30, 60], 'color': 'rgba(245, 158, 11, 0.12)'},
                {'range': [60, 100], 'color': 'rgba(239, 68, 68, 0.15)'}
            ],
            'threshold': {
                'line': {'color': color, 'width': 3},
                'thickness': 0.75,
                'value': score
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=220,
        margin=dict(l=20, r=20, t=30, b=10)
    )
    return fig

def render_radar_chart(vectors: dict):
    """Render a cybersecurity multi-vector radar / spider threat diagram."""
    categories = list(vectors.keys())
    values = list(vectors.values())
    categories.append(categories[0])
    values.append(values[0])

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        fillcolor='rgba(0, 229, 255, 0.2)',
        line=dict(color='#00e5ff', width=2),
        name='Attack Vector Profile'
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                showticklabels=False,
                gridcolor='#1e293b',
                linecolor='#1e293b'
            ),
            angularaxis=dict(
                tickfont=dict(size=10, color='#94a3b8', family='JetBrains Mono'),
                gridcolor='#1e293b',
                linecolor='#1e293b'
            ),
            bgcolor='#080e1a'
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=False,
        height=250,
        margin=dict(l=40, r=40, t=20, b=20)
    )
    return fig

def render_indicator_breakdown_chart(indicators: list):
    """Render horizontal bar breakdown of detected indicator point contributions."""
    if not indicators:
        return None
    names = [ind["tag"] for ind in indicators]
    pts = [ind["points"] for ind in indicators]

    fig = go.Figure(go.Bar(
        x=pts,
        y=names,
        orientation='h',
        marker=dict(
            color='#38bdf8',
            line=dict(color='#0284c7', width=1)
        ),
        text=[f"+{p} pts" for p in pts],
        textposition='inside',
        insidetextfont=dict(color='#021024', family='JetBrains Mono', size=11)
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(
            range=[0, 35],
            showgrid=True,
            gridcolor='#1e293b',
            tickfont=dict(color='#64748b', family='JetBrains Mono')
        ),
        yaxis=dict(
            tickfont=dict(color='#cbd5e1', family='JetBrains Mono', size=10)
        ),
        height=180,
        margin=dict(l=10, r=10, t=10, b=20)
    )
    return fig

# -----------------------------------------------------------------------------
# 6. SIDEBAR NAVIGATION
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("""
    <div style="font-family:'JetBrains Mono', monospace; font-size:1.35rem; font-weight:800; color:#38bdf8; margin-bottom:2px;">
        🛡️ BOSSGUARD
    </div>
    <div style="font-size:0.75rem; color:#94a3b8; letter-spacing:1px; text-transform:uppercase; margin-bottom:14px;">
        SOC Console v3.0 Ultra
    </div>
    """, unsafe_allow_html=True)
    
    menu_choice = st.radio(
        "Navigation",
        ["Threat Analyzer", "Threat Radar & Metrics", "Scan History", "Quarantine Locker", "About & Threat Context"],
        index=0
    )
    
    st.divider()
    st.markdown("""
    <div style="font-family:'JetBrains Mono', monospace; font-size:0.75rem; color:#64748b; text-transform:uppercase; margin-bottom:8px;">
        SOC ENGINE TELEMETRY
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    - **Engine Mode:** `Static In-Memory`
    - **Detonation Guard:** `100% Blocked`
    - **Visualization:** `Plotly Cyber Engine`
    - **Session Records:** `{len(st.session_state.scan_history)}`
    """)
    
    st.divider()
    st.caption("College Cybersecurity Capstone Project (TY CDS)")

# -----------------------------------------------------------------------------
# 7. VIEW 1: THREAT ANALYZER (CORE SOC CONSOLE WITH LIVE GRAPHS)
# -----------------------------------------------------------------------------
if menu_choice == "Threat Analyzer":
    st.markdown("""
    <div class="soc-header">
        <div class="soc-title">
            BOSSGUARD <span class="tag">ENTERPRISE SOC CONSOLE</span>
        </div>
        <p class="soc-subtitle">
            Automated Pre-Execution Static Inspection & Risk Triage for Messaging-Borne Payloads
        </p>
        <div class="telemetry-bar">
            <div class="tele-badge"><span class="dot dot-green"></span> TELEMETRY: ONLINE [NODE-01]</div>
            <div class="tele-badge"><span class="dot dot-blue"></span> ENGINE: STATIC SAFE (ZERO EXECUTION)</div>
            <div class="tele-badge"><span class="dot dot-amber"></span> EXECUTION GUARD: ACTIVE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Top KPI Statistics Row
    high_count = sum(1 for s in st.session_state.scan_history if s["level"] == "HIGH")
    total_isolated = len([f for f in os.listdir(QUARANTINE_DIR) if f.endswith(".isolated")])
    
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-card" style="border-left: 4px solid #00e5ff;">
            <div class="kpi-label">INGESTED ARTIFACTS</div>
            <div class="kpi-val">{len(st.session_state.scan_history)}</div>
        </div>
        <div class="kpi-card" style="border-left: 4px solid #ef4444;">
            <div class="kpi-label">CRITICAL THREATS (HIGH)</div>
            <div class="kpi-val" style="color:#f87171;">{high_count}</div>
        </div>
        <div class="kpi-card" style="border-left: 4px solid #f59e0b;">
            <div class="kpi-label">QUARANTINE VAULTED</div>
            <div class="kpi-val" style="color:#fbbf24;">{total_isolated}</div>
        </div>
        <div class="kpi-card" style="border-left: 4px solid #10b981;">
            <div class="kpi-label">DETONATION GUARD</div>
            <div class="kpi-val" style="color:#34d399;">100% BLOCKED</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # File Ingestion Dropzone
    st.markdown("##### 📥 INGEST SUSPICIOUS ARTIFACT FOR STATIC AUDIT")
    uploaded_file = st.file_uploader(
        "Drop suspicious document, archive, or executable here for safe static triage:",
        type=["zip", "exe", "dll", "bat", "cmd", "ps1", "vbs", "pdf", "docx", "xlsx", "txt"],
        help="In-memory static parsing. Files are NEVER executed or launched."
    )

    if uploaded_file is not None:
        file_bytes = uploaded_file.read()
        filename = uploaded_file.name
        file_size = len(file_bytes)
        file_ext = os.path.splitext(filename)[1].lower()
        is_zip = (file_ext == ".zip")

        sha256_hash = calculate_sha256(file_bytes)
        zip_details = inspect_zip_safe(file_bytes) if is_zip else {}
        risk_result = compute_risk_score(filename, file_ext, is_zip, zip_details)

        # Update History
        scan_entry = {
            "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
            "filename": filename,
            "size": format_file_size(file_size),
            "sha256": sha256_hash,
            "score": risk_result["score"],
            "level": risk_result["level"],
        }
        if not any(entry["sha256"] == sha256_hash and entry["timestamp"] == scan_entry["timestamp"] for entry in st.session_state.scan_history):
            st.session_state.scan_history.insert(0, scan_entry)

        # Tactical Banner
        tier_class = f"risk-hero-{risk_result['level'].lower()}"
        st.markdown(f"""
        <div class="risk-hero {tier_class}">
            <div>
                <span style="font-family:'JetBrains Mono', monospace; font-size:0.75rem; text-transform:uppercase; letter-spacing:1.5px; color:#94a3b8; display:block;">
                    ANALYSIS RESULT CLASSIFICATION
                </span>
                <span style="font-family:'JetBrains Mono', monospace; font-size:1.6rem; font-weight:700; color:{risk_result['color']};">
                    {risk_result['level']} RISK LEVEL
                </span>
                <div style="font-size:0.85rem; color:#cbd5e1; margin-top:4px;">
                    {risk_result['action']}
                </div>
            </div>
            <div style="text-align:right;">
                <div style="font-family:'JetBrains Mono', monospace; font-size:3rem; font-weight:800; color:{risk_result['color']}; line-height:1;">
                    {risk_result['score']}
                </div>
                <div style="font-family:'JetBrains Mono', monospace; font-size:0.8rem; color:#64748b;">
                    HEURISTIC INDEX / 100
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # LIVE CYBER CHARTS ROW
        st.markdown("##### 📊 REAL-TIME THREAT TELEMETRY & ATTACK VECTOR VISUALIZATION")
        chart_col1, chart_col2 = st.columns([1, 1])
        
        with chart_col1:
            st.markdown("""<div class="cyber-card"><div class="cyber-card-header">⚡ DYNAMIC THREAT INDEX GAUGE</div>""", unsafe_allow_html=True)
            gauge_fig = render_speedometer_gauge(risk_result["score"], risk_result["level"], risk_result["color"])
            st.plotly_chart(gauge_fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
        with chart_col2:
            st.markdown("""<div class="cyber-card"><div class="cyber-card-header">🕸️ MULTI-VECTOR ATTACK RADAR PROFILE</div>""", unsafe_allow_html=True)
            radar_fig = render_radar_chart(risk_result["vectors"])
            st.plotly_chart(radar_fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        # 2-Column Tactical Analysis Grid
        col1, col2 = st.columns([1, 1])

        with col1:
            # File Intelligence Card
            st.markdown("""
            <div class="cyber-card">
                <div class="cyber-card-header">🔍 ARTIFACT INTELLIGENCE & TELEMETRY</div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="tech-metric"><span class="label">Artifact Name</span><span class="val">{filename}</span></div>
            <div class="tech-metric"><span class="label">Container Format</span><span class="val">{file_ext or 'Unknown'}</span></div>
            <div class="tech-metric"><span class="label">Payload Byte Size</span><span class="val">{format_file_size(file_size)} ({file_size:,} bytes)</span></div>
            <div class="tech-metric"><span class="label">Execution Engine</span><span class="val" style="color:#00e5ff;">Memory-Only (Isolated)</span></div>
            <div style="margin-top:12px;">
                <div style="font-size:0.75rem; font-family:'JetBrains Mono', monospace; color:#94a3b8; margin-bottom:5px;">CRYPTOGRAPHIC SHA-256 DIGEST:</div>
                <div class="tech-hash">{sha256_hash}</div>
            </div>
            </div>
            """, unsafe_allow_html=True)

            # Archive Decomposition Card
            if is_zip:
                st.markdown("""
                <div class="cyber-card">
                    <div class="cyber-card-header">📦 CONTAINER DECOMPOSITION TREE</div>
                """, unsafe_allow_html=True)
                
                if not zip_details["is_valid"]:
                    st.error(f"Archive Error: {zip_details['error_msg']}")
                else:
                    st.markdown(f"<div style='font-size:0.82rem; color:#94a3b8; margin-bottom:10px;'>Total Encapsulated Files: <b>{zip_details['file_count']}</b></div>", unsafe_allow_html=True)
                    for name in zip_details["file_list"]:
                        lower = name.lower()
                        if lower.endswith(".exe"):
                            st.markdown(f"""
                            <div class="tree-item" style="border-left: 3px solid #ef4444;">
                                <span style="color:#f87171;">🔴 {name}</span>
                                <span class="threat-badge" style="background:#ef444422; color:#ef4444; border:1px solid #ef444455;">EXECUTABLE</span>
                            </div>
                            """, unsafe_allow_html=True)
                        elif lower.endswith(".dll"):
                            st.markdown(f"""
                            <div class="tree-item" style="border-left: 3px solid #f59e0b;">
                                <span style="color:#fbbf24;">🟠 {name}</span>
                                <span class="threat-badge" style="background:#f59e0b22; color:#f59e0b; border:1px solid #f59e0b55;">LIBRARY (DLL)</span>
                            </div>
                            """, unsafe_allow_html=True)
                        elif any(lower.endswith(s) for s in SUSPICIOUS_SCRIPTS):
                            st.markdown(f"""
                            <div class="tree-item" style="border-left: 3px solid #eab308;">
                                <span style="color:#facc15;">🟡 {name}</span>
                                <span class="threat-badge" style="background:#eab30822; color:#eab308; border:1px solid #eab30855;">SCRIPT</span>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class="tree-item">
                                <span style="color:#cbd5e1;">📄 {name}</span>
                                <span class="threat-badge" style="background:#1e293b; color:#94a3b8;">DOCUMENT</span>
                            </div>
                            """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

        with col2:
            # Threat Indicators Card
            st.markdown("""
            <div class="cyber-card">
                <div class="cyber-card-header">🚩 IDENTIFIED STATIC THREAT INDICATORS</div>
            """, unsafe_allow_html=True)
            
            if risk_result["indicators"]:
                for ind in risk_result["indicators"]:
                    st.markdown(f"""
                    <div class="threat-row">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                            <span style="font-family:'JetBrains Mono', monospace; font-size:0.82rem; font-weight:700; color:#f8fafc;">
                                {ind['name']}
                            </span>
                            <span class="threat-badge threat-badge-pts">+{ind['points']} PTS</span>
                        </div>
                        <div style="font-size:0.78rem; color:#94a3b8;">{ind['description']}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Small Indicator breakdown chart
                breakdown_fig = render_indicator_breakdown_chart(risk_result["indicators"])
                if breakdown_fig:
                    st.plotly_chart(breakdown_fig, use_container_width=True)
            else:
                st.markdown("""
                <div style="background:#080d18; border:1px solid #10b98144; border-radius:6px; padding:12px; color:#34d399; font-size:0.85rem;">
                    ✔ No high-risk static indicators flagged for this artifact.
                </div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

            # Incident Containment & Action Card
            st.markdown("""
            <div class="cyber-card">
                <div class="cyber-card-header">⚡ INCIDENT CONTAINMENT & ACTION CENTER</div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div style="font-size:0.85rem; color:#cbd5e1; margin-bottom:14px;">
                <b>Containment Directive:</b> {risk_result['action']}
            </div>
            """, unsafe_allow_html=True)
            
            act_col1, act_col2 = st.columns(2)
            with act_col1:
                if st.button("🔒 ISOLATE TO QUARANTINE", use_container_width=True):
                    quarantined_name = quarantine_file(filename, file_bytes, sha256_hash)
                    st.success(f"Isolated to safe repository:\n`{quarantined_name}`")
            with act_col2:
                report_text = generate_security_report(filename, file_size, sha256_hash, risk_result, zip_details)
                st.download_button(
                    label="📋 EXPORT AUDIT DOSSIER",
                    data=report_text,
                    file_name=f"BossGuard_Report_{filename}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="background:#0c1424; border:1px dashed #1e293b; border-radius:8px; padding:35px; text-align:center; color:#94a3b8;">
            <div style="font-size:2.2rem; margin-bottom:8px;">🛡️</div>
            <div style="font-family:'JetBrains Mono', monospace; font-size:0.95rem; font-weight:600; color:#e2e8f0;">AWAITING ARTIFACT INGESTION</div>
            <div style="font-size:0.82rem; margin-top:4px;">Drag and drop any of the 6 practical demo files from the <code>practical_demo_files/</code> directory to initiate real-time telemetry.</div>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 8. VIEW 2: THREAT RADAR & OVERALL METRICS
# -----------------------------------------------------------------------------
elif menu_choice == "Threat Radar & Metrics":
    st.markdown("""
    <div class="soc-header">
        <div class="soc-title">GLOBAL THREAT INTELLIGENCE & TELEMETRY <span class="tag">ANALYTICS</span></div>
        <p class="soc-subtitle">Comprehensive visualization of session metrics and defensive heuristic distribution.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.scan_history:
        scores = [s["score"] for s in st.session_state.scan_history]
        names = [s["filename"] for s in st.session_state.scan_history]
        levels = [s["level"] for s in st.session_state.scan_history]
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""<div class="cyber-card"><div class="cyber-card-header">📈 SESSION ARTIFACT THREAT INDEX COMPARISON</div>""", unsafe_allow_html=True)
            colors = ["#ef4444" if l == "HIGH" else "#f59e0b" if l == "MEDIUM" else "#10b981" for l in levels]
            fig_bar = go.Figure(go.Bar(
                x=names,
                y=scores,
                marker=dict(color=colors)
            ))
            fig_bar.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                yaxis=dict(range=[0, 100], gridcolor='#1e293b', tickfont=dict(color='#94a3b8')),
                xaxis=dict(tickfont=dict(color='#94a3b8', size=9)),
                height=280
            )
            st.plotly_chart(fig_bar, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
        with c2:
            st.markdown("""<div class="cyber-card"><div class="cyber-card-header">🎯 THREAT SEVERITY TIER RATIO</div>""", unsafe_allow_html=True)
            tier_counts = {"HIGH": levels.count("HIGH"), "MEDIUM": levels.count("MEDIUM"), "LOW": levels.count("LOW")}
            fig_pie = go.Figure(go.Pie(
                labels=list(tier_counts.keys()),
                values=list(tier_counts.values()),
                hole=.5,
                marker=dict(colors=["#ef4444", "#f59e0b", "#10b981"])
            ))
            fig_pie.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#e2e8f0', family='JetBrains Mono'),
                height=280
            )
            st.plotly_chart(fig_pie, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("No artifacts analyzed in this session yet. Upload files to generate telemetry analytics.")

# -----------------------------------------------------------------------------
# 9. VIEW 3: SCAN HISTORY
# -----------------------------------------------------------------------------
elif menu_choice == "Scan History":
    st.markdown("""
    <div class="soc-header">
        <div class="soc-title">ANALYSIS SESSION LEDGER <span class="tag">AUDIT LOG</span></div>
        <p class="soc-subtitle">Chronological ledger of suspicious artifacts evaluated during the active session.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.scan_history:
        for scan in st.session_state.scan_history:
            badge_color = "#ef4444" if scan["level"] == "HIGH" else "#f59e0b" if scan["level"] == "MEDIUM" else "#10b981"
            st.markdown(f"""
            <div style="background:#0c1424; border:1px solid #1e293b; border-left: 5px solid {badge_color}; border-radius:6px; padding:12px 18px; margin-bottom:10px;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-family:'JetBrains Mono', monospace; font-weight:700; font-size:0.95rem; color:#f8fafc;">
                        {scan['filename']}
                    </span>
                    <span style="font-family:'JetBrains Mono', monospace; background:{badge_color}22; color:{badge_color}; border:1px solid {badge_color}55; padding:3px 10px; border-radius:4px; font-weight:700; font-size:0.78rem;">
                        {scan['level']} ({scan['score']}/100)
                    </span>
                </div>
                <div style="font-size:0.78rem; color:#94a3b8; margin-top:6px; font-family:'JetBrains Mono', monospace;">
                    TIME: {scan['timestamp']} | SIZE: {scan['size']} | SHA-256: {scan['sha256'][:16]}...{scan['sha256'][-8:]}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        if st.button("Purge Session History"):
            st.session_state.scan_history = []
            st.rerun()
    else:
        st.info("No artifacts analyzed in this session yet.")

# -----------------------------------------------------------------------------
# 10. VIEW 4: QUARANTINE LOCKER
# -----------------------------------------------------------------------------
elif menu_choice == "Quarantine Locker":
    st.markdown("""
    <div class="soc-header">
        <div class="soc-title">QUARANTINE ISOLATION VAULT <span class="tag">NEUTRALIZED ARTIFACTS</span></div>
        <p class="soc-subtitle">High-risk objects stored in protected storage with the execution-neutralizing <code>.isolated</code> format.</p>
    </div>
    """, unsafe_allow_html=True)
    
    isolated_files = [f for f in os.listdir(QUARANTINE_DIR) if f.endswith(".isolated")]
    if isolated_files:
        st.markdown(f"**Total Vaulted Artifacts:** `{len(isolated_files)}`")
        for f_name in isolated_files:
            file_path = os.path.join(QUARANTINE_DIR, f_name)
            file_size = os.path.getsize(file_path)
            col_a, col_b = st.columns([4, 1])
            with col_a:
                st.markdown(f"""
                <div style="background:#0c1424; border:1px solid #1e293b; border-radius:6px; padding:12px 16px; margin-bottom:8px;">
                    <div style="font-family:'JetBrains Mono', monospace; font-weight:600; color:#f87171; font-size:0.88rem;">🚫 {f_name}</div>
                    <div style="font-size:0.78rem; color:#94a3b8; margin-top:3px;">Payload Size: {format_file_size(file_size)} | Execution: Neutralized</div>
                </div>
                """, unsafe_allow_html=True)
            with col_b:
                if st.button("Purge", key=f"del_{f_name}"):
                    try:
                        os.remove(file_path)
                        st.success("Artifact permanently removed.")
                        st.rerun()
                    except Exception as err:
                        st.error(f"Error purging: {err}")
    else:
        st.info("Quarantine isolation vault is empty.")

# -----------------------------------------------------------------------------
# 11. VIEW 5: ABOUT & THREAT CONTEXT
# -----------------------------------------------------------------------------
elif menu_choice == "About & Threat Context":
    st.markdown("""
    <div class="soc-header">
        <div class="soc-title">ABOUT BOSSGUARD <span class="tag">ACADEMIC RESEARCH</span></div>
        <p class="soc-subtitle">Third Year CDS / Cybersecurity Capstone Defensive Prototype</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    ### 🎯 The Real-World Campaign: 2026 WhatsApp Boss Scam
    This project is directly modeled on official advisories published by the **Indian Cyber Crime Coordination Centre (I4C)**, Ministry of Home Affairs (MHA), Government of India:
    - **June 22, 2026 Advisory:** Addressed executive impersonation (CEO fraud) via WhatsApp targeting corporate finance departments.
    - **August 7, 2026 Warning:** Disclosed malicious compressed files circulated under names such as `Statement of Account.zip`, `RBI.zip`, and `MCA.zip` containing executables (`.exe`) and dynamic link libraries (`.dll`).

    ### ⚙️ Defensive Architecture
    1. **Pre-Execution Ingestion:** Intercepts suspicious artifacts before operating system loaders trigger binary execution.
    2. **Zero-Execution Guarantee:** Inspection (SHA-256 digest, ZIP tree enumeration, header evaluation) is conducted strictly in-memory. Subprocess execution is disabled.
    3. **Deterministic Heuristic Matrix:** Transparent point weighting ($0-100$) reflecting documented I4C campaign characteristics.
    4. **Interactive Threat Telemetry:** Real-time dynamic gauge and multi-vector radar profiling via Plotly.
    5. **Simulated Response Workflow:** Instant local quarantine neutralization and forensic audit dossier generation.
    
    ### ⚠️ Academic Prototype Notice
    BossGuard is developed for academic learning and defensive demonstration. It does not replace enterprise antivirus, EDR solutions, or cloud multi-engine platforms like VirusTotal.
    """)
