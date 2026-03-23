#!/usr/bin/env python3
"""
Creates dummy project materials for OCM Advisor testing.

Scenario: Cloud ERP Migration (Level 3 — Significant Change)
- Legacy on-premise finance system replaced with cloud ERP (Dynamics 365)
- Affects Finance, Procurement, HR and IT departments (~180 users)
- 8-month programme, go-live Q3 2026
"""

from pathlib import Path
from docx import Document
from docx.shared import Pt
import pandas as pd

OUT = Path(__file__).parent / "dummy_data"
OUT.mkdir(exist_ok=True)


# ── 1. Project Brief (DOCX) ───────────────────────────────────────────────────

def make_project_brief():
    doc = Document()

    doc.add_heading("Project Brief: ERP Migration to Dynamics 365", 0)

    doc.add_heading("1. Project Overview", 1)
    doc.add_paragraph(
        "Meridian Services Ltd is replacing its ageing on-premise finance system (SAP R/2, "
        "implemented in 2004) with Microsoft Dynamics 365 Finance & Operations. The current system "
        "is end-of-life, no longer supported by the vendor, and unable to meet new regulatory "
        "reporting requirements coming into force in January 2027. The project will also replace "
        "the current manual procurement and purchase order process with integrated digital workflows."
    )

    doc.add_heading("2. Objectives", 1)
    for obj in [
        "Decommission SAP R/2 by 31 October 2026 ahead of vendor end-of-life",
        "Implement Dynamics 365 Finance & Operations across Finance, Procurement and HR payroll",
        "Achieve compliance with new HMRC digital reporting requirements by January 2027",
        "Reduce month-end close time from 12 days to 5 days",
        "Eliminate manual purchase order process (currently 100% paper-based)",
        "Enable real-time financial dashboards for senior leadership",
    ]:
        doc.add_paragraph(obj, style="List Bullet")

    doc.add_heading("3. Scope", 1)
    doc.add_paragraph("In scope:")
    for item in [
        "Finance department: General ledger, accounts payable, accounts receivable, fixed assets",
        "Procurement: Purchase orders, supplier management, contracts",
        "HR: Payroll integration with Dynamics 365 HR module",
        "IT: Infrastructure migration to Azure cloud, decommission on-premise servers",
        "Reporting: Migration of 47 existing finance reports to Power BI",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.add_paragraph("Out of scope:")
    for item in [
        "CRM system (separate programme)",
        "Operational systems in regional offices",
        "Legacy data archiving beyond 7-year legal minimum",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.add_heading("4. Affected Departments & User Numbers", 1)
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    hdr[0].text = "Department"
    hdr[1].text = "Users Affected"
    hdr[2].text = "Change Level"
    hdr[3].text = "Key Impact"

    rows = [
        ("Finance", "45", "High", "Entire new system — all daily workflows change"),
        ("Procurement", "28", "High", "Paper PO process replaced with digital workflow"),
        ("HR", "12", "Medium", "Payroll integration changes; new approval workflow"),
        ("IT", "8", "High", "Infrastructure migration; support model changes"),
        ("Senior Leadership", "15", "Low", "New dashboards; approval processes"),
        ("Regional Managers", "72", "Low-Medium", "New expense and budget approval process"),
    ]
    for dept, users, level, impact in rows:
        row = table.add_row().cells
        row[0].text = dept
        row[1].text = users
        row[2].text = level
        row[3].text = impact

    doc.add_heading("5. Timeline", 1)
    for phase in [
        "Phase 1 — Discovery & Design (Jan–Mar 2026): Requirements, process mapping, system configuration",
        "Phase 2 — Build & Test (Apr–Jun 2026): Development, UAT, training design",
        "Phase 3 — Go-Live Preparation (Jul–Aug 2026): Parallel running, cutover planning, user training",
        "Phase 4 — Go-Live & Stabilisation (Sep–Oct 2026): Cutover, hypercare, SAP decommission",
    ]:
        doc.add_paragraph(phase, style="List Bullet")

    doc.add_heading("6. Known Risks & Concerns", 1)
    for risk in [
        "Finance team resistant — previous ERP project in 2019 failed and was cancelled mid-implementation",
        "Procurement Manager (David Lowe) has publicly stated the paper PO process 'works fine'",
        "Training capacity is limited — Finance team cannot be taken offline during month-end",
        "IT team is understaffed — 2 of 8 roles currently vacant",
        "No dedicated change manager has been appointed to the project",
        "Regional managers are geographically dispersed across 6 UK locations",
    ]:
        doc.add_paragraph(risk, style="List Bullet")

    doc.add_heading("7. Project Governance", 1)
    doc.add_paragraph(
        "Project Sponsor: Sarah Chen, CFO\n"
        "Project Manager: James Whitfield, IT\n"
        "Steering Group: CFO, COO, HR Director, IT Director\n"
        "Project Board meetings: Monthly\n"
        "Budget: £1.2M approved"
    )

    path = OUT / "project_brief.docx"
    doc.save(path)
    print(f"  Created: {path.name}")


# ── 2. Stakeholder List (CSV) ─────────────────────────────────────────────────

def make_stakeholder_csv():
    data = {
        "Name": [
            "Sarah Chen", "James Whitfield", "David Lowe", "Karen Patel",
            "Mark Osei", "Linda Barker", "Tom Hughes", "Regional Manager Group",
            "Finance Team", "Procurement Team", "HR Team", "IT Team",
        ],
        "Role": [
            "CFO / Project Sponsor", "Project Manager (IT)", "Procurement Manager",
            "Head of Finance", "HR Director", "IT Director", "Finance Systems Lead",
            "6 regional managers", "45 finance staff", "28 procurement staff",
            "12 HR staff", "8 IT staff",
        ],
        "Department": [
            "Finance", "IT", "Procurement", "Finance", "HR", "IT", "Finance",
            "Operations", "Finance", "Procurement", "HR", "IT",
        ],
        "Influence": [
            "High", "High", "High", "High", "Medium", "High", "Medium",
            "Medium", "Low", "Low", "Low", "Medium",
        ],
        "Interest": [
            "High", "High", "High", "High", "Medium", "Medium", "High",
            "Medium", "High", "High", "Medium", "High",
        ],
        "Known_Sentiment": [
            "Supportive — driving the project",
            "Supportive — project lead",
            "Resistant — prefers current process",
            "Cautious — worried about disruption to team",
            "Neutral — supportive but limited bandwidth",
            "Supportive but concerned about IT capacity",
            "Enthusiastic — wants modernisation",
            "Unaware — not yet engaged",
            "Anxious — previous failed ERP project",
            "Mixed — aware but uncertain",
            "Neutral",
            "Supportive but stretched",
        ],
        "CPIG": [
            "Governance", "Provider", "Provider", "Provider",
            "Provider", "Provider", "Provider",
            "Customer", "Customer", "Customer", "Customer", "Provider",
        ],
    }
    df = pd.DataFrame(data)
    path = OUT / "stakeholders.csv"
    df.to_csv(path, index=False)
    print(f"  Created: {path.name}")


# ── 3. Slide deck summary (plain text simulating PPTX export) ─────────────────

def make_slide_notes():
    content = """ERP MIGRATION — EXECUTIVE BRIEFING SLIDES
Meridian Services Ltd — Programme Update December 2025

SLIDE 1: WHY ARE WE DOING THIS?
- SAP R/2 reaches end-of-life December 2026 — no security patches after this date
- Cannot meet HMRC Making Tax Digital (MTD) Phase 2 requirements
- Month-end close takes 12 days — industry benchmark is 3-5 days
- 100% of purchase orders are paper-based — risk of loss, delay, no audit trail
- Leadership has no real-time financial visibility

SLIDE 2: WHAT ARE WE IMPLEMENTING?
- Microsoft Dynamics 365 Finance & Operations (cloud)
- Hosted on Azure — no on-premise servers after go-live
- Integrated with existing Microsoft 365 environment
- Power BI dashboards for real-time reporting
- Digital purchase order workflow replacing paper process

SLIDE 3: WHO IS AFFECTED?
- 180 employees across Finance, Procurement, HR and IT
- 6 regional office locations (Manchester, Leeds, Birmingham, Bristol, Edinburgh, London HQ)
- All finance and procurement processes will change
- New login systems, new interfaces, new ways of approving and processing transactions

SLIDE 4: WHAT HAPPENED LAST TIME?
- 2019: Previous ERP project (Oracle) cancelled after 18 months and £800K spend
- Reasons: Poor requirements gathering, insufficient training, user resistance, scope creep
- Finance team particularly affected — lost confidence in large IT projects
- This time: phased approach, dedicated training, business-led not IT-led

SLIDE 5: TIMELINE
- Jan-Mar 2026: Design and configuration
- Apr-Jun 2026: Build and user acceptance testing
- Jul-Aug 2026: Training and parallel running
- Sep 2026: Go-live
- Oct 2026: SAP decommission
- Hypercare support: 3 months post go-live

SLIDE 6: WHAT WE NEED FROM LEADERS
- Visible, active sponsorship from CFO and directors
- Release staff for training — minimum 3 days per person
- Appoint departmental change champions
- Communicate positively and consistently about the change
- Address the 2019 concerns head-on with staff
"""
    path = OUT / "executive_slides_notes.txt"
    path.write_text(content)
    print(f"  Created: {path.name}")


# ── Run all ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\nCreating dummy project data...\n")
    make_project_brief()
    make_stakeholder_csv()
    make_slide_notes()
    print("\nDone. Files saved to dummy_data/\n")
