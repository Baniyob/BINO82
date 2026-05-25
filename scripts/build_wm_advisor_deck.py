"""Build executive deck explaining the WM Advisor agent suite."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OUTPUT = "/home/user/BINO82/docs/presentations/WM_Advisor_Agent_Suite.pptx"

# Brand palette — navy / gold / neutral
NAVY = RGBColor(0x0B, 0x1F, 0x3A)
NAVY_LIGHT = RGBColor(0x1E, 0x3A, 0x5F)
GOLD = RGBColor(0xC9, 0xA2, 0x27)
GOLD_LIGHT = RGBColor(0xE8, 0xCB, 0x5C)
TEAL = RGBColor(0x2A, 0x9D, 0x8F)
CORAL = RGBColor(0xE7, 0x6F, 0x51)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF4, 0xF4, 0xF4)
MID_GRAY = RGBColor(0xB0, 0xB0, 0xB0)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)


def add_bg(slide, color=WHITE):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    slide.shapes._spTree.remove(bg._element)
    slide.shapes._spTree.insert(2, bg._element)
    return bg


def add_text(slide, x, y, w, h, text, size=14, bold=False, color=DARK_GRAY,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font="Calibri"):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def add_rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def add_chip(slide, x, y, w, h, text, fill, text_color=WHITE, size=10, bold=True):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    shp.shadow.inherit = False
    tf = shp.text_frame
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = text_color
    return shp


def add_header(slide, eyebrow, title, page_num=None, total=None):
    # Top accent bar
    add_rect(slide, 0, 0, Inches(13.333), Inches(0.18), fill=GOLD)
    # Eyebrow
    add_text(slide, Inches(0.5), Inches(0.35), Inches(8), Inches(0.3),
             eyebrow.upper(), size=10, bold=True, color=GOLD)
    # Title
    add_text(slide, Inches(0.5), Inches(0.62), Inches(12.3), Inches(0.7),
             title, size=28, bold=True, color=NAVY)
    # Underline
    add_rect(slide, Inches(0.5), Inches(1.35), Inches(0.6), Inches(0.04), fill=GOLD)
    # Page number
    if page_num and total:
        add_text(slide, Inches(12.4), Inches(7.05), Inches(0.85), Inches(0.3),
                 f"{page_num} / {total}", size=9, color=MID_GRAY, align=PP_ALIGN.RIGHT)
    # Footer brand
    add_text(slide, Inches(0.5), Inches(7.05), Inches(8), Inches(0.3),
             "WM ADVISOR  ·  AGENT SUITE BRIEFING", size=9, bold=True, color=NAVY)


def add_footer_band(slide):
    add_rect(slide, 0, Inches(7.32), Inches(13.333), Inches(0.18), fill=NAVY)


# -------------------------------------------------------------------
# Build deck
# -------------------------------------------------------------------
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

TOTAL = 12

# ─────────────────────────────────────────────────────────────
# Slide 1 — Cover
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank)
add_bg(s, NAVY)
# Gold diagonal accent
acc = s.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Inches(9.5), Inches(0), Inches(3.8), Inches(7.5))
acc.fill.solid()
acc.fill.fore_color.rgb = GOLD
acc.line.fill.background()
acc.shadow.inherit = False
# Logo block
add_rect(s, Inches(0.6), Inches(0.6), Inches(0.18), Inches(0.7), fill=GOLD)
add_text(s, Inches(0.9), Inches(0.55), Inches(6), Inches(0.4),
         "CLAUDE FOR FINANCIAL SERVICES", size=11, bold=True, color=GOLD)
add_text(s, Inches(0.9), Inches(0.85), Inches(6), Inches(0.4),
         "Wealth Management Practice", size=10, color=WHITE)
# Hero title
add_text(s, Inches(0.6), Inches(2.4), Inches(8.5), Inches(1.2),
         "The AI-Powered", size=44, bold=True, color=WHITE)
add_text(s, Inches(0.6), Inches(3.1), Inches(8.5), Inches(1.2),
         "Wealth Advisor", size=58, bold=True, color=GOLD)
add_text(s, Inches(0.6), Inches(4.2), Inches(8.5), Inches(0.6),
         "20 integrated agents. One unified practice.", size=20, color=WHITE)
# Stats strip
stat_y = Inches(5.6)
for i, (n, lbl) in enumerate([("20", "Plugins"), ("80+", "Skills"), ("5h", "vs. 30h Onboarding"), ("83%", "Time saved")]):
    add_text(s, Inches(0.6 + i*2.1), stat_y, Inches(1.8), Inches(0.5),
             n, size=32, bold=True, color=GOLD)
    add_text(s, Inches(0.6 + i*2.1), Inches(6.15), Inches(1.8), Inches(0.3),
             lbl, size=10, bold=True, color=WHITE)
add_text(s, Inches(0.6), Inches(7.05), Inches(8), Inches(0.3),
         "Executive Briefing  ·  Prepared for Senior Leadership", size=10, color=MID_GRAY)

# ─────────────────────────────────────────────────────────────
# Slide 2 — Executive Summary
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Executive Summary", "Why this matters now", 2, TOTAL)

# Left: problem
add_rect(s, Inches(0.5), Inches(1.7), Inches(6.0), Inches(5.3), fill=LIGHT_GRAY)
add_text(s, Inches(0.7), Inches(1.85), Inches(5.6), Inches(0.4),
         "THE PROBLEM", size=11, bold=True, color=CORAL)
add_text(s, Inches(0.7), Inches(2.2), Inches(5.6), Inches(0.6),
         "Advisors spend 70% of their time on prep, not on clients.", size=18, bold=True, color=NAVY)
problems = [
    ("Onboarding", "22-32 hrs to fully onboard a new HNW relationship"),
    ("Meeting prep", "2-3 hrs per client review just gathering data"),
    ("Reporting", "Quarterly statement cycle consumes 1-2 weeks/year"),
    ("Tax planning", "TLH opportunities missed for lack of bandwidth"),
    ("Alts oversight", "LP statements rarely audited before delivery"),
]
y = Inches(3.1)
for label, txt in problems:
    add_text(s, Inches(0.8), y, Inches(1.5), Inches(0.3),
             label, size=11, bold=True, color=NAVY)
    add_text(s, Inches(2.3), y, Inches(4.1), Inches(0.3),
             txt, size=11, color=DARK_GRAY)
    y += Inches(0.55)

# Right: solution
add_rect(s, Inches(6.85), Inches(1.7), Inches(6.0), Inches(5.3), fill=NAVY)
add_text(s, Inches(7.05), Inches(1.85), Inches(5.6), Inches(0.4),
         "THE SOLUTION", size=11, bold=True, color=GOLD)
add_text(s, Inches(7.05), Inches(2.2), Inches(5.6), Inches(0.9),
         "A coordinated agent suite that handles the prep — so advisors handle clients.",
         size=18, bold=True, color=WHITE)
solutions = [
    ("Onboard", "5 hours, not 30"),
    ("Prep", "15 min briefing pack on demand"),
    ("Report", "One-click quarterly statements"),
    ("TLH", "Scans every taxable account continuously"),
    ("Alts", "LP statements auto-audited pre-distribution"),
]
y = Inches(3.4)
for label, txt in solutions:
    add_chip(s, Inches(7.05), y, Inches(1.5), Inches(0.32), label, GOLD, NAVY, 11)
    add_text(s, Inches(8.7), y, Inches(4.0), Inches(0.32),
             txt, size=11, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    y += Inches(0.55)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 3 — The agent suite at a glance
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Suite Overview", "20 plugins organized into 7 tiers", 3, TOTAL)

tiers = [
    ("Core Advisor Toolkit",      ["wealth-management", "meeting-prep-agent", "financial-analysis"], TEAL),
    ("Investment Research",       ["equity-research", "earnings-reviewer", "market-researcher", "sp-global"], NAVY_LIGHT),
    ("FI, Macro & Modeling",      ["lseg", "model-builder"], GOLD),
    ("HNW / Alternatives",        ["private-equity", "valuation-reviewer", "statement-auditor"], CORAL),
    ("Liquidity-Event Advisory",  ["investment-banking", "pitch-agent"], NAVY),
    ("Onboarding & Ops",          ["operations", "kyc-screener", "fund-admin", "gl-reconciler", "month-end-closer"], TEAL),
    ("Distribution",              ["claude-for-msft-365-install"], MID_GRAY),
]

y = Inches(1.65)
row_h = Inches(0.74)
for tier, plugins, color in tiers:
    add_rect(s, Inches(0.5), y, Inches(0.15), row_h - Inches(0.1), fill=color)
    add_text(s, Inches(0.75), y, Inches(3.0), row_h - Inches(0.1),
             tier, size=13, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    # plugin chips
    x = Inches(3.85)
    for p in plugins:
        chip_w = Inches(max(1.4, 0.11 * len(p) + 0.5))
        add_chip(s, x, y + Inches(0.1), chip_w, Inches(0.4), p, color, WHITE, 10)
        x += chip_w + Inches(0.12)
    y += row_h

# Legend / count
add_rect(s, Inches(0.5), Inches(6.85), Inches(12.3), Inches(0.35), fill=LIGHT_GRAY)
add_text(s, Inches(0.7), Inches(6.88), Inches(12.0), Inches(0.3),
         "All agents share memory & context — no copy-paste between tools. Skills compose into workflows.",
         size=11, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 4 — The core WM toolkit (6 skills)
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Core Toolkit", "Six skills cover every advisor workflow", 4, TOTAL)

cards = [
    ("/proposal", "Investment Proposal", "Pitch new prospects with proposed allocation, expected outcomes, and fees.", "Prospecting", GOLD),
    ("/financial-plan", "Financial Plan", "Retirement, education, estate, cash flow — full plan in 2-3 hrs vs. 12 hrs.", "Planning", TEAL),
    ("/client-review", "Client Review", "Meeting prep with performance, allocation, talking points, action items.", "Quarterly", NAVY_LIGHT),
    ("/client-report", "Client Report", "Quarterly/annual statements with returns, allocation, market commentary.", "Reporting", NAVY),
    ("/rebalance", "Rebalance", "Drift analysis with tax-aware trade list, wash-sale checks.", "Ongoing", CORAL),
    ("/tlh", "Tax-Loss Harvesting", "Continuous scan for losses, replacement securities, wash-sale calendar.", "Tax", GOLD_LIGHT),
]
# 3x2 grid
cw, ch = Inches(4.05), Inches(2.45)
gap_x, gap_y = Inches(0.12), Inches(0.18)
start_x, start_y = Inches(0.5), Inches(1.7)
for i, (cmd, title, desc, tag, color) in enumerate(cards):
    col, row = i % 3, i // 3
    x = start_x + col * (cw + gap_x)
    y = start_y + row * (ch + gap_y)
    add_rect(s, x, y, cw, ch, fill=WHITE, line=MID_GRAY)
    add_rect(s, x, y, cw, Inches(0.12), fill=color)
    add_chip(s, x + Inches(0.2), y + Inches(0.3), Inches(1.0), Inches(0.32),
             tag, color, WHITE, 9)
    add_text(s, x + Inches(0.2), y + Inches(0.75), cw - Inches(0.4), Inches(0.4),
             title, size=18, bold=True, color=NAVY)
    add_text(s, x + Inches(0.2), y + Inches(1.18), cw - Inches(0.4), Inches(0.8),
             desc, size=11, color=DARK_GRAY)
    add_text(s, x + Inches(0.2), y + ch - Inches(0.4), cw - Inches(0.4), Inches(0.3),
             cmd, size=12, bold=True, color=color, font="Consolas")
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 5 — Agent architecture (how it works)
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "How It Works", "Three layers: advisor, agents, data", 5, TOTAL)

# Layer 1 — Advisor
add_rect(s, Inches(0.5), Inches(1.7), Inches(12.3), Inches(0.9), fill=NAVY)
add_text(s, Inches(0.7), Inches(1.75), Inches(2.5), Inches(0.3),
         "LAYER 1", size=10, bold=True, color=GOLD)
add_text(s, Inches(0.7), Inches(2.0), Inches(6), Inches(0.5),
         "Advisor", size=22, bold=True, color=WHITE)
add_text(s, Inches(3.5), Inches(2.05), Inches(9), Inches(0.4),
         "Conversational requests   ·   Slash commands   ·   Office add-in",
         size=12, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

# Arrow down
arr1 = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(6.4), Inches(2.65), Inches(0.5), Inches(0.3))
arr1.fill.solid(); arr1.fill.fore_color.rgb = GOLD; arr1.line.fill.background()

# Layer 2 — Agents (6 cells)
add_rect(s, Inches(0.5), Inches(3.05), Inches(12.3), Inches(2.05), fill=LIGHT_GRAY)
add_text(s, Inches(0.7), Inches(3.1), Inches(4), Inches(0.3),
         "LAYER 2  —  AGENT MESH (20 specialists, shared memory)",
         size=10, bold=True, color=NAVY)
agent_cells = [
    ("Planning", TEAL), ("Reporting", NAVY_LIGHT), ("Research", GOLD),
    ("Trading", CORAL), ("Compliance", NAVY), ("Alternatives", GOLD_LIGHT),
]
cw2 = Inches(1.95); gap = Inches(0.05)
for i, (lbl, col) in enumerate(agent_cells):
    x = Inches(0.55) + i * (cw2 + gap)
    add_rect(s, x, Inches(3.55), cw2, Inches(1.5), fill=WHITE, line=col, line_w=1.5)
    add_rect(s, x, Inches(3.55), cw2, Inches(0.32), fill=col)
    add_text(s, x, Inches(3.55), cw2, Inches(0.32),
             lbl, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# Arrow down
arr2 = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(6.4), Inches(5.15), Inches(0.5), Inches(0.3))
arr2.fill.solid(); arr2.fill.fore_color.rgb = GOLD; arr2.line.fill.background()

# Layer 3 — Data
add_rect(s, Inches(0.5), Inches(5.55), Inches(12.3), Inches(1.45), fill=NAVY_LIGHT)
add_text(s, Inches(0.7), Inches(5.6), Inches(4), Inches(0.3),
         "LAYER 3  —  CONNECTED DATA SOURCES", size=10, bold=True, color=GOLD)
sources = ["FactSet", "S&P Global", "Moody's", "Morningstar", "PitchBook", "Daloopa", "LSEG", "Aiera", "Chronograph"]
x = Inches(0.7)
for src in sources:
    w = Inches(0.11 * len(src) + 0.45)
    add_chip(s, x, Inches(6.05), w, Inches(0.45), src, GOLD, NAVY, 10)
    x += w + Inches(0.15)
add_text(s, Inches(0.7), Inches(6.6), Inches(12), Inches(0.3),
         "+ CRM, custodian feeds, internal IPS documents, KYC packets",
         size=10, color=WHITE)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 6 — End-to-end workflow: $5M onboarding
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Workflow In Action", "Onboarding a new $5M client, end-to-end", 6, TOTAL)

phases = [
    ("Pre-meeting",     "meeting-prep-agent\nmarket-researcher", "Briefing pack\n+ sector context", "15 min", TEAL),
    ("KYC + Discovery", "kyc-screener\noperations",              "Parsed packet\n+ rules grid",    "30 min", NAVY_LIGHT),
    ("Financial Plan",  "/financial-plan\nequity-research",      "Plan + concentrated\nstock view", "3 hrs",  GOLD),
    ("Proposal",        "/proposal\nlseg / ib-check-deck",       "Pitch deck\n+ FI sleeve",        "2 hrs",  CORAL),
    ("Funding",         "/rebalance\n/tlh",                       "Tax-aware\ntrade blotter",      "30 min", NAVY),
    ("Ongoing",         "/client-review\n/client-report",         "Quarterly\ncadence live",       "—",      GOLD_LIGHT),
]
cw3 = Inches(2.0); gap3 = Inches(0.07); x0 = Inches(0.5); y0 = Inches(1.75)
for i, (phase, agents, output, time, color) in enumerate(phases):
    x = x0 + i * (cw3 + gap3)
    # Step number
    add_rect(s, x, y0, cw3, Inches(0.4), fill=color)
    add_text(s, x, y0, cw3, Inches(0.4),
             f"PHASE {i+1}", size=10, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # Card body
    add_rect(s, x, y0 + Inches(0.4), cw3, Inches(4.0), fill=WHITE, line=color, line_w=1.5)
    add_text(s, x + Inches(0.15), y0 + Inches(0.5), cw3 - Inches(0.3), Inches(0.5),
             phase, size=14, bold=True, color=NAVY)
    add_text(s, x + Inches(0.15), y0 + Inches(1.05), cw3 - Inches(0.3), Inches(0.3),
             "AGENTS", size=8, bold=True, color=MID_GRAY)
    add_text(s, x + Inches(0.15), y0 + Inches(1.3), cw3 - Inches(0.3), Inches(0.9),
             agents, size=10, color=DARK_GRAY, font="Consolas")
    add_text(s, x + Inches(0.15), y0 + Inches(2.3), cw3 - Inches(0.3), Inches(0.3),
             "OUTPUT", size=8, bold=True, color=MID_GRAY)
    add_text(s, x + Inches(0.15), y0 + Inches(2.55), cw3 - Inches(0.3), Inches(0.8),
             output, size=10, color=DARK_GRAY)
    # Time badge
    add_chip(s, x + Inches(0.15), y0 + Inches(3.65), cw3 - Inches(0.3), Inches(0.35),
             f"⏱  {time}", color, WHITE, 11)
# Arrow chain
for i in range(5):
    ax = x0 + (i+1) * cw3 + i * gap3 - Inches(0.05)
    arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, ax, y0 + Inches(2.1), Inches(0.18), Inches(0.18))
    arr.fill.solid(); arr.fill.fore_color.rgb = GOLD; arr.line.fill.background()

# Summary bar
add_rect(s, Inches(0.5), Inches(6.4), Inches(12.3), Inches(0.6), fill=NAVY)
add_text(s, Inches(0.7), Inches(6.42), Inches(8), Inches(0.55),
         "Total: ~5 hours active advisor time", size=16, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, Inches(8.5), Inches(6.42), Inches(4.2), Inches(0.55),
         "vs. 22-32 hrs manually  ·  83% saved",
         size=14, bold=True, color=GOLD, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 7 — Time savings table
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Quantified Impact", "Where the hours come back", 7, TOTAL)

# Table
rows = [
    ("Activity",                  "Manual",  "With Agents",  "Time Saved"),
    ("New client onboarding",     "22-32 hr","~5 hr",         "83%"),
    ("Quarterly client review",   "3-4 hr",  "30 min",        "85%"),
    ("Quarterly performance report","2-3 hr","15 min",        "92%"),
    ("Tax-loss harvesting (Q4)",  "8-12 hr / book", "1 hr",   "92%"),
    ("Earnings-driven model update","2-3 hr","20 min",        "85%"),
    ("LP statement audit (per fund)","1-2 hr","10 min",       "90%"),
    ("Buyer-list build (biz owner)","6-8 hr","45 min",        "89%"),
]
col_w = [Inches(5.5), Inches(2.0), Inches(2.0), Inches(2.0)]
x0 = Inches(0.7); y0 = Inches(1.75)
row_h = Inches(0.55)
# header row
xh = x0
for i, txt in enumerate(rows[0]):
    add_rect(s, xh, y0, col_w[i], row_h, fill=NAVY)
    add_text(s, xh + Inches(0.15), y0, col_w[i] - Inches(0.2), row_h,
             txt, size=12, bold=True, color=WHITE,
             align=PP_ALIGN.LEFT if i==0 else PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    xh += col_w[i]
# data rows
for r_idx, row in enumerate(rows[1:]):
    yr = y0 + (r_idx+1) * row_h
    fill = LIGHT_GRAY if r_idx % 2 == 0 else WHITE
    xh = x0
    for i, txt in enumerate(row):
        add_rect(s, xh, yr, col_w[i], row_h, fill=fill, line=MID_GRAY, line_w=0.5)
        is_saved = (i == 3)
        add_text(s, xh + Inches(0.15), yr, col_w[i] - Inches(0.2), row_h,
                 txt, size=12, bold=is_saved,
                 color=TEAL if is_saved else DARK_GRAY,
                 align=PP_ALIGN.LEFT if i==0 else PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        xh += col_w[i]

# Net impact box
ybox = y0 + len(rows) * row_h + Inches(0.4)
add_rect(s, Inches(0.7), ybox, Inches(11.5), Inches(1.1), fill=GOLD)
add_text(s, Inches(0.95), ybox + Inches(0.1), Inches(11), Inches(0.4),
         "NET IMPACT — 100-client book", size=10, bold=True, color=NAVY)
add_text(s, Inches(0.95), ybox + Inches(0.4), Inches(11), Inches(0.6),
         "≈ 600 hours/year reclaimed per advisor  →  capacity for 20-30 additional relationships",
         size=18, bold=True, color=NAVY)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 8 — Compliance & data governance
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Trust & Governance", "Built for the regulated environment", 8, TOTAL)

pillars = [
    ("Auditability",     "Every agent action logged with timestamp, inputs, outputs, and source citations.",
                         ["Trade lists carry rationale", "KYC scoring carries rule cite", "TLH carries wash-sale proof"], TEAL),
    ("Compliance gates", "Hard checkpoints — agents cannot bypass advisor or compliance approval.",
                         ["KYC-rules → human sign-off", "Trades stay as draft blotter", "JEs require controller approval"], NAVY_LIGHT),
    ("Data residency",   "Connected data sources stay in their original platform — agents pull, they don't replicate.",
                         ["FactSet, S&P, Moody's etc.", "OAuth-scoped credentials", "No bulk data exfil"], GOLD),
    ("Advisor in the loop", "Agents draft; advisors decide. Nothing is auto-sent to clients.",
                         ["Statements staged for review", "Proposals staged for delivery", "Communications drafted only"], CORAL),
]
cw4 = Inches(3.05); gap4 = Inches(0.12); x0 = Inches(0.5); y0 = Inches(1.7)
for i, (title, desc, bullets, color) in enumerate(pillars):
    x = x0 + i * (cw4 + gap4)
    add_rect(s, x, y0, cw4, Inches(5.3), fill=WHITE, line=color, line_w=1.5)
    add_rect(s, x, y0, cw4, Inches(0.65), fill=color)
    add_text(s, x + Inches(0.2), y0, cw4 - Inches(0.4), Inches(0.65),
             title, size=14, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x + Inches(0.2), y0 + Inches(0.85), cw4 - Inches(0.4), Inches(1.5),
             desc, size=11, color=DARK_GRAY)
    by = y0 + Inches(2.5)
    for b in bullets:
        # bullet dot
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.25), by + Inches(0.1), Inches(0.1), Inches(0.1))
        dot.fill.solid(); dot.fill.fore_color.rgb = color; dot.line.fill.background()
        add_text(s, x + Inches(0.45), by, cw4 - Inches(0.6), Inches(0.4),
                 b, size=11, color=DARK_GRAY)
        by += Inches(0.5)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 9 — Agent specialization matrix
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Specialization Matrix", "Right agent for the right moment", 9, TOTAL)

# Stages on x, segments on y
stages = ["Prospect", "Onboard", "Plan", "Invest", "Monitor", "Report"]
segments = [("Mass affluent", TEAL), ("HNW", NAVY_LIGHT), ("UHNW / Family Office", GOLD), ("Business Owner", CORAL)]
cell_data = [
    ["meeting-prep", "kyc-screener", "financial-plan", "rebalance",       "client-review",     "client-report"],
    ["meeting-prep", "kyc-screener", "financial-plan",  "rebalance + tlh", "client-review",     "client-report"],
    ["meeting-prep", "kyc + ops",    "financial-plan",  "lseg + alt fund", "valuation-reviewer","statement-auditor"],
    ["market-resrch","kyc-screener", "financial-plan",  "investment-bank", "earnings-reviewer", "pitch-agent"],
]

cell_w = Inches(1.8); cell_h = Inches(0.85)
x0 = Inches(2.4); y0 = Inches(2.0)

# Column headers
for i, st in enumerate(stages):
    add_rect(s, x0 + i*cell_w, Inches(1.6), cell_w, Inches(0.4), fill=NAVY)
    add_text(s, x0 + i*cell_w, Inches(1.6), cell_w, Inches(0.4),
             st, size=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

for r, (seg, color) in enumerate(segments):
    yr = y0 + r * cell_h
    # row header
    add_rect(s, Inches(0.5), yr, Inches(1.9), cell_h, fill=color)
    add_text(s, Inches(0.6), yr, Inches(1.8), cell_h,
             seg, size=11, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    for c, val in enumerate(cell_data[r]):
        add_rect(s, x0 + c*cell_w, yr, cell_w, cell_h, fill=WHITE, line=MID_GRAY, line_w=0.5)
        add_text(s, x0 + c*cell_w + Inches(0.05), yr, cell_w - Inches(0.1), cell_h,
                 val, size=10, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font="Consolas")

# Caption
add_text(s, Inches(0.5), Inches(5.7), Inches(12.3), Inches(0.4),
         "Same six lifecycle stages — different agent depth by client segment.",
         size=12, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
# Legend
lg_y = Inches(6.3)
add_text(s, Inches(0.5), lg_y, Inches(3), Inches(0.3),
         "READ AS:", size=9, bold=True, color=MID_GRAY)
add_text(s, Inches(1.4), lg_y, Inches(11), Inches(0.3),
         "Rows = client segment   ·   Columns = lifecycle stage   ·   Cells = the agent(s) you invoke",
         size=11, color=DARK_GRAY)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 10 — Risk & mitigations
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Risks & Mitigations", "What we watch for", 10, TOTAL)

risks = [
    ("Hallucination on financial numbers", "Agents cite source-of-truth (FactSet, S&P) for every figure. Audit-xls skill runs on all model outputs before client delivery.", "Mitigated"),
    ("Compliance drift",              "Hard gate at KYC-rules step. Agents stage trades and statements — never auto-execute or auto-send.", "Mitigated"),
    ("Data leakage",                  "MCP connectors use OAuth-scoped per-user credentials. No client PII flows to third-party LLM providers beyond redacted prompts.", "Mitigated"),
    ("Advisor over-reliance",         "Agents draft, advisor decides. Internal training emphasizes critical review of every output.", "Managed"),
    ("Authentication fatigue",        "Per-platform OAuth setup is one-time. SSO via Entra ID for Office add-in.", "Managed"),
    ("Skill drift over time",         "Skills versioned and published via IPFS marketplace. Updates roll out reviewed and dated.", "Managed"),
]
y = Inches(1.75)
for risk, mit, status in risks:
    color = TEAL if status == "Mitigated" else GOLD
    add_rect(s, Inches(0.5), y, Inches(0.2), Inches(0.78), fill=color)
    add_text(s, Inches(0.85), y, Inches(4.5), Inches(0.4),
             risk, size=12, bold=True, color=NAVY)
    add_text(s, Inches(0.85), y + Inches(0.35), Inches(9.8), Inches(0.45),
             mit, size=10, color=DARK_GRAY)
    add_chip(s, Inches(11.6), y + Inches(0.18), Inches(1.2), Inches(0.45),
             status, color, WHITE, 10)
    y += Inches(0.84)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 11 — Adoption roadmap
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s)
add_header(s, "Adoption Roadmap", "30 / 60 / 90 days", 11, TOTAL)

phases = [
    ("First 30 days", "FOUNDATION", TEAL,
     ["Install suite for pilot pod (3-5 advisors)",
      "Connect CRM + custodian feeds",
      "Authenticate FactSet, S&P, Morningstar",
      "Train pilot on core 6 commands"]),
    ("Days 31-60",   "PROVE",      NAVY_LIGHT,
     ["Run /client-review for every Q1 meeting",
      "First quarterly /client-report cycle",
      "Onboard 5 new clients with new flow",
      "Capture before/after time studies"]),
    ("Days 61-90",   "SCALE",      GOLD,
     ["Roll out to full advisor team",
      "Enable Office add-in firmwide",
      "Add /tlh continuous scan",
      "Quarterly business review of impact"]),
]
cw5 = Inches(4.05); gap5 = Inches(0.12); x0 = Inches(0.5); y0 = Inches(1.75)
for i, (title, sub, color, items) in enumerate(phases):
    x = x0 + i * (cw5 + gap5)
    add_rect(s, x, y0, cw5, Inches(0.7), fill=color)
    add_text(s, x + Inches(0.2), y0 + Inches(0.05), cw5 - Inches(0.4), Inches(0.3),
             sub, size=10, bold=True, color=WHITE)
    add_text(s, x + Inches(0.2), y0 + Inches(0.3), cw5 - Inches(0.4), Inches(0.4),
             title, size=18, bold=True, color=WHITE)
    add_rect(s, x, y0 + Inches(0.7), cw5, Inches(4.6), fill=WHITE, line=color, line_w=1.5)
    by = y0 + Inches(0.95)
    for it in items:
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.25), by + Inches(0.12), Inches(0.1), Inches(0.1))
        dot.fill.solid(); dot.fill.fore_color.rgb = color; dot.line.fill.background()
        add_text(s, x + Inches(0.45), by, cw5 - Inches(0.7), Inches(0.8),
                 it, size=12, color=DARK_GRAY)
        by += Inches(0.9)

# Outcome bar
add_rect(s, Inches(0.5), Inches(6.55), Inches(12.3), Inches(0.55), fill=NAVY)
add_text(s, Inches(0.7), Inches(6.55), Inches(12), Inches(0.55),
         "DAY 90 OUTCOME — every advisor running the suite, time-savings documented, ready to extend to alts and IB workflows.",
         size=12, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
add_footer_band(s)

# ─────────────────────────────────────────────────────────────
# Slide 12 — Call to action / Next steps
# ─────────────────────────────────────────────────────────────
s = prs.slides.add_slide(blank); add_bg(s, NAVY)
# Gold left bar
add_rect(s, 0, 0, Inches(0.25), Inches(7.5), fill=GOLD)
add_text(s, Inches(0.7), Inches(0.6), Inches(10), Inches(0.4),
         "NEXT STEPS", size=11, bold=True, color=GOLD)
add_text(s, Inches(0.7), Inches(0.95), Inches(11), Inches(1.3),
         "Pick the pilot pod and start in two weeks.", size=40, bold=True, color=WHITE)

# Three CTAs
ctas = [
    ("1", "Identify pilot pod", "3-5 advisors. Mix of segments (one HNW, one mass-affluent, one biz-owner) to test breadth."),
    ("2", "Stand up connections", "CRM, custodian, FactSet + S&P. Two-week IT effort; OAuth-only, no data migration."),
    ("3", "Run a real onboarding", "Pick one inbound prospect. Walk the 6-phase flow. Capture time studies and advisor feedback."),
]
y = Inches(2.7)
for num, t, desc in ctas:
    add_rect(s, Inches(0.7), y, Inches(0.8), Inches(0.8), fill=GOLD)
    add_text(s, Inches(0.7), y, Inches(0.8), Inches(0.8),
             num, size=32, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, Inches(1.7), y, Inches(11), Inches(0.4),
             t, size=18, bold=True, color=WHITE)
    add_text(s, Inches(1.7), y + Inches(0.4), Inches(11), Inches(0.5),
             desc, size=12, color=GOLD_LIGHT)
    y += Inches(1.1)

# Tagline + contact
add_rect(s, Inches(0.7), Inches(6.4), Inches(12), Inches(0.7), fill=GOLD)
add_text(s, Inches(0.95), Inches(6.4), Inches(11.5), Inches(0.7),
         "Agents draft. Advisors decide. Clients win.",
         size=20, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)

prs.save(OUTPUT)
print(f"WROTE {OUTPUT}")
