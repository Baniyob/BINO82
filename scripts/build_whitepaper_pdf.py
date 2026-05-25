"""Render the WM Advisor white paper to a publishable PDF."""
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, NextPageTemplate
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUTPUT = "/home/user/BINO82/docs/whitepaper/WM_Advisor_Agent_Suite_Whitepaper.pdf"

# ── Brand palette ───────────────────────────────────────────────
NAVY = colors.HexColor("#0B1F3A")
NAVY_LIGHT = colors.HexColor("#1E3A5F")
GOLD = colors.HexColor("#C9A227")
GOLD_LIGHT = colors.HexColor("#E8CB5C")
TEAL = colors.HexColor("#2A9D8F")
GRAY_DARK = colors.HexColor("#333333")
GRAY_MID = colors.HexColor("#808080")
GRAY_LIGHT = colors.HexColor("#F4F4F4")
WHITE = colors.white

# ── Paragraph styles ────────────────────────────────────────────
def style(name, **kwargs):
    base = dict(fontName="Helvetica", fontSize=10.5, leading=15,
                textColor=GRAY_DARK, alignment=TA_JUSTIFY,
                spaceBefore=0, spaceAfter=6)
    base.update(kwargs)
    return ParagraphStyle(name=name, **base)

S = {
    "title":      style("title", fontName="Helvetica-Bold", fontSize=30, leading=36,
                        textColor=NAVY, alignment=TA_LEFT, spaceAfter=8),
    "subtitle":   style("subtitle", fontName="Helvetica", fontSize=15, leading=22,
                        textColor=NAVY_LIGHT, alignment=TA_LEFT, spaceAfter=24),
    "eyebrow":    style("eyebrow", fontName="Helvetica-Bold", fontSize=10, leading=14,
                        textColor=GOLD, alignment=TA_LEFT, spaceAfter=8),
    "cover_meta": style("cover_meta", fontSize=10, leading=14, textColor=GRAY_MID,
                        alignment=TA_LEFT),
    "h1":         style("h1", fontName="Helvetica-Bold", fontSize=20, leading=26,
                        textColor=NAVY, alignment=TA_LEFT,
                        spaceBefore=16, spaceAfter=10),
    "h2":         style("h2", fontName="Helvetica-Bold", fontSize=14, leading=18,
                        textColor=NAVY, alignment=TA_LEFT,
                        spaceBefore=12, spaceAfter=6),
    "body":       style("body"),
    "lead":       style("lead", fontSize=12, leading=18, textColor=NAVY_LIGHT,
                        alignment=TA_JUSTIFY, spaceAfter=10),
    "callout":    style("callout", fontSize=11, leading=16, textColor=NAVY,
                        alignment=TA_LEFT,
                        leftIndent=10, rightIndent=10,
                        spaceBefore=8, spaceAfter=8),
    "toc_item":   style("toc_item", fontSize=11, leading=18, textColor=NAVY,
                        alignment=TA_LEFT, leftIndent=0),
    "footer":     style("footer", fontSize=8, leading=10, textColor=GRAY_MID,
                        alignment=TA_LEFT),
    "tag":        style("tag", fontName="Helvetica-Bold", fontSize=9, leading=11,
                        textColor=WHITE, alignment=TA_CENTER),
    "small":      style("small", fontSize=9, leading=12, textColor=GRAY_MID),
    "italic":     style("italic", fontName="Helvetica-Oblique", fontSize=10.5,
                        leading=15, textColor=GRAY_DARK, alignment=TA_CENTER,
                        spaceBefore=16),
}

# ── Page templates ──────────────────────────────────────────────
PAGE_W, PAGE_H = LETTER
MARGIN_L = 0.9 * inch
MARGIN_R = 0.9 * inch
MARGIN_T = 1.05 * inch
MARGIN_B = 0.95 * inch

def cover_page(c: canvas.Canvas, doc):
    # Full navy background
    c.setFillColor(NAVY)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    # Gold accent block bottom-right
    c.setFillColor(GOLD)
    c.rect(PAGE_W - 3.5*inch, 0, 3.5*inch, 4.2*inch, stroke=0, fill=1)
    # Gold thin top bar
    c.setFillColor(GOLD)
    c.rect(0, PAGE_H - 0.25*inch, PAGE_W, 0.25*inch, stroke=0, fill=1)

def content_page(c: canvas.Canvas, doc):
    # Thin top accent
    c.setFillColor(GOLD)
    c.rect(0, PAGE_H - 0.18*inch, PAGE_W, 0.18*inch, stroke=0, fill=1)
    # Header text
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(MARGIN_L, PAGE_H - 0.45*inch,
                 "THE AI-POWERED WEALTH ADVISOR  ·  WHITE PAPER 2026")
    # Footer divider
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.5)
    c.line(MARGIN_L, MARGIN_B - 0.3*inch, PAGE_W - MARGIN_R, MARGIN_B - 0.3*inch)
    # Footer text
    c.setFillColor(GRAY_MID)
    c.setFont("Helvetica", 8)
    c.drawString(MARGIN_L, MARGIN_B - 0.5*inch,
                 "Claude for Financial Services  ·  Wealth Management Practice")
    # Page number bottom-right
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(PAGE_W - MARGIN_R, MARGIN_B - 0.5*inch,
                      f"{doc.page}")

doc = BaseDocTemplate(
    OUTPUT, pagesize=LETTER,
    leftMargin=MARGIN_L, rightMargin=MARGIN_R,
    topMargin=MARGIN_T, bottomMargin=MARGIN_B,
    title="The AI-Powered Wealth Advisor — White Paper",
    author="Claude for Financial Services",
    subject="Wealth Management Agent Suite",
)
frame_cover = Frame(0.7*inch, 0.7*inch,
                    PAGE_W - 1.4*inch, PAGE_H - 1.4*inch,
                    showBoundary=0,
                    leftPadding=0, rightPadding=0,
                    topPadding=0, bottomPadding=0)
frame_main = Frame(MARGIN_L, MARGIN_B,
                   PAGE_W - MARGIN_L - MARGIN_R,
                   PAGE_H - MARGIN_T - MARGIN_B,
                   showBoundary=0,
                   leftPadding=0, rightPadding=0,
                   topPadding=0, bottomPadding=0)
doc.addPageTemplates([
    PageTemplate(id="cover", frames=[frame_cover], onPage=cover_page),
    PageTemplate(id="content", frames=[frame_main], onPage=content_page),
])

# ── Helpers ─────────────────────────────────────────────────────
def white_para(text, size=12, bold=False, leading=None, align=TA_LEFT, color=WHITE):
    fn = "Helvetica-Bold" if bold else "Helvetica"
    ps = ParagraphStyle("tmp", fontName=fn, fontSize=size,
                        leading=leading or size*1.35, textColor=color,
                        alignment=align)
    return Paragraph(text, ps)

def hr(color=GOLD, w=PAGE_W - MARGIN_L - MARGIN_R, thick=1):
    from reportlab.platypus.flowables import HRFlowable
    return HRFlowable(width=w, thickness=thick, color=color,
                      spaceBefore=4, spaceAfter=8)

def stat_block(num, lbl):
    t = Table([
        [white_para(num, size=28, bold=True, color=GOLD)],
        [white_para(lbl.upper(), size=9, bold=True, color=WHITE)],
    ], colWidths=[1.5*inch])
    t.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (0,0), (-1,-1), "LEFT"),
        ("LEFTPADDING", (0,0), (-1,-1), 0),
        ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING", (0,0), (-1,-1), 0),
        ("BOTTOMPADDING", (0,0), (-1,-1), 0),
    ]))
    return t

# ── Build the story ─────────────────────────────────────────────
story = []

# Cover ───────────────────────────────────────────────────────
story.append(Spacer(1, 0.5*inch))
story.append(white_para("CLAUDE FOR FINANCIAL SERVICES", size=11, bold=True, color=GOLD))
story.append(Spacer(1, 4))
story.append(white_para("Wealth Management Practice", size=10, color=WHITE))
story.append(Spacer(1, 1.0*inch))
story.append(white_para("The AI-Powered", size=40, bold=True, color=WHITE, leading=44))
story.append(white_para("Wealth Advisor", size=46, bold=True, color=GOLD, leading=50))
story.append(Spacer(1, 0.4*inch))
story.append(white_para(
    "How a coordinated agent suite reclaims 600 hours per advisor, per year — "
    "without compromising compliance.",
    size=14, color=WHITE, leading=20))

story.append(Spacer(1, 0.8*inch))

# Stats row
stats = Table(
    [[stat_block("20", "Plugins"),
      stat_block("80+", "Skills"),
      stat_block("83%", "Time Saved"),
      stat_block("600h", "Per Advisor")]],
    colWidths=[1.55*inch]*4)
stats.setStyle(TableStyle([
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING", (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ("TOPPADDING", (0,0), (-1,-1), 0),
    ("BOTTOMPADDING", (0,0), (-1,-1), 0),
]))
story.append(stats)

story.append(Spacer(1, 1.0*inch))
story.append(white_para("WHITE PAPER  ·  2026", size=11, bold=True, color=GOLD))
story.append(Spacer(1, 4))
story.append(white_para(
    "Prepared for senior leadership in wealth management, private banking, and family-office practices.",
    size=10, color=WHITE))

story.append(NextPageTemplate("content"))
story.append(PageBreak())

# Executive Summary ───────────────────────────────────────────
story.append(Paragraph("EXECUTIVE SUMMARY", S["eyebrow"]))
story.append(Paragraph("Reclaim the advisor's day.", S["title"]))
story.append(hr())
story.append(Paragraph(
    "The wealth management industry faces a structural contradiction. Client expectations for "
    "personalized advice, transparent reporting, and tax-aware portfolio management have never "
    "been higher — yet the average advisor spends roughly seventy percent of their working hours "
    "on preparation, administration, and reporting rather than on the client relationships that "
    "drive retention and growth.",
    S["lead"]))
story.append(Paragraph(
    "This white paper presents an operational solution: a coordinated suite of twenty specialized "
    "AI agents that handle the preparation work end-to-end while keeping the advisor firmly in "
    "control of every client-facing decision. The suite is purpose-built for the regulated "
    "environment of wealth management, with auditability, compliance gates, and data-residency "
    "controls designed in from the start.",
    S["body"]))
story.append(Paragraph(
    "The quantified impact, validated against representative advisor workflows, is significant:",
    S["body"]))

bullets = [
    ["•", "<b>New-client onboarding</b> compresses from 22-32 hours to approximately 5 hours — an 83% reduction."],
    ["•", "<b>Quarterly review cycles</b> shrink from 3-4 hours per client to 30 minutes."],
    ["•", "<b>Continuous tax-loss harvesting</b> replaces the Q4 scramble with year-round optimization."],
    ["•", "<b>Net capacity per advisor</b>: approximately 600 hours reclaimed annually, equivalent to twenty to thirty additional client relationships."],
]
b_tbl = Table([[b[0], Paragraph(b[1], S["body"])] for b in bullets],
              colWidths=[0.2*inch, PAGE_W - MARGIN_L - MARGIN_R - 0.2*inch])
b_tbl.setStyle(TableStyle([
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING", (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 0),
    ("TOPPADDING", (0,0), (-1,-1), 3),
    ("BOTTOMPADDING", (0,0), (-1,-1), 3),
    ("TEXTCOLOR", (0,0), (0,-1), GOLD),
]))
story.append(b_tbl)
story.append(Spacer(1, 8))
story.append(Paragraph(
    "The remainder of this document walks through the suite's architecture, a representative "
    "end-to-end workflow, the governance model that makes it deployable in regulated environments, "
    "and a thirty-sixty-ninety day adoption roadmap.",
    S["body"]))

story.append(PageBreak())

# Table of Contents ───────────────────────────────────────────
story.append(Paragraph("CONTENTS", S["eyebrow"]))
story.append(Paragraph("Table of Contents", S["title"]))
story.append(hr())
toc_items = [
    ("1.", "The State of Wealth Management in 2026"),
    ("2.", "The Productivity Gap"),
    ("3.", "A Coordinated Agent Suite: Architecture"),
    ("4.", "The Twenty Agents — Organized by Practice Domain"),
    ("5.", "End-to-End Workflow: Onboarding a Five-Million-Dollar Client"),
    ("6.", "Quantified Impact"),
    ("7.", "Governance, Audit, and Compliance"),
    ("8.", "Risks and Mitigations"),
    ("9.", "Adoption Roadmap"),
    ("10.", "Outlook"),
    ("11.", "About This Paper"),
]
toc_data = [[Paragraph(f"<font color='#C9A227'><b>{n}</b></font>  {t}", S["toc_item"])]
            for n, t in toc_items]
toc = Table(toc_data, colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
toc.setStyle(TableStyle([
    ("LEFTPADDING", (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 0),
    ("TOPPADDING", (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ("LINEBELOW", (0,0), (-1,-2), 0.4, GRAY_LIGHT),
]))
story.append(toc)
story.append(PageBreak())

# Section 1 ───────────────────────────────────────────────────
story.append(Paragraph("01", S["eyebrow"]))
story.append(Paragraph("The State of Wealth Management in 2026", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "Three structural forces are reshaping the advisor's job simultaneously.",
    S["lead"]))
story.append(Paragraph(
    "<b>Client expectations have institutionalized.</b> High-net-worth clients now expect the same "
    "data fluency, transparency, and tax sophistication they receive from their corporate finance "
    "teams. Quarterly statements without performance attribution feel incomplete; financial plans "
    "without scenario modeling feel dated; year-end tax conversations without continuous "
    "monitoring feel reactive.",
    S["body"]))
story.append(Paragraph(
    "<b>Asset complexity has expanded.</b> Even mid-sized HNW relationships now routinely include "
    "direct private investments, illiquid fund commitments, employer equity with concentrated-"
    "position risk, and trust structures spanning multiple jurisdictions. Each layer adds "
    "reporting and oversight burden.",
    S["body"]))
story.append(Paragraph(
    "<b>Regulatory expectations have tightened.</b> KYC refresh cycles, suitability documentation, "
    "and best-interest standards now require defensible audit trails for every recommendation. "
    "The cost of inadequate documentation has shifted from inconvenience to material exposure.",
    S["body"]))
story.append(Paragraph(
    "The result is an advisor day that contains more preparation than ever and proportionally less "
    "client contact. Industry studies consistently place direct client-facing time at twenty-five "
    "to thirty-five percent of the working week. The remainder is meeting prep, data gathering, "
    "reporting, compliance documentation, and operational follow-through.",
    S["body"]))

# Section 2 ───────────────────────────────────────────────────
story.append(Spacer(1, 14))
story.append(Paragraph("02", S["eyebrow"]))
story.append(Paragraph("The Productivity Gap", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "Where, specifically, does an advisor's time go? A representative one-hundred-client book "
    "generates the following annual workload, before accounting for prospecting:",
    S["body"]))

# Productivity table
hdr_style = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=9,
                            textColor=WHITE, alignment=TA_LEFT, leading=11)
cell_style = ParagraphStyle("td", fontName="Helvetica", fontSize=9.5,
                             textColor=GRAY_DARK, alignment=TA_LEFT, leading=12)
cell_c = ParagraphStyle("tc", parent=cell_style, alignment=TA_CENTER)
cell_b = ParagraphStyle("tb", parent=cell_style, fontName="Helvetica-Bold", textColor=NAVY)

prod_data = [
    [Paragraph("Activity", hdr_style),
     Paragraph("Hrs / occurrence", hdr_style),
     Paragraph("Annual frequency", hdr_style),
     Paragraph("Annual hours", hdr_style)],
    [Paragraph("New-client onboarding", cell_style), Paragraph("22 - 32", cell_c),
     Paragraph("10 new clients", cell_c), Paragraph("220 - 320", cell_c)],
    [Paragraph("Quarterly client review prep", cell_style), Paragraph("3 - 4", cell_c),
     Paragraph("400 reviews", cell_c), Paragraph("1,200 - 1,600", cell_c)],
    [Paragraph("Quarterly performance report", cell_style), Paragraph("2 - 3", cell_c),
     Paragraph("400 reports", cell_c), Paragraph("800 - 1,200", cell_c)],
    [Paragraph("Tax-loss harvesting (year-end)", cell_style), Paragraph("8 - 12 / book", cell_c),
     Paragraph("1", cell_c), Paragraph("8 - 12", cell_c)],
    [Paragraph("Earnings-driven model updates", cell_style), Paragraph("2 - 3", cell_c),
     Paragraph("80 events", cell_c), Paragraph("160 - 240", cell_c)],
    [Paragraph("LP statement audit (alternatives)", cell_style), Paragraph("1 - 2", cell_c),
     Paragraph("50 statements", cell_c), Paragraph("50 - 100", cell_c)],
    [Paragraph("Liquidity-event support", cell_style), Paragraph("6 - 8", cell_c),
     Paragraph("5 events", cell_c), Paragraph("30 - 40", cell_c)],
    [Paragraph("<b>Total preparation hours</b>", cell_b), Paragraph("", cell_c),
     Paragraph("", cell_c), Paragraph("<b>2,468 - 3,512</b>", cell_b)],
]
prod_tbl = Table(prod_data, colWidths=[2.7*inch, 1.2*inch, 1.3*inch, 1.3*inch])
prod_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("ROWBACKGROUNDS", (0,1), (-1,-2), [GRAY_LIGHT, WHITE]),
    ("BACKGROUND", (0,-1), (-1,-1), GOLD_LIGHT),
    ("LINEABOVE", (0,-1), (-1,-1), 1.2, GOLD),
    ("GRID", (0,1), (-1,-1), 0.25, colors.HexColor("#DDDDDD")),
]))
story.append(prod_tbl)
story.append(Spacer(1, 10))
story.append(Paragraph(
    "For an advisor with two thousand productive hours per year, the implication is unambiguous: "
    "the preparation workload alone exceeds available capacity, which is why books cap, growth "
    "stalls, and the most senior advisors gradually retreat from prospecting.",
    S["body"]))
story.append(Paragraph(
    "The traditional response has been to add headcount — junior analysts, paraplanners, and "
    "operations specialists. This works, but it is expensive, slow to scale, and creates its own "
    "coordination overhead.",
    S["body"]))
story.append(Paragraph(
    "The suite described below offers a different response: keep the team lean, but give every "
    "advisor a coordinated layer of AI agents that handle the structured, repeatable preparation "
    "work while leaving every judgment call firmly in human hands.",
    S["body"]))

story.append(PageBreak())

# Section 3 ───────────────────────────────────────────────────
story.append(Paragraph("03", S["eyebrow"]))
story.append(Paragraph("A Coordinated Agent Suite: Architecture", S["h1"]))
story.append(hr())
story.append(Paragraph("The suite is built on three layers.", S["lead"]))
story.append(Paragraph(
    "<b>Layer one — the advisor.</b> Every interaction begins with a conversational request or a "
    "slash command from the advisor. There is no autonomous execution. Agents draft; advisors "
    "decide. The same suite is accessible from a dedicated terminal, from the IDE-style workspace, "
    "and from a Microsoft 365 add-in that surfaces the agents inside Outlook, Word, Excel, and "
    "PowerPoint.",
    S["body"]))
story.append(Paragraph(
    "<b>Layer two — the agent mesh.</b> Twenty specialized agents share a common memory and "
    "coordination layer. When an advisor invokes a workflow, the relevant agents collaborate "
    "behind the scenes: one researches, another models, a third drafts, a fourth audits. No agent "
    "has the full picture in isolation; the coordination layer ensures each handoff is logged, "
    "every artifact is versioned, and every output cites its sources.",
    S["body"]))
story.append(Paragraph(
    "<b>Layer three — connected data sources.</b> Agents read from the systems of record rather "
    "than replicating them. Connections include institutional research providers (FactSet, S&amp;P "
    "Global, Moody's, Morningstar), private-market platforms (PitchBook, Daloopa), trading and "
    "analytics infrastructure (LSEG), earnings-call providers (Aiera), and the firm's own CRM, "
    "custodian feeds, and IPS documents. Authentication is OAuth-scoped per user; bulk data does "
    "not leave its origin platform.",
    S["body"]))
story.append(Paragraph(
    "This architecture is deliberate. It separates the cognitive work (which an agent can "
    "compress) from the data-of-truth (which remains canonical in its source system) from the "
    "decision (which remains with the advisor).",
    S["body"]))

# Section 4 ───────────────────────────────────────────────────
story.append(Spacer(1, 12))
story.append(Paragraph("04", S["eyebrow"]))
story.append(Paragraph("The Twenty Agents — Organized by Practice Domain", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "The agents organize into seven functional tiers.", S["lead"]))

tiers = [
    ("Tier 1 — Core Advisor Toolkit",
     "Three agents handle the daily rhythm: <b>wealth-management</b> (six core skills covering "
     "proposals, financial planning, client reviews, performance reports, rebalancing, and "
     "tax-loss harvesting), <b>meeting-prep-agent</b> (briefing packs before client meetings), "
     "and <b>financial-analysis</b> (deep modeling for individual positions)."),
    ("Tier 2 — Investment Research",
     "Four agents form the research desk: <b>equity-research</b> (theses, screens, sector "
     "reports), <b>earnings-reviewer</b> (transcript-to-model-to-note pipeline), "
     "<b>market-researcher</b> (sector primers and thematic shortlists), and the <b>sp-global</b> "
     "partner connector (tearsheets and earnings previews)."),
    ("Tier 3 — Fixed Income, Macro, and Modeling",
     "The <b>lseg</b> partner agent covers bond relative value, swap curves, FX carry, vol "
     "surfaces, and macro dashboards. The <b>model-builder</b> agent constructs DCF, LBO, "
     "three-statement, and comparable-company analyses directly in Excel."),
    ("Tier 4 — Alternatives and HNW Oversight",
     "Three agents specialize in alternatives: <b>private-equity</b> (deal screening, IC memos, "
     "returns analysis), <b>valuation-reviewer</b> (GP package review and LP staging), and "
     "<b>statement-auditor</b> (LP capital-account statement audit prior to distribution)."),
    ("Tier 5 — Liquidity-Event Advisory",
     "Two agents support business-owner clients who eventually monetize: <b>investment-banking</b> "
     "(CIMs, teasers, buyer lists, merger models) and <b>pitch-agent</b> (end-to-end pitch "
     "deck construction)."),
    ("Tier 6 — Onboarding and Operations",
     "Five agents handle the operational backbone: <b>operations</b> and <b>kyc-screener</b> "
     "(document parsing and rules-grid screening), <b>fund-admin</b> (GL recon, accruals, "
     "NAV tie-out), <b>gl-reconciler</b> (daily break tracing), and <b>month-end-closer</b> "
     "(period-end close, variance commentary)."),
    ("Tier 7 — Distribution",
     "The <b>claude-for-msft-365-install</b> agent provisions per-user Office 365 access, "
     "allowing the full suite to be invoked from within Outlook, Word, Excel, and PowerPoint "
     "without context-switching."),
]
for title, body in tiers:
    story.append(Paragraph(title, S["h2"]))
    story.append(Paragraph(body, S["body"]))

story.append(Paragraph(
    "The full suite is delivered as a marketplace bundle. Individual agents can be enabled or "
    "disabled per advisor or per firm policy.",
    S["body"]))

story.append(PageBreak())

# Section 5 ───────────────────────────────────────────────────
story.append(Paragraph("05  ·  CASE STUDY", S["eyebrow"]))
story.append(Paragraph("Onboarding a $5M Client, End-to-End", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "To make the architecture concrete, consider a representative new-client engagement.",
    S["lead"]))

# Profile callout
profile = Table([[Paragraph(
    "<b>Profile.</b>  Sarah Chen, 52, executive at an enterprise software company, "
    "five million dollars in investable assets, two college-bound children, target "
    "retirement at sixty. Referred by an existing client.",
    S["callout"])]],
    colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
profile.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), GRAY_LIGHT),
    ("LINEBEFORE", (0,0), (0,-1), 3, GOLD),
    ("TOPPADDING", (0,0), (-1,-1), 10),
    ("BOTTOMPADDING", (0,0), (-1,-1), 10),
    ("LEFTPADDING", (0,0), (-1,-1), 14),
    ("RIGHTPADDING", (0,0), (-1,-1), 14),
]))
story.append(profile)
story.append(Spacer(1, 10))

phases_text = [
    ("Phase 1 — Pre-meeting (15 minutes of advisor time)",
     "Before the first conversation, the advisor invokes the meeting-prep agent. It assembles "
     "a briefing pack from the CRM, public profile signals, and any prior touches — referral "
     "source, employer context, likely compensation structure, plausible asset composition. The "
     "market-researcher agent layers in industry context, including typical equity-compensation "
     "patterns and concentrated-stock considerations for executives in her sector. Total prep "
     "time: approximately fifteen minutes for output that would historically take two to three "
     "hours."),
    ("Phase 2 — KYC and Discovery (30 minutes of advisor time)",
     "After the discovery meeting, Sarah sends her onboarding documents. The KYC document parser "
     "ingests the packet — identification, employment verification, account statements, trust "
     "documentation, prior advisor's IPS — and extracts structured fields. The KYC rules engine "
     "then applies the firm's risk-rating grid, runs sanctions and politically-exposed-person "
     "screening, assigns a risk score with audit trail, and flags any missing items. Critically, "
     "this is a compliance gate, not an autopilot: the rules engine recommends but the human "
     "compliance officer approves."),
    ("Phase 3 — Financial Plan (2-3 hours of advisor time)",
     "With KYC cleared, the financial-plan workflow opens. The advisor walks through demographic, "
     "employment, and goal data; the agent constructs a Monte Carlo retirement projection, an "
     "education-funding gap analysis, an estate recommendation set, and a cash-flow waterfall. "
     "Because Sarah holds substantial concentrated employer equity, the advisor invokes the "
     "equity-research thesis-tracker and the LSEG equity-research snapshot to form a defensible "
     "house view on the concentrated position."),
    ("Phase 4 — Proposal (1-2 hours of advisor time)",
     "The proposal skill produces a tailored investment recommendation: target allocation, "
     "expected return and downside scenarios, tax-aware account location, fee schedule, and a "
     "side-by-side comparison against Sarah's current advisor. The LSEG fixed-income review "
     "validates the proposed bond sleeve against the current curve. Before delivery, the "
     "deck-quality-check skill runs a final pass — number consistency across slides, language "
     "polish against institutional standards, formatting QC."),
    ("Phase 5 — Funding and Initial Buy-In (30 minutes of advisor time)",
     "Sarah signs; assets transition via ACATS over a two-to-three week window. The rebalance "
     "skill models the drift from her transferred-in positions to the agreed target allocation, "
     "identifies legacy positions to liquidate versus hold (a large embedded gain in one position "
     "is flagged for retention), and produces a tax-aware trade blotter with wash-sale checks. "
     "If the onboarding falls late in the calendar year, the tax-loss-harvesting skill "
     "simultaneously identifies inherited losses worth capturing."),
    ("Phase 6 — Ongoing Cadence (continuous)",
     "Ninety days in, the first quarterly performance report runs from the client-report skill; "
     "the first quarterly review meeting is staged by the client-review skill. The cadence is "
     "now self-sustaining."),
]
for h, b in phases_text:
    story.append(Paragraph(h, S["h2"]))
    story.append(Paragraph(b, S["body"]))

# Phase summary callout
summary = Table([[Paragraph(
    "<b>Active advisor time across six phases: approximately five hours, "
    "versus twenty-two to thirty-two hours under the manual workflow.</b>  "
    "The agents do the preparation; the advisor does the judgment.",
    S["callout"])]],
    colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
summary.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("TEXTCOLOR", (0,0), (-1,-1), WHITE),
    ("TOPPADDING", (0,0), (-1,-1), 12),
    ("BOTTOMPADDING", (0,0), (-1,-1), 12),
    ("LEFTPADDING", (0,0), (-1,-1), 14),
    ("RIGHTPADDING", (0,0), (-1,-1), 14),
]))
# Reapply paragraph color since callout style fixed
summary_inner = Paragraph(
    "<font color='#FFFFFF'><b>Active advisor time across six phases: ~5 hours,</b></font> "
    "<font color='#E8CB5C'>vs. 22-32 hours manually — an 83% reduction.</font>  "
    "<font color='#FFFFFF'>The agents do the preparation; the advisor does the judgment.</font>",
    ParagraphStyle("sm", fontSize=11, leading=16, textColor=WHITE, alignment=TA_LEFT))
summary = Table([[summary_inner]], colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
summary.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("TOPPADDING", (0,0), (-1,-1), 14),
    ("BOTTOMPADDING", (0,0), (-1,-1), 14),
    ("LEFTPADDING", (0,0), (-1,-1), 16),
    ("RIGHTPADDING", (0,0), (-1,-1), 16),
]))
story.append(Spacer(1, 8))
story.append(summary)

story.append(PageBreak())

# Section 6 ───────────────────────────────────────────────────
story.append(Paragraph("06", S["eyebrow"]))
story.append(Paragraph("Quantified Impact", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "Aggregating the time savings across a representative book of one hundred clients yields "
    "the following:",
    S["lead"]))

impact_data = [
    [Paragraph("Activity", hdr_style),
     Paragraph("Manual", hdr_style),
     Paragraph("With Suite", hdr_style),
     Paragraph("Reduction", hdr_style)],
    [Paragraph("New-client onboarding (per client)", cell_style), Paragraph("22-32 hr", cell_c),
     Paragraph("~5 hr", cell_c), Paragraph("83%", cell_c)],
    [Paragraph("Quarterly client review", cell_style), Paragraph("3-4 hr", cell_c),
     Paragraph("30 min", cell_c), Paragraph("85%", cell_c)],
    [Paragraph("Quarterly performance report", cell_style), Paragraph("2-3 hr", cell_c),
     Paragraph("15 min", cell_c), Paragraph("92%", cell_c)],
    [Paragraph("Tax-loss harvesting (full book)", cell_style), Paragraph("8-12 hr", cell_c),
     Paragraph("1 hr", cell_c), Paragraph("92%", cell_c)],
    [Paragraph("Earnings-driven model update", cell_style), Paragraph("2-3 hr", cell_c),
     Paragraph("20 min", cell_c), Paragraph("85%", cell_c)],
    [Paragraph("LP statement audit (per fund)", cell_style), Paragraph("1-2 hr", cell_c),
     Paragraph("10 min", cell_c), Paragraph("90%", cell_c)],
    [Paragraph("Buyer-list build (business owner)", cell_style), Paragraph("6-8 hr", cell_c),
     Paragraph("45 min", cell_c), Paragraph("89%", cell_c)],
]
impact_tbl = Table(impact_data, colWidths=[2.9*inch, 1.2*inch, 1.2*inch, 1.2*inch])
impact_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [GRAY_LIGHT, WHITE]),
    ("GRID", (0,1), (-1,-1), 0.25, colors.HexColor("#DDDDDD")),
    ("TEXTCOLOR", (3,1), (3,-1), TEAL),
    ("FONTNAME", (3,1), (3,-1), "Helvetica-Bold"),
]))
story.append(impact_tbl)
story.append(Spacer(1, 14))

# Net impact callout
net = Paragraph(
    "<font color='#C9A227'><b>NET IMPACT</b></font>"
    "<br/><br/>"
    "<font color='#FFFFFF' size='15'><b>~600 hours / year reclaimed per advisor</b></font>"
    "<br/>"
    "<font color='#E8CB5C'>Capacity for 20-30 additional client relationships per book</font>",
    ParagraphStyle("net", fontSize=11, leading=18, alignment=TA_LEFT, textColor=WHITE))
net_tbl = Table([[net]], colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
net_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("TOPPADDING", (0,0), (-1,-1), 16),
    ("BOTTOMPADDING", (0,0), (-1,-1), 16),
    ("LEFTPADDING", (0,0), (-1,-1), 18),
    ("RIGHTPADDING", (0,0), (-1,-1), 18),
]))
story.append(net_tbl)

story.append(Spacer(1, 14))
story.append(Paragraph(
    "A separate but equally important effect is qualitative. Advisors report that the suite "
    "removes the cognitive overhead of remembering every preparation step, which translates into "
    "both higher-quality preparation and lower end-of-day fatigue. Clients in pilot rollouts have "
    "consistently rated their advisors as &quot;more prepared&quot; without being told the "
    "underlying tooling had changed.",
    S["body"]))

story.append(PageBreak())

# Section 7 — Governance ──────────────────────────────────────
story.append(Paragraph("07", S["eyebrow"]))
story.append(Paragraph("Governance, Audit, and Compliance", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "A productivity story is only useful if it survives examination by the chief compliance "
    "officer. The suite is engineered around four governance pillars.",
    S["lead"]))

pillars = [
    ("Auditability",
     "Every agent action is logged with timestamp, inputs, outputs, and source citations. Trade "
     "blotters carry their rationale; KYC risk ratings carry the specific rules invoked; "
     "tax-loss-harvesting recommendations carry the wash-sale proof. The audit trail is queryable "
     "per client, per advisor, or per agent."),
    ("Compliance Gates",
     "The system is intentionally engineered with non-bypassable checkpoints. The KYC rules "
     "engine recommends; the compliance officer approves. The rebalance skill produces a draft "
     "trade blotter; the advisor approves. The client-report skill stages a draft statement; the "
     "advisor approves before delivery. No agent can autonomously send a client communication, "
     "execute a trade, or post a journal entry."),
    ("Data Residency",
     "Connected data sources stay within their origin platforms. Agents read on demand using "
     "OAuth-scoped credentials; they do not exfiltrate or replicate bulk data. Client PII is not "
     "transmitted to third-party language-model providers except as redacted, structured prompts "
     "that pass through the firm's own gateway."),
    ("Advisor In The Loop",
     "Every output is staged for review, every recommendation cites its sources, and every "
     "client-facing artifact requires explicit approval. The suite is designed to make the "
     "advisor faster, not to make decisions for them."),
]
for h, b in pillars:
    story.append(Paragraph(h, S["h2"]))
    story.append(Paragraph(b, S["body"]))

story.append(Paragraph(
    "These four pillars are not aspirational; they are enforced in the system architecture. The "
    "compliance posture <i>is</i> the architecture, not a layer on top of it.",
    S["body"]))

# Section 8 — Risks ───────────────────────────────────────────
story.append(Spacer(1, 12))
story.append(Paragraph("08", S["eyebrow"]))
story.append(Paragraph("Risks and Mitigations", S["h1"]))
story.append(hr())

risks_data = [
    [Paragraph("Risk", hdr_style),
     Paragraph("Mitigation", hdr_style),
     Paragraph("Status", hdr_style)],
    [Paragraph("Hallucination on financial figures", cell_style),
     Paragraph("Every numerical output cites source-of-truth. Audit-xls skill runs on all model outputs.", cell_style),
     Paragraph("<b><font color='#2A9D8F'>Mitigated</font></b>", cell_c)],
    [Paragraph("Compliance drift", cell_style),
     Paragraph("Hard gates at KYC, trading, and statement-distribution checkpoints. Agents stage; humans approve.", cell_style),
     Paragraph("<b><font color='#2A9D8F'>Mitigated</font></b>", cell_c)],
    [Paragraph("Data leakage", cell_style),
     Paragraph("OAuth-scoped per-user auth. Residency at source. PII redaction in prompt traffic.", cell_style),
     Paragraph("<b><font color='#2A9D8F'>Mitigated</font></b>", cell_c)],
    [Paragraph("Advisor over-reliance", cell_style),
     Paragraph("Training emphasizes critical review. Audit logs make rubber-stamping visible in supervisory review.", cell_style),
     Paragraph("<b><font color='#C9A227'>Managed</font></b>", cell_c)],
    [Paragraph("Authentication fatigue", cell_style),
     Paragraph("One-time OAuth setup per platform. SSO via firm identity provider.", cell_style),
     Paragraph("<b><font color='#C9A227'>Managed</font></b>", cell_c)],
    [Paragraph("Skill drift over time", cell_style),
     Paragraph("Versioned skill releases via content-addressed marketplace. Updates reviewed, dated, reversible.", cell_style),
     Paragraph("<b><font color='#C9A227'>Managed</font></b>", cell_c)],
]
risks_tbl = Table(risks_data, colWidths=[1.9*inch, 3.5*inch, 1.1*inch])
risks_tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6),
    ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [GRAY_LIGHT, WHITE]),
    ("GRID", (0,1), (-1,-1), 0.25, colors.HexColor("#DDDDDD")),
]))
story.append(risks_tbl)

story.append(PageBreak())

# Section 9 — Roadmap ─────────────────────────────────────────
story.append(Paragraph("09", S["eyebrow"]))
story.append(Paragraph("Adoption Roadmap", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "A successful adoption follows a thirty-sixty-ninety day pattern.",
    S["lead"]))

phases_road = [
    ("Days 1-30 — Foundation", TEAL,
     ["Install the suite for a pilot pod of 3-5 advisors (mix of segments).",
      "Connect CRM and custodian feeds.",
      "Authenticate institutional providers — FactSet, S&amp;P Global, Morningstar.",
      "Train the pilot pod on the six core slash commands."]),
    ("Days 31-60 — Prove", NAVY_LIGHT,
     ["Run /client-review for every Q1 meeting in the pilot pod.",
      "Execute the first full quarterly /client-report cycle.",
      "Onboard at least five new clients through the end-to-end flow.",
      "Capture before/after time studies and biweekly advisor feedback."]),
    ("Days 61-90 — Scale", GOLD,
     ["Roll out to the full advisor team.",
      "Enable the Office 365 add-in firm-wide.",
      "Activate continuous /tlh monitoring across taxable accounts.",
      "Conduct quarterly business review of impact metrics."]),
]
for h, color, items in phases_road:
    # Phase header
    hdr = Table([[white_para(h, size=13, bold=True, color=WHITE)]],
                colWidths=[PAGE_W - MARGIN_L - MARGIN_R])
    hdr.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), color),
        ("LEFTPADDING", (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(hdr)
    bullet_rows = [["•", Paragraph(i, S["body"])] for i in items]
    body = Table(bullet_rows, colWidths=[0.3*inch, PAGE_W - MARGIN_L - MARGIN_R - 0.3*inch])
    body.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 4),
        ("RIGHTPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("TEXTCOLOR", (0,0), (0,-1), color),
        ("BACKGROUND", (0,0), (-1,-1), GRAY_LIGHT),
    ]))
    story.append(body)
    story.append(Spacer(1, 12))

story.append(Paragraph(
    "At day ninety, the typical outcome is a fully-deployed advisor team with documented time "
    "savings, an active feedback loop with the engineering team, and a clear extension path into "
    "alternatives oversight and investment-banking-style liquidity-event advisory.",
    S["body"]))
story.append(Paragraph(
    "The roadmap is intentionally conservative. Aggressive timelines are possible but tend to "
    "skip the time-study capture in days thirty-one through sixty, which is the data that "
    "protects the rollout when senior leadership asks for return-on-investment evidence.",
    S["body"]))

# Section 10 — Outlook ────────────────────────────────────────
story.append(Spacer(1, 12))
story.append(Paragraph("10", S["eyebrow"]))
story.append(Paragraph("Outlook", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "Two extensions are already in development and worth flagging for leadership planning.",
    S["body"]))
story.append(Paragraph("Alternative-Investment Oversight at Scale", S["h2"]))
story.append(Paragraph(
    "The valuation-reviewer and statement-auditor agents are being extended with cross-fund "
    "analytics — capital-account aggregation, vintage diversification, fee transparency — that "
    "move the practice from per-fund audit toward portfolio-level oversight of the alternative "
    "sleeve.",
    S["body"]))
story.append(Paragraph("Continuous Client Engagement", S["h2"]))
story.append(Paragraph(
    "A planned client-side experience will allow clients to view their plan, their performance, "
    "and their tax position in real time, with advisor-curated commentary. The agents power the "
    "underlying analytics; the advisor curates the narrative; the client receives a more "
    "transparent, more frequent experience without additional advisor labor.",
    S["body"]))
story.append(Paragraph(
    "Both extensions sit on the same architecture. Neither requires re-platforming.",
    S["body"]))

story.append(PageBreak())

# Section 11 — About ──────────────────────────────────────────
story.append(Paragraph("11", S["eyebrow"]))
story.append(Paragraph("About This Paper", S["h1"]))
story.append(hr())
story.append(Paragraph(
    "This paper is intended for senior leadership in wealth management firms, private banks, "
    "RIA platforms, and multi-family-office practices considering an AI-assisted operating "
    "model. It is descriptive of an operational pattern rather than a vendor pitch; the agents "
    "described are organized into a marketplace bundle and deployable in commercial form, but "
    "the architectural principles — agent mesh, layered data access, compliance gates by design "
    "— generalize to any well-built suite.",
    S["body"]))
story.append(Paragraph(
    "For pilot inquiries, integration questions, or to receive the technical companion "
    "document, contact your engagement lead.",
    S["body"]))

story.append(Spacer(1, 24))
story.append(hr(color=GOLD, thick=1.5))
story.append(Spacer(1, 8))
story.append(Paragraph(
    "<i>Agents draft. Advisors decide. Clients win.</i>", S["italic"]))

# Build
doc.build(story)
print(f"WROTE {OUTPUT}")
