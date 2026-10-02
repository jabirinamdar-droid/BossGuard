"""
BossGuard Professional Cybersecurity PPT Generator
Creates a 16-slide dark-themed PowerPoint presentation
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ─────────────────────── BRAND PALETTE ───────────────────────
BG_DARK      = RGBColor(0x06, 0x0a, 0x12)   # #060a12 — main background
PANEL_DARK   = RGBColor(0x0c, 0x15, 0x27)   # #0c1527 — card background
CYAN         = RGBColor(0x00, 0xe5, 0xff)   # #00e5ff — accent cyan
BLUE_LITE    = RGBColor(0x38, 0xbd, 0xf8)   # #38bdf8 — light blue
WHITE        = RGBColor(0xff, 0xff, 0xff)
SLATE        = RGBColor(0x94, 0xa3, 0xb8)   # #94a3b8 — muted text
RED_HI       = RGBColor(0xef, 0x44, 0x44)   # #ef4444 — HIGH risk
AMBER        = RGBColor(0xf5, 0x9e, 0x0b)   # #f59e0b — MEDIUM risk
GREEN_OK     = RGBColor(0x10, 0xb9, 0x81)   # #10b981 — LOW risk
BORDER       = RGBColor(0x1e, 0x29, 0x3b)   # #1e293b — border

PW  = Inches(13.33)   # slide width  (widescreen 16:9)
PH  = Inches(7.5)     # slide height

# ─────────────────────── HELPERS ─────────────────────────────
def new_prs():
    prs = Presentation()
    prs.slide_width  = PW
    prs.slide_height = PH
    return prs

def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])   # fully blank

def fill_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, l, t, w, h, fill_color=None, line_color=None, line_width=Pt(0.75)):
    shp = slide.shapes.add_shape(1, l, t, w, h)   # MSO_SHAPE_TYPE.RECTANGLE
    shp.line.width = line_width
    if fill_color:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()
    if line_color:
        shp.line.color.rgb = line_color
    else:
        shp.line.fill.background()
    return shp

def add_text(slide, text, l, t, w, h,
             font_size=Pt(16), color=WHITE, bold=False, italic=False,
             align=PP_ALIGN.LEFT, wrap=True, font_name="Calibri"):
    txb = slide.shapes.add_textbox(l, t, w, h)
    txb.word_wrap = wrap
    tf = txb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = font_size
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font_name
    return txb

def add_para_box(slide, lines, l, t, w, h,
                 bg=PANEL_DARK, border=BORDER,
                 font_size=Pt(13), color=WHITE, title=None, title_color=CYAN):
    """Renders a card panel with optional bold title + bullet lines."""
    add_rect(slide, l, t, w, h, fill_color=bg, line_color=border)
    pad_l = l + Inches(0.2)
    pad_t = t + Inches(0.15)
    pad_w = w - Inches(0.4)
    pad_h = h - Inches(0.3)

    txb = slide.shapes.add_textbox(pad_l, pad_t, pad_w, pad_h)
    txb.word_wrap = True
    tf = txb.text_frame
    tf.word_wrap = True

    row_idx = 0
    if title:
        p = tf.paragraphs[row_idx]
        p.space_after = Pt(4)
        r = p.add_run()
        r.text = title
        r.font.bold = True
        r.font.size = Pt(font_size.pt + 1)
        r.font.color.rgb = title_color
        r.font.name = "Calibri"
        row_idx += 1

    for line in lines:
        if row_idx == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(2)
        r = p.add_run()
        r.text = line
        r.font.size = font_size
        r.font.color.rgb = color
        r.font.name = "Calibri"
        row_idx += 1

# ═════════════════════════════════════════════════════════════
#  SLIDE BUILDERS
# ═════════════════════════════════════════════════════════════

def slide_01_title(prs):
    """Slide 1 – Title / Cover"""
    s = blank(prs); fill_bg(s, BG_DARK)

    # Cyan accent top bar
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)

    # Shield emoji / icon panel
    add_rect(s, Inches(0.8), Inches(1.2), Inches(1.6), Inches(1.6),
             fill_color=PANEL_DARK, line_color=CYAN)
    add_text(s, "🛡️", Inches(0.85), Inches(1.25), Inches(1.5), Inches(1.5),
             font_size=Pt(56), align=PP_ALIGN.CENTER)

    # Main title
    add_text(s, "BOSSGUARD", Inches(2.7), Inches(1.2), Inches(9.5), Inches(1.4),
             font_size=Pt(60), color=WHITE, bold=True, font_name="Calibri")
    add_text(s, "Cyber Threat Analysis Console", Inches(2.7), Inches(2.5), Inches(9.5), Inches(0.7),
             font_size=Pt(26), color=CYAN, bold=False)

    # Subtitle line
    add_rect(s, Inches(2.7), Inches(3.25), Inches(9.0), Inches(0.04), fill_color=BORDER)

    add_text(s, "Pre-Execution Static Threat Inspection & Risk Triage Prototype",
             Inches(2.7), Inches(3.4), Inches(9.5), Inches(0.6),
             font_size=Pt(17), color=SLATE, italic=True)

    # Team details card
    add_rect(s, Inches(2.7), Inches(4.3), Inches(9.0), Inches(1.6),
             fill_color=PANEL_DARK, line_color=BORDER)
    add_text(s, "Jabir Inamdar  &  Prathamesh Thakur",
             Inches(2.9), Inches(4.5), Inches(8.6), Inches(0.6),
             font_size=Pt(22), color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "TY BSC CDS  |  Division H3",
             Inches(2.9), Inches(5.05), Inches(8.6), Inches(0.5),
             font_size=Pt(18), color=CYAN, align=PP_ALIGN.CENTER)

    # Case study tag
    add_text(s, "Case Study: 2026 I4C WhatsApp Boss Scam / CEO Impersonation Fraud Campaign",
             Inches(0.5), Inches(6.75), Inches(12.3), Inches(0.5),
             font_size=Pt(12), color=SLATE, align=PP_ALIGN.CENTER)

    # Bottom accent bar
    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_02_agenda(prs):
    """Slide 2 – Presentation Agenda"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "PRESENTATION AGENDA", Inches(0.5), Inches(0.2), Inches(12), Inches(0.65),
             font_size=Pt(28), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(3.5), Inches(0.04), fill_color=CYAN)

    items = [
        ("01", "Introduction & Objectives"),
        ("02", "The Real-World Boss Scam – I4C 2026 Advisories"),
        ("03", "How the Attack Worked (Technical Chain)"),
        ("04", "Security Weaknesses Identified"),
        ("05", "Why Existing Tools Failed"),
        ("06", "Proposed Solution – BossGuard"),
        ("07", "BossGuard Architecture & Workflow"),
        ("08", "Key Features & Dashboard Tour"),
        ("09", "Live Demo – 6 Practical Test Cases"),
        ("10", "Risk Scoring Formula & Results"),
        ("11", "Limitations & Future Scope"),
        ("12", "Conclusion & References"),
    ]

    cols = [items[:6], items[6:]]
    for ci, col in enumerate(cols):
        cx = Inches(0.5) + ci * Inches(6.4)
        for ri, (num, text) in enumerate(col):
            cy = Inches(1.3) + ri * Inches(0.95)
            add_rect(s, cx, cy, Inches(0.55), Inches(0.7), fill_color=CYAN)
            add_text(s, num, cx, cy, Inches(0.55), Inches(0.7),
                     font_size=Pt(16), color=BG_DARK, bold=True, align=PP_ALIGN.CENTER)
            add_para_box(s, [text], cx + Inches(0.6), cy, Inches(5.6), Inches(0.7),
                         bg=PANEL_DARK, border=BORDER, font_size=Pt(14))

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_03_intro(prs):
    """Slide 3 – Introduction & Objectives"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "INTRODUCTION & PROJECT OBJECTIVES", Inches(0.5), Inches(0.2), Inches(12), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.2), Inches(0.04), fill_color=CYAN)

    add_para_box(s, [
        "📌  Cybercriminals increasingly deliver malware through instant messaging platforms (WhatsApp, Telegram) rather than email, bypassing traditional email security gateways.",
        "",
        "📌  Corporate finance personnel are prime targets. Attackers exploit authority bias and urgency to trick users into executing malicious archives.",
        "",
        "📌  There is a critical pre-execution gap: employees often have no tool to safely inspect a suspicious file before opening it.",
    ], Inches(0.5), Inches(1.1), Inches(6.5), Inches(3.0),
    bg=PANEL_DARK, border=BORDER, font_size=Pt(13), title="The Problem We Identified")

    add_para_box(s, [
        "✅  Study the 2026 I4C WhatsApp Boss Scam campaign.",
        "✅  Identify the file-based attack vector and defensive gap.",
        "✅  Build BossGuard: a safe, pre-execution static inspection prototype.",
        "✅  Demonstrate SHA-256 hashing, ZIP decomposition, EXE/DLL detection.",
        "✅  Provide quarantine, scoring, and incident reporting.",
        "✅  Zero-Execution guarantee — the tool NEVER launches files.",
    ], Inches(7.2), Inches(1.1), Inches(5.9), Inches(3.5),
    bg=PANEL_DARK, border=BORDER, font_size=Pt(13), title="Project Objectives")

    add_para_box(s, [
        "BossGuard is NOT an antivirus. It is an educational defensive prototype that demonstrates a safe pre-execution triage workflow based on real I4C attack data."
    ], Inches(0.5), Inches(4.3), Inches(12.3), Inches(0.85),
    bg=RGBColor(0x0f, 0x17, 0x2a), border=AMBER, font_size=Pt(14))

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_04_boss_scam(prs):
    """Slide 4 – The Real-World Boss Scam"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "THE REAL-WORLD BOSS SCAM — I4C 2026 ADVISORIES", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.0), Inches(0.04), fill_color=RED_HI)

    add_para_box(s, [
        "Date:  22 June 2026",
        "Agency:  I4C / Ministry of Home Affairs, Govt. of India",
        "",
        "• Attackers scrape corporate org charts via LinkedIn & registries.",
        "• Create fake WhatsApp profiles using CEO / MD photographs.",
        "• During audit cycles, send URGENT messages to finance staff:",
        '   "Please review attached statement immediately before cutoff."',
        "",
        "Target:  Company Accountants, Finance Officers, Treasury Staff",
    ], Inches(0.5), Inches(1.1), Inches(6.2), Inches(3.6),
    bg=PANEL_DARK, border=BORDER, font_size=Pt(13), title="Advisory 1 — Executive Impersonation MO",
    title_color=CYAN)

    add_para_box(s, [
        "Date:  7 August 2026",
        "Agency:  I4C / Ministry of Home Affairs, Govt. of India",
        "",
        "Weaponized archives circulated via WhatsApp, SMS & Email:",
        "  ▸ Statement of Account.zip",
        "  ▸ RBI.zip          (Impersonating Reserve Bank of India)",
        "  ▸ MCA.zip          (Impersonating Ministry of Corporate Affairs)",
        "",
        "Archives contained:  .exe  +  .dll  (DLL Sideloading pairs)",
        "Result:  Endpoint compromise → WhatsApp Web session hijacking → Fraud",
    ], Inches(7.0), Inches(1.1), Inches(6.0), Inches(3.6),
    bg=RGBColor(0x1a, 0x07, 0x07), border=RED_HI, font_size=Pt(13), title="Advisory 2 — Weaponized Archives",
    title_color=RED_HI)

    add_para_box(s, [
        "🔴  This is NOT a WhatsApp vulnerability. It is a social-engineering + malicious-file delivery attack exploiting Windows execution and browser session persistence."
    ], Inches(0.5), Inches(4.9), Inches(12.3), Inches(0.85),
    bg=RGBColor(0x1a, 0x07, 0x07), border=RED_HI, font_size=Pt(14), title_color=RED_HI)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_05_attack_chain(prs):
    """Slide 5 – How the Attack Worked"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "HOW THE ATTACK WORKED — TECHNICAL ATTACK CHAIN", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.0), Inches(0.04), fill_color=CYAN)

    steps = [
        ("1", "OSINT & Profiling", "Attacker scrapes company hierarchy from LinkedIn / registries."),
        ("2", "Identity Spoofing", "Fake WhatsApp profile created with CEO photo + company name."),
        ("3", "Lure Delivery", "Urgent message sent: 'Review Statement of Account.zip immediately'"),
        ("4", "Victim Extraction", "Finance officer unzips archive, sees Statement_of_Account.exe"),
        ("5", "DLL Sideloading", "EXE loads companion helper.dll → MITRE T1574.002 exploit"),
        ("6", "Session Hijacking", "Malware extracts WhatsApp Web browser cookies / localStorage"),
        ("7", "Financial Fraud", "Attacker uses hijacked session to authorize wire transfers"),
    ]

    for i, (num, title, desc) in enumerate(steps):
        col = i % 2
        row = i // 2
        cx = Inches(0.5) + col * Inches(6.55)
        cy = Inches(1.25) + row * Inches(1.18)

        add_rect(s, cx, cy, Inches(0.6), Inches(0.85), fill_color=CYAN)
        add_text(s, num, cx, cy + Inches(0.08), Inches(0.6), Inches(0.7),
                 font_size=Pt(22), color=BG_DARK, bold=True, align=PP_ALIGN.CENTER)

        add_rect(s, cx + Inches(0.65), cy, Inches(5.65), Inches(0.85), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, title, cx + Inches(0.78), cy + Inches(0.04), Inches(5.4), Inches(0.35),
                 font_size=Pt(13), color=CYAN, bold=True)
        add_text(s, desc, cx + Inches(0.78), cy + Inches(0.35), Inches(5.4), Inches(0.45),
                 font_size=Pt(11.5), color=SLATE)

    # Last step spans full width
    cy = Inches(1.25) + 3 * Inches(1.18)
    add_rect(s, Inches(0.5), cy, Inches(0.6), Inches(0.85), fill_color=RED_HI)
    add_text(s, "7", Inches(0.5), cy + Inches(0.08), Inches(0.6), Inches(0.7),
             font_size=Pt(22), color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, Inches(1.2), cy, Inches(11.8), Inches(0.85), fill_color=RGBColor(0x1a, 0x07, 0x07), line_color=RED_HI)
    add_text(s, "Financial Fraud (Final Stage)", Inches(1.35), cy + Inches(0.04), Inches(11.4), Inches(0.35),
             font_size=Pt(13), color=RED_HI, bold=True)
    add_text(s, "Attacker uses hijacked WhatsApp Web session to instruct treasury to authorize NEFT/RTGS wire transfers.",
             Inches(1.35), cy + Inches(0.35), Inches(11.4), Inches(0.45),
             font_size=Pt(11.5), color=SLATE)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_06_weaknesses(prs):
    """Slide 6 – Security Weaknesses"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "SECURITY WEAKNESSES EXPLOITED", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.5), Inches(0.04), fill_color=AMBER)

    weaknesses = [
        ("👤", "Social Engineering & Authority Bias",
         "Employees trusted urgent CEO-level messages without verifying the actual sender identity or calling back."),
        ("📦", "Archive Camouflage",
         "Windows hides file extensions by default. 'Statement.pdf.exe' looks like a PDF to ordinary users."),
        ("⚙️", "DLL Sideloading (T1574.002)",
         "A legitimate-looking .exe loads a malicious companion .dll from the same directory, bypassing basic AV signatures."),
        ("🌐", "Persistent WhatsApp Web Sessions",
         "Long-lived browser session tokens allow full WhatsApp Web access without re-scanning the QR code."),
        ("📵", "No Independent Payment Verification",
         "Companies lacked out-of-band voice/in-person confirmation for urgent wire transfers initiated over messaging apps."),
        ("🛡️", "Email Gateway Bypass",
         "Delivery through personal/corporate WhatsApp completely bypasses SMTP email security solutions."),
    ]

    for i, (icon, title, desc) in enumerate(weaknesses):
        col = i % 2
        row = i // 2
        cx = Inches(0.5) + col * Inches(6.4)
        cy = Inches(1.2) + row * Inches(1.9)
        add_rect(s, cx, cy, Inches(6.2), Inches(1.75), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, icon, cx + Inches(0.15), cy + Inches(0.15), Inches(0.7), Inches(0.7),
                 font_size=Pt(26))
        add_text(s, title, cx + Inches(0.9), cy + Inches(0.12), Inches(5.1), Inches(0.5),
                 font_size=Pt(13.5), color=CYAN, bold=True)
        add_text(s, desc, cx + Inches(0.9), cy + Inches(0.62), Inches(5.1), Inches(1.0),
                 font_size=Pt(11.5), color=SLATE)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_07_existing_solutions(prs):
    """Slide 7 – Why Existing Tools Failed"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "WHY EXISTING SECURITY TOOLS FAILED", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.5), Inches(0.04), fill_color=RED_HI)

    tools = [
        ("Email Security Gateway", "❌  Completely bypassed", "WhatsApp is not an email channel. SMTP gateway provides zero coverage for WhatsApp-based payload delivery.", RED_HI),
        ("Traditional Antivirus (AV)", "⚠️  Partially bypassed", "Freshly compiled DLL sideloading pairs evade hash-based signatures during zero-day release windows.", AMBER),
        ("VirusTotal / Cloud Scanners", "❌  Impractical in corporate context", "Uploading confidential financial statements to public cloud violates DPDPA 2023 data privacy compliance.", RED_HI),
        ("User Awareness Training", "⚠️  Insufficient alone", "Authority bias and artificial urgency override training for even security-aware employees under time pressure.", AMBER),
    ]

    for i, (tool, result, reason, bc) in enumerate(tools):
        cy = Inches(1.2) + i * Inches(1.4)
        add_rect(s, Inches(0.5), cy, Inches(3.2), Inches(1.2), fill_color=PANEL_DARK, line_color=bc)
        add_text(s, tool, Inches(0.65), cy + Inches(0.1), Inches(3.0), Inches(0.45),
                 font_size=Pt(14), color=WHITE, bold=True)
        add_text(s, result, Inches(0.65), cy + Inches(0.55), Inches(3.0), Inches(0.5),
                 font_size=Pt(12), color=bc, bold=True)
        add_rect(s, Inches(3.85), cy, Inches(9.0), Inches(1.2), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, reason, Inches(4.0), cy + Inches(0.15), Inches(8.7), Inches(0.9),
                 font_size=Pt(13), color=SLATE)

    add_para_box(s, [
        "✅  BossGuard fills the Gap: Local, private, pre-execution static inspection. No cloud upload required. Works offline."
    ], Inches(0.5), Inches(6.95) - Inches(0.4), Inches(12.3), Inches(0.75),
    bg=RGBColor(0x05, 0x1a, 0x12), border=GREEN_OK, font_size=Pt(14))

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_08_bossguard_solution(prs):
    """Slide 8 – Proposed Solution: BossGuard"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "PROPOSED SOLUTION — BOSSGUARD", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.0), Inches(0.04), fill_color=CYAN)

    add_para_box(s, [
        "BossGuard is an educational defensive cybersecurity prototype built in Python + Streamlit.",
        "It performs safe static analysis of suspicious files without executing them.",
        "",
        "Core Philosophy:",
        "  ▸ Pre-Execution First — inspect before the OS loader ever touches the bytes",
        "  ▸ Absolute Zero-Execution — no subprocess, no DLL load, no shell call",
        "  ▸ Explainable Heuristics — transparent 0-100 point scoring",
        "  ▸ Actionable Response — quarantine + formal incident report",
    ], Inches(0.5), Inches(1.15), Inches(7.4), Inches(3.5),
    bg=PANEL_DARK, border=BORDER, font_size=Pt(13), title="What is BossGuard?")

    add_text(s, "Technology Stack", Inches(8.1), Inches(1.1), Inches(4.7), Inches(0.4),
             font_size=Pt(15), color=CYAN, bold=True)

    stack = [
        ("🐍", "Python 3.14", "Core language"),
        ("⚡", "Streamlit 1.64", "SOC Web Interface"),
        ("🔑", "hashlib", "SHA-256 Cryptographic Digest"),
        ("📦", "zipfile", "Safe In-Memory Archive Inspection"),
        ("📊", "Plotly", "Interactive Threat Gauges & Radar Charts"),
        ("📄", "python-docx / pptx", "Document Generation"),
    ]
    for i, (icon, lib, desc) in enumerate(stack):
        cy = Inches(1.6) + i * Inches(0.8)
        add_rect(s, Inches(8.1), cy, Inches(0.55), Inches(0.6), fill_color=CYAN)
        add_text(s, icon, Inches(8.1), cy, Inches(0.55), Inches(0.6),
                 font_size=Pt(16), align=PP_ALIGN.CENTER)
        add_rect(s, Inches(8.7), cy, Inches(4.3), Inches(0.6), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, f"{lib} — {desc}", Inches(8.82), cy + Inches(0.08), Inches(4.1), Inches(0.5),
                 font_size=Pt(11.5), color=SLATE)

    add_para_box(s, [
        "⛔  BossGuard is NOT an antivirus, NOT VirusTotal, and NOT a hacking tool.",
        "     It is a student-built educational defensive prototype for pre-execution triage."
    ], Inches(0.5), Inches(4.8), Inches(7.4), Inches(0.95),
    bg=RGBColor(0x0f, 0x17, 0x2a), border=AMBER, font_size=Pt(13))

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_09_architecture(prs):
    """Slide 9 – BossGuard Architecture & Workflow"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "BOSSGUARD — SYSTEM ARCHITECTURE & ANALYSIS FLOW", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.5), Inches(0.04), fill_color=CYAN)

    # Workflow Arrow Chain
    steps_flow = [
        "📤\nFile\nIngestion",
        "🔑\nSHA-256\nHash",
        "📦\nZIP\nInspection",
        "🔴\nEXE/DLL\nDetection",
        "🔑\nKeyword\nAnalysis",
        "📊\nRisk\nScoring",
        "🔒\nQuarantine\n+ Report"
    ]
    box_w = Inches(1.55)
    gap   = Inches(0.25)
    total_w = len(steps_flow) * box_w + (len(steps_flow) - 1) * gap
    start_x = (PW - total_w) / 2

    for i, step in enumerate(steps_flow):
        cx = start_x + i * (box_w + gap)
        cy = Inches(1.3)
        is_last = (i == len(steps_flow) - 1)
        bg_col = (RGBColor(0x05, 0x1a, 0x12) if is_last else PANEL_DARK)
        bc_col = (GREEN_OK if is_last else CYAN)
        add_rect(s, cx, cy, box_w, Inches(1.5), fill_color=bg_col, line_color=bc_col)
        add_text(s, step, cx, cy + Inches(0.1), box_w, Inches(1.35),
                 font_size=Pt(12), color=(GREEN_OK if is_last else WHITE),
                 align=PP_ALIGN.CENTER, bold=(i == 0 or is_last))
        if i < len(steps_flow) - 1:
            ax = cx + box_w + gap * 0.1
            add_text(s, "▶", ax, cy + Inches(0.55), gap * 0.8, Inches(0.4),
                     font_size=Pt(14), color=CYAN, align=PP_ALIGN.CENTER)

    # Zero Execution Banner
    add_para_box(s, [
        "🔒  ZERO-EXECUTION GUARANTEE: File bytes are only read into RAM (io.BytesIO). No subprocess. No OS loader. No shell execution. No DLL loading."
    ], Inches(0.5), Inches(3.1), Inches(12.3), Inches(0.8),
    bg=RGBColor(0x05, 0x1a, 0x12), border=GREEN_OK, font_size=Pt(14))

    # Columns detail
    modules = [
        ("🔑 SHA-256 Hash", "hashlib.sha256() generates a 64-char cryptographic fingerprint. Deterministic, collision-resistant, irreversible."),
        ("📦 ZIP Inspection", "zipfile.ZipFile(io.BytesIO, 'r') reads archive table of contents without extracting files to disk."),
        ("🔴 Binary Detection", "Scans namelist() for .exe, .dll, .bat, .cmd, .ps1, .vbs extensions with severity tagging."),
        ("📊 Risk Engine", "Heuristic score = min(100, Σ weights). Classifies LOW / MEDIUM / HIGH."),
        ("🔒 Quarantine", "Renames file with .isolated extension into quarantine/ so Windows cannot execute it."),
        ("📋 Audit Report", "Downloads a timestamped incident dossier (.txt) with SHA-256, indicators, and recommendations."),
    ]
    for i, (title, desc) in enumerate(modules):
        col = i % 3
        row = i // 3
        cx = Inches(0.5) + col * Inches(4.2)
        cy = Inches(4.1) + row * Inches(1.4)
        add_rect(s, cx, cy, Inches(4.1), Inches(1.28), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, title, cx + Inches(0.15), cy + Inches(0.1), Inches(3.9), Inches(0.4),
                 font_size=Pt(13), color=CYAN, bold=True)
        add_text(s, desc, cx + Inches(0.15), cy + Inches(0.5), Inches(3.9), Inches(0.7),
                 font_size=Pt(11), color=SLATE)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_10_dashboard(prs):
    """Slide 10 – Dashboard Features"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "BOSSGUARD DASHBOARD FEATURES — SOC CONSOLE TOUR", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.0), Inches(0.04), fill_color=CYAN)

    features = [
        ("⚡", "Live Telemetry Badges",
         "SYSTEM ONLINE | ENGINE: STATIC SAFE | EXECUTION GUARD: ACTIVE\nConfirms zero-execution mode is enforced."),
        ("🎛️", "Top KPI Statistics",
         "Live session counters: Ingested Artifacts, Critical Threats (HIGH), Quarantine Vaulted, Detonation Guard 100%."),
        ("📊", "Speedometer Threat Gauge",
         "Plotly interactive radial dial showing threat score 0–100. Color zones: 🟢 Low | 🟡 Medium | 🔴 High."),
        ("🕸️", "Multi-Vector Attack Radar",
         "Spider chart mapping 5 threat dimensions: Container Evasion, Executable, Sideloading, Script Dropper, Social Engineering."),
        ("📦", "Container Decomposition Tree",
         "Safe in-memory X-Ray of ZIP archives. Tags files: 🔴 EXECUTABLE | 🟠 LIBRARY | 🟡 SCRIPT | 📄 DOCUMENT."),
        ("📈", "Threat Analytics View",
         "Session-level bar chart comparing all scanned files + severity tier donut chart across LOW/MEDIUM/HIGH."),
        ("🔒", "Quarantine Isolation Vault",
         "Isolates files with .isolated extension preventing Windows from recognizing them as executable."),
        ("📋", "Incident Audit Dossier",
         "Downloadable formal security report with SHA-256, indicators, archive tree, and containment directives."),
    ]

    for i, (icon, title, desc) in enumerate(features):
        col = i % 2
        row = i // 2
        cx = Inches(0.4) + col * Inches(6.45)
        cy = Inches(1.15) + row * Inches(1.5)
        add_rect(s, cx, cy, Inches(0.75), Inches(1.3), fill_color=CYAN)
        add_text(s, icon, cx, cy + Inches(0.28), Inches(0.75), Inches(0.75),
                 font_size=Pt(26), align=PP_ALIGN.CENTER)
        add_rect(s, cx + Inches(0.8), cy, Inches(5.5), Inches(1.3), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, title, cx + Inches(0.95), cy + Inches(0.08), Inches(5.25), Inches(0.4),
                 font_size=Pt(13), color=CYAN, bold=True)
        add_text(s, desc, cx + Inches(0.95), cy + Inches(0.48), Inches(5.25), Inches(0.75),
                 font_size=Pt(11), color=SLATE)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_11_demo(prs):
    """Slide 11 – Live Demo: 6 Practical Test Cases"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "LIVE DEMO — 6 PRACTICAL TEST CASES", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.0), Inches(0.04), fill_color=CYAN)

    cases = [
        ("TC-1", "Demo_1_Annual_Meeting_Minutes.txt",  "0/100",  "LOW",    GREEN_OK, "Baseline control — proves no false alarms on normal documents."),
        ("TC-2", "Demo_2_Standalone_Library.dll",       "20/100", "LOW",    GREEN_OK, "Direct DLL upload — informational +20 pts warning."),
        ("TC-3", "Demo_3_Project_Documentation.zip",   "10/100", "LOW",    GREEN_OK, "Benign ZIP — proves not every archive is flagged."),
        ("TC-4", "Demo_4_Urgent_Payment_Instructions.zip", "40/100", "MEDIUM", AMBER, "Script dropper ZIP — .bat + 'payment/urgent' keywords."),
        ("TC-5", "Demo_5_MCA_Compliance_Audit.zip",    "50/100", "MEDIUM", AMBER, "I4C MCA.zip simulation — hidden .exe + 'mca' keyword."),
        ("TC-6", "Demo_6_Statement_of_Account.zip",    "80/100", "HIGH",   RED_HI, "FULL BOSS SCAM SIM — ZIP + EXE + DLL + keyword = CRITICAL."),
    ]

    for i, (tc, fname, score, level, lc, note) in enumerate(cases):
        cy = Inches(1.2) + i * Inches(0.98)
        bg_c = RGBColor(0x1a, 0x07, 0x07) if level=="HIGH" else (RGBColor(0x18, 0x11, 0x00) if level=="MEDIUM" else PANEL_DARK)
        add_rect(s, Inches(0.4), cy, Inches(0.7), Inches(0.8), fill_color=lc)
        add_text(s, tc, Inches(0.4), cy + Inches(0.12), Inches(0.7), Inches(0.6),
                 font_size=Pt(11), color=BG_DARK, bold=True, align=PP_ALIGN.CENTER)
        add_rect(s, Inches(1.15), cy, Inches(12.3), Inches(0.8), fill_color=bg_c, line_color=lc)
        add_text(s, fname, Inches(1.28), cy + Inches(0.06), Inches(5.5), Inches(0.35),
                 font_size=Pt(12), color=WHITE, bold=True)
        add_text(s, note, Inches(1.28), cy + Inches(0.42), Inches(7.5), Inches(0.35),
                 font_size=Pt(11), color=SLATE)
        add_text(s, score, Inches(9.0), cy + Inches(0.1), Inches(1.6), Inches(0.6),
                 font_size=Pt(22), color=lc, bold=True, align=PP_ALIGN.CENTER)
        add_rect(s, Inches(10.7), cy + Inches(0.15), Inches(1.5), Inches(0.55), fill_color=lc)
        add_text(s, level, Inches(10.7), cy + Inches(0.15), Inches(1.5), Inches(0.55),
                 font_size=Pt(14), color=BG_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_12_scoring(prs):
    """Slide 12 – Risk Scoring Formula & Classification"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "RISK SCORING ENGINE — MATHEMATICAL FORMULA", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.0), Inches(0.04), fill_color=CYAN)

    add_para_box(s, ["Risk Score  =  min ( 100 ,  Σ  Weight_i × Indicator_i )"],
                 Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.7),
                 bg=RGBColor(0x0a, 0x1a, 0x2e), border=CYAN, font_size=Pt(18), title_color=CYAN)

    scoring_rows = [
        ("Archive Container (.zip) Detected",      "+10 pts", "Encapsulation conceals inner binaries from default OS view."),
        ("Nested Executable (.exe) Inside ZIP",    "+30 pts", "Primary weaponized delivery payload indicator."),
        ("Nested DLL (.dll) Inside ZIP",           "+30 pts", "DLL Sideloading risk (I4C Boss Scam pattern — T1574.002)."),
        ("Script (.bat/.cmd/.ps1/.vbs) In ZIP",    "+20 pts", "Automated execution staging risk."),
        ("Direct Executable (.exe) Upload",        "+20 pts", "Standalone Windows binary — immediate execution hazard."),
        ("Direct Dynamic Library (.dll) Upload",   "+20 pts", "Standalone DLL — library staging risk."),
        ("Social Engineering Keyword Match",        "+10 pts", "statement / account / rbi / mca / payment / urgent"),
    ]

    for i, (indicator, pts, reason) in enumerate(scoring_rows):
        cy = Inches(2.0) + i * Inches(0.7)
        bg = PANEL_DARK if i % 2 == 0 else RGBColor(0x09, 0x0d, 0x1e)
        add_rect(s, Inches(0.5), cy, Inches(5.2), Inches(0.62), fill_color=bg, line_color=BORDER)
        add_text(s, indicator, Inches(0.65), cy + Inches(0.1), Inches(5.0), Inches(0.45),
                 font_size=Pt(12), color=WHITE)
        add_rect(s, Inches(5.75), cy, Inches(1.1), Inches(0.62),
                 fill_color=RGBColor(0x04, 0x1a, 0x2e), line_color=CYAN)
        add_text(s, pts, Inches(5.75), cy + Inches(0.1), Inches(1.1), Inches(0.45),
                 font_size=Pt(13), color=CYAN, bold=True, align=PP_ALIGN.CENTER)
        add_rect(s, Inches(6.9), cy, Inches(6.0), Inches(0.62), fill_color=bg, line_color=BORDER)
        add_text(s, reason, Inches(7.05), cy + Inches(0.1), Inches(5.8), Inches(0.45),
                 font_size=Pt(11.5), color=SLATE)

    # Risk Tier Classification
    tiers = [
        ("0 – 29",  "LOW",    "Routine Handling",    GREEN_OK),
        ("30 – 59", "MEDIUM", "Quarantine Advised",  AMBER),
        ("60 – 100","HIGH",   "Critical Alert",      RED_HI),
    ]
    for i, (rng, tier, action, tc) in enumerate(tiers):
        cx = Inches(0.5) + i * Inches(4.1)
        cy = Inches(6.9)
        add_rect(s, cx, cy, Inches(3.9), Inches(0.75), fill_color=PANEL_DARK, line_color=tc)
        add_text(s, f"{rng}  →  {tier}  |  {action}", cx + Inches(0.15), cy + Inches(0.15),
                 Inches(3.65), Inches(0.5), font_size=Pt(13), color=tc, bold=True)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_13_results(prs):
    """Slide 13 – Testing Results"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "TESTING & VALIDATION RESULTS", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(4.0), Inches(0.04), fill_color=CYAN)

    add_para_box(s, [
        "All testing was performed using 100% harmless dummy files.",
        "No real malware was used during development or demonstration.",
    ], Inches(0.5), Inches(1.1), Inches(12.3), Inches(0.75),
    bg=RGBColor(0x05, 0x1a, 0x12), border=GREEN_OK, font_size=Pt(14))

    metrics = [
        ("6 / 6", "Test Cases Passed", "100% classification accuracy", GREEN_OK),
        ("0", "False Positives on Safe Files", "TC-1 and TC-3 correctly scored LOW", GREEN_OK),
        ("80 / 100", "Boss Scam Simulation Score", "TC-6: ZIP + EXE + DLL + Keyword = HIGH", RED_HI),
        ("0", "Subprocess Executions", "Zero child processes spawned during all tests", CYAN),
    ]

    for i, (val, title, desc, c) in enumerate(metrics):
        col = i % 2
        row = i // 2
        cx = Inches(0.5) + col * Inches(6.4)
        cy = Inches(2.1) + row * Inches(2.0)
        add_rect(s, cx, cy, Inches(6.2), Inches(1.8), fill_color=PANEL_DARK, line_color=c)
        add_text(s, val, cx + Inches(0.2), cy + Inches(0.1), Inches(5.8), Inches(0.85),
                 font_size=Pt(42), color=c, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, title, cx + Inches(0.2), cy + Inches(0.95), Inches(5.8), Inches(0.4),
                 font_size=Pt(14), color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, desc, cx + Inches(0.2), cy + Inches(1.35), Inches(5.8), Inches(0.35),
                 font_size=Pt(11), color=SLATE, align=PP_ALIGN.CENTER)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_14_limitations(prs):
    """Slide 14 – Limitations & Future Scope"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "LIMITATIONS & FUTURE DEVELOPMENT SCOPE", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(24), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(5.0), Inches(0.04), fill_color=AMBER)

    limitations = [
        "Static Analysis Only — cannot detect runtime memory injection or process hollowing.",
        "Password-Protected ZIPs — encrypted container contents cannot be parsed without keys.",
        "No WhatsApp Protocol Hook — operates as a client-side triage station only.",
        "Filename Heuristics — keyword matching can produce false positives on legitimate files.",
        "No Live Signature Database — no hash comparison against threat intelligence feeds.",
        "Educational Prototype — not a replacement for commercial antivirus or EDR.",
    ]
    add_para_box(s, [f"⚠️  {l}" for l in limitations],
                 Inches(0.5), Inches(1.15), Inches(6.3), Inches(4.4),
                 bg=PANEL_DARK, border=AMBER, font_size=Pt(13), title="Current Limitations")

    future = [
        ("🧬", "PE Header Analysis", "Inspect compile timestamps, section entropy, import tables using pefile."),
        ("🔍", "YARA Rule Integration", "Scan in-memory buffers against community malware signature rule sets."),
        ("📡", "Shannon Entropy Analysis", "Detect packed/obfuscated payloads via mathematical entropy metrics."),
        ("🌐", "VirusTotal API Bridge", "Privacy-preserving SHA-256 hash lookups without uploading file bytes."),
        ("🤖", "ML Classifier", "Train a lightweight binary classifier on benign/malicious static features."),
    ]
    add_text(s, "Future Development Scope", Inches(7.0), Inches(1.1), Inches(5.9), Inches(0.5),
             font_size=Pt(16), color=CYAN, bold=True)
    for i, (icon, title, desc) in enumerate(future):
        cy = Inches(1.65) + i * Inches(0.98)
        add_rect(s, Inches(7.0), cy, Inches(0.7), Inches(0.82), fill_color=CYAN)
        add_text(s, icon, Inches(7.0), cy + Inches(0.12), Inches(0.7), Inches(0.6),
                 font_size=Pt(22), align=PP_ALIGN.CENTER)
        add_rect(s, Inches(7.75), cy, Inches(5.15), Inches(0.82), fill_color=PANEL_DARK, line_color=BORDER)
        add_text(s, title, Inches(7.9), cy + Inches(0.05), Inches(4.9), Inches(0.3),
                 font_size=Pt(12.5), color=CYAN, bold=True)
        add_text(s, desc, Inches(7.9), cy + Inches(0.42), Inches(4.9), Inches(0.38),
                 font_size=Pt(11), color=SLATE)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_15_conclusion(prs):
    """Slide 15 – Conclusion"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)
    add_text(s, "CONCLUSION", Inches(0.5), Inches(0.2), Inches(12.5), Inches(0.65),
             font_size=Pt(30), color=WHITE, bold=True)
    add_rect(s, Inches(0.5), Inches(0.88), Inches(2.5), Inches(0.04), fill_color=CYAN)

    add_para_box(s, [
        "The 2026 WhatsApp Boss Scam campaign demonstrated how adversaries exploit instant messaging trust, authority bias, and archive camouflage to deliver DLL sideloading payloads — bypassing traditional email security and leading to device compromise and financial fraud.",
        "",
        "BossGuard addresses the critical pre-execution gap by providing a safe, local, offline static inspection engine that:",
        "   ✅  Generates cryptographic SHA-256 fingerprints",
        "   ✅  Decomposes archive containers without extraction",
        "   ✅  Detects EXE, DLL, and script payloads with threat tagging",
        "   ✅  Evaluates social-engineering filename lures",
        "   ✅  Computes a transparent heuristic risk score (0–100)",
        "   ✅  Provides quarantine isolation and forensic reporting",
        "   ✅  Visualizes attack vectors through live Plotly radar charts and gauges",
    ], Inches(0.5), Inches(1.15), Inches(12.3), Inches(4.2),
    bg=PANEL_DARK, border=BORDER, font_size=Pt(13.5))

    add_para_box(s, [
        "BossGuard proves that a lightweight student-built prototype can meaningfully demonstrate a realistic cybersecurity defensive workflow, connecting academic theory with real-world threat intelligence from official I4C / MHA advisories."
    ], Inches(0.5), Inches(5.55), Inches(12.3), Inches(1.0),
    bg=RGBColor(0x05, 0x1a, 0x12), border=GREEN_OK, font_size=Pt(14))

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

def slide_16_thankyou(prs):
    """Slide 16 – Thank You"""
    s = blank(prs); fill_bg(s, BG_DARK)
    add_rect(s, 0, 0, PW, Inches(0.06), fill_color=CYAN)

    add_text(s, "🛡️", Inches(5.75), Inches(0.6), Inches(1.8), Inches(1.8),
             font_size=Pt(72), align=PP_ALIGN.CENTER)

    add_text(s, "THANK YOU", Inches(1.0), Inches(2.2), Inches(11.3), Inches(1.2),
             font_size=Pt(64), color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "Questions & Discussion Welcome", Inches(1.0), Inches(3.35), Inches(11.3), Inches(0.7),
             font_size=Pt(24), color=CYAN, align=PP_ALIGN.CENTER, italic=True)

    add_rect(s, Inches(2.5), Inches(4.2), Inches(8.3), Inches(0.04), fill_color=BORDER)

    add_text(s, "Jabir Inamdar  &  Prathamesh Thakur",
             Inches(1.5), Inches(4.5), Inches(10.3), Inches(0.65),
             font_size=Pt(26), color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "TY BSC CDS  |  Division H3",
             Inches(1.5), Inches(5.1), Inches(10.3), Inches(0.55),
             font_size=Pt(20), color=CYAN, align=PP_ALIGN.CENTER)

    add_text(s, "Case Study Based on:  I4C / MHA Advisory — 22 June 2026 & 7 August 2026  |  WhatsApp Boss Scam Campaign",
             Inches(0.5), Inches(6.7), Inches(12.3), Inches(0.5),
             font_size=Pt(11), color=SLATE, align=PP_ALIGN.CENTER)

    add_rect(s, 0, PH - Inches(0.06), PW, Inches(0.06), fill_color=CYAN)
    return s

# ═════════════════════════════════════════════════════════════
#  MAIN BUILD FUNCTION
# ═════════════════════════════════════════════════════════════
def build_ppt():
    prs = new_prs()

    slide_01_title(prs)
    slide_02_agenda(prs)
    slide_03_intro(prs)
    slide_04_boss_scam(prs)
    slide_05_attack_chain(prs)
    slide_06_weaknesses(prs)
    slide_07_existing_solutions(prs)
    slide_08_bossguard_solution(prs)
    slide_09_architecture(prs)
    slide_10_dashboard(prs)
    slide_11_demo(prs)
    slide_12_scoring(prs)
    slide_13_results(prs)
    slide_14_limitations(prs)
    slide_15_conclusion(prs)
    slide_16_thankyou(prs)

    out = os.path.join(BASE_DIR, "BossGuard_Presentation.pptx")
    prs.save(out)
    print(f"[OK] Presentation saved: {out}")
    return out

if __name__ == "__main__":
    build_ppt()
