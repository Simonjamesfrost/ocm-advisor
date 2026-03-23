# ORGANISATIONAL CHANGE MANAGEMENT PLAN
## Meridian Services Ltd — ERP Migration to Dynamics 365

---

## 🔍 CHANGE SCALE ASSESSMENT

### **LEVEL 3 — SIGNIFICANT CHANGE**

**Reasoning:**

This is a **multi-team, complex system migration with sustained operational impact**, not a minor process tweak. Here is why it warrants Level 3:

- **Scope & Affected Population**: 180 people across 5 departments (Finance, Procurement, HR, IT, Regional Operations) will experience workflow changes. Finance and Procurement face complete transformation of daily work — from manual, SAP-based or paper processes to cloud-native Dynamics 365 workflows.
- **Complexity**: 
  - Technical: Migration of on-premise infrastructure to Azure, decommission of 22-year-old system, integration of payroll, procurement and finance modules.
  - Process: 47 reports migrated to Power BI; month-end close redesigned (12 → 5 days); 100% paper PO process digitised.
  - Organisational: Cross-departmental dependencies; regional dispersal; governance across Finance, Ops, HR and IT.
- **Timeline**: 10-month programme (Jan–Oct 2026) with hard deadlines — regulatory (January 2027), vendor end-of-life (October 2026).
- **Known Resistance**: High-profile failure of 2019 ERP project has created institutional anxiety in Finance. Procurement Manager publicly resistant. No dedicated change resource.
- **Criticality**: New system must be live to achieve regulatory compliance. Failure cascades to regulatory breach and business disruption.

This **does not yet reach Level 4 (Transformational)** because it is a targeted system replacement with defined scope, not an organisational restructure or cultural transformation across the entire business. However, it demands the full Level 3 toolkit: stakeholder engagement strategy, impact assessment across all 7S dimensions, resistance planning, sustained comms, change team, and embedding levers.

---

## 👥 STAKEHOLDER MAP

### **CPIG Classification & Engagement Strategy**

| Name | Role | Dept | CPIG | Influence | Interest | Sentiment | Key Concern | Engagement Approach |
|---|---|---|---|---|---|---|---|---|
| **Sarah Chen** | CFO / Sponsor | Finance | **Governance** | High | High | Supportive | Delivery on time & budget; regulatory risk | **Manage Closely** — Monthly sponsor updates; ensure visible commitment; escalation path for blockers |
| **James Whitfield** | Project Manager | IT | **Provider** | High | High | Supportive | Technical delivery; resource constraints | **Manage Closely** — Operational partner; co-own change roadmap; identify IT staffing gaps |
| **Linda Barker** | IT Director | IT | **Provider** | High | Medium | Supportive but concerned | IT team capacity; on-call support model post-go-live | **Manage Closely** — Capacity planning; hypercare support model design; resource plan review |
| **Karen Patel** | Head of Finance | Finance | **Provider** | High | High | Cautious | Team disruption; month-end impacts; training time | **Manage Closely** — Co-design training; parallel running plan; month-end protection strategy |
| **Tom Hughes** | Finance Systems Lead | Finance | **Provider** | Medium | High | Enthusiastic | Realising benefits; data migration quality | **Involve** — Empower as internal champion; user acceptance testing (UAT) lead |
| **David Lowe** | Procurement Manager | Procurement | **Provider** | High | High | **Resistant** | Loss of familiar process; perceived disruption | **Keep Satisfied + Address Resistance** — Early involvement in process design; involve in UAT; surface and acknowledge concerns directly |
| **Mark Osei** | HR Director | HR | **Provider** | Medium | Medium | Neutral | Payroll continuity; HR bandwidth | **Keep Satisfied** — Monthly briefings; clear payroll integration plan |
| **Finance Team (45 staff)** | Team members | Finance | **Customer** | Low | High | **Anxious** (failed 2019 project) | Job security; new way of working; training adequacy; workload during transition | **Keep Informed + Build Confidence** — Persistent, transparent comms; peer champions; early access to training; acknowledge past failure; celebrate early wins |
| **Procurement Team (28 staff)** | Team members | Procurement | **Customer** | Low | High | Mixed / Uncertain | Job relevance post-automation; workflow change; learning curve | **Keep Informed + Build Confidence** — Show how digital PO improves their work (speed, accuracy, audit trail); early training; peer champions |
| **Regional Manager Group (6 mgrs)** | Regional ops leaders | Operations | **Customer** | Medium | Medium | **Unaware** | Budget & expense approval workflows; how it affects their teams | **Keep Informed** — Targeted engagement plan; clear comms on changes to approval process; involve in UAT for relevant workflows |
| **HR Team (12 staff)** | Team members | HR | **Customer** | Low | Medium | Neutral | New payroll integration workflow; data quality | **Keep Informed** — Payroll-specific training; involvement in UAT |
| **IT Team (8 staff)** | Technical staff | IT | **Provider** | Medium | High | Supportive but stretched | Workload; on-call model post-go-live; skill gaps in Azure & D365 | **Manage Closely** — Include in resource planning; upskilling plan; realistic workload management |

---

### **Influence vs Interest Grid — Engagement Intensity**

```
                HIGH INTEREST
                    ↑
        MANAGE CLOSELY    |    KEEP INFORMED
        ────────────────────────────────────
  H     • Sarah Chen     |  • Finance Team (45)
  I     • James W.       |  • Procurement Team (28)
  G     • Linda Barker   |  • Regional Managers
  H     • Karen Patel    |  • HR Team (12)
        • Tom Hughes     |
        • David Lowe     |
        ────────────────────────────────────
        KEEP SATISFIED   |    MONITOR
  L     • Mark Osei      |  (none significant)
  O     • (none)         |
  W                      |
        ─ LOW ───────────────────── HIGH →
                  INFLUENCE
```

**Key insight**: The "Manage Closely" quadrant is large and contains both allies (Sarah, James, Karen, Tom) and a critical resistor (David Lowe). Karen Patel's "cautious" stance is important — she has high influence and can either advocate for or subtly undermine change. David Lowe's public resistance is a red flag.

**The Finance Team (45) and Procurement Team (28)** sit in the "Keep Informed" quadrant (high interest, low formal influence) but are actually **critical to success** — they will determine adoption on day 1. They need to move from "Keep Informed" (one-way push) to "Involve" (two-way dialogue) through peer champions and meaningful training.

---

## 📊 CHANGE IMPACT ASSESSMENT

### **McKinsey 7S Analysis — Dynamics 365 Migration**

| 7S Dimension | Current State | Future State | Impact Level | Key Changes | OCM Implications |
|---|---|---|---|---|---|
| **Strategy** | Maintain compliance with legacy SAP; minimize disruption | Digital-first, real-time financial visibility; enable data-driven decision-making; meet Jan 2027 regulatory deadline | **HIGH** | Strategic shift from reactive (monthly reporting) to proactive (real-time dashboards). Leadership approval workflows change. | Must establish clear value narrative — why digital matters for the business, not just why we must migrate. Senior leadership comms. |
| **Structure** | Finance, Procurement, HR, IT as separate silos with manual handoffs (e.g., paper POs → AP data entry) | Integrated workflows across Finance, Procurement, HR; process ownership shifts to cross-functional teams (e.g., P2P, O2C, R2R cycles) | **HIGH** | Month-end close process redesigned (12 → 5 days). Approval authority distributed (Regional Managers gain expense approval rights). Potential for role consolidation in back-office. | Clear redesign of responsibilities and accountabilities required. Avoid role redundancy fears. Clarify new career paths. Early involvement of people leaders (Karen, David). |
| **Systems** | SAP R/2 (on-premise, 22 years old, end-of-life, manual reporting, paper-based procurement) | Dynamics 365 Finance & Operations (cloud, integrated modules, Power BI dashboards, digital PO workflow, Azure infrastructure) | **VERY HIGH** | Completely new interface, navigation, data entry methods. Reporting changes from static SAP queries to self-service Power BI. Procurement moves from paper to e-workflow. | Largest training need. Longest learning curve. Must plan for "Conscious Incompetence" dip post-go-live. Hypercare support critical. Performance management expectations must be reset during stabilisation (Aug–Nov 2026). |
| **Shared Values** | "Get the job done" mindset; acceptance of manual workarounds and "that's how it's always been done" | Continuous improvement; data-driven decision-making; digital-first ways of working; trust in automation | **HIGH** | Requires behavioural shift — from manual gatekeeping to process discipline. From "I know this workaround" to "I trust the system." | Cultural resistance expected. Peer champions and visible early wins critical. Stories from enthusiasts (Tom Hughes) must be amplified. Senior leadership must model the new behaviours. |
| **Style** (Leadership) | Command-and-control (CFO, Heads of Dept approve all changes); hierarchical approval chains | Distributed decision-making through digital workflows; delegation through system controls; data transparency | **MEDIUM–HIGH** | Sarah Chen (CFO) must visibly champion digitisation. Karen Patel must model confidence in new system to Finance team. David Lowe's resistance must be addressed directly — cannot afford Procurement Manager as a blocker. | Requires executive alignment sessions. Leaders must be trained on new approval workflows *before* staff. Leadership behaviour is the strongest signal of whether change is real. |
| **Staff** | 45 Finance, 28 Procurement, 12 HR, 8 IT, 72 Regional Managers (180 total affected) — many with 10+ years in current system | Same headcount, same roles, but requiring new digital skills in Dynamics 365, Power BI, cloud-based workflows | **HIGH** | Upskilling required for all user roles. IT team needs Azure & Dynamics 365 technical skills (currently understaffed, 2 vacancies). Finance team anxious from 2019 failed project. | Comprehensive training plan essential. Address capability anxiety early. Peer champions and buddy system reduce learning anxiety. Recognise that some staff may not adapt — plan for retention/transition. |
| **Skills** | SAP R/2 expertise (soon obsolete); manual process knowledge; paper-based workflows; report-writing in SAP; system administration in on-premise infrastructure | Dynamics 365 Finance & Operations; Power BI; cloud infrastructure (Azure); digital process thinking; self-service analytics; system configuration | **VERY HIGH** | 180 people need to learn new system. 8 IT staff need technical Azure/D365 skills urgently (gap now: only James Whitfield and 1–2 others have cloud experience). 45 Finance staff must learn new GL, AR, AP, FA processes. 28 Procurement staff must learn e-PO workflows. Power BI self-service analytics is entirely new capability. | **Critical bottleneck**: Training capacity limited (Finance team cannot be offline during month-end). Must design just-in-time training (close to go-live, not 6 months ahead). Vendor training partner essential. Consider train-the-trainer model with Tom Hughes, David Lowe (leverage his influence, even if resistant, to drive adoption). Early access to sandbox environment for power users. |

### **Summary of High-Impact Areas (OCM Focus)**

1. **Systems & Skills** (VERY HIGH) — These two dimensions drive 70% of adoption risk. New interface, new workflows, new data entry methods. Finance team traumatised by 2019 failure. Procurement moving from paper to digital.
2. **Shared Values** (HIGH) — Cultural shift from manual to automated, from "workaround acceptance" to "process discipline." This is *beneath* the waterline — harder to shift than systems.
3. **Structure & Strategy** (HIGH) — Process redesign (month-end close, approval chains). Leadership approval workflows change. Regional Managers gain new authority. Potential for role consolidation.
4. **Style & Staff** (HIGH) — Leadership visibility critical. Team morale fragile after 2019 failure. IT understaffed and at capacity.

---

## 🗺️ CHANGE ROADMAP

### **Kotter 8-Step Model — Tailored to Dynamics 365 Migration**

This roadmap spans Jan 2026 → Jan 2027 (12 months: launch through stabilisation and beyond).

---

### **STEP 1: ESTABLISH SENSE OF URGENCY**
**Timing**: January–February 2026 (Kickoff Phase)  
**Objective**: Mobilise the organisation around the "Why now?"  
**Owner**: Sarah Chen (CFO) with James Whitfield (PM) support

| Activity | Description | Owner | Timeline | Success Criteria |
|---|---|---|---|---|
| **Sponsor Alignment Session** | Sarah Chen, COO, HR Director, IT Director meet for 2 hours to align on change narrative, risks, and commitment | Sarah Chen + James Whitfield | Early Jan | All steering group members can articulate the same "why" in their own words |
| **"Why Dynamics 365?" Communications** | CFO hosts all-hands (Finance + Procurement + IT) + targeted sessions with Regional Managers. Messaging: (1) SAP end-of-life = compliance risk (Jan 2027), (2) New dashboards = faster decision-making, (3) Digital PO = faster approvals & audit trail. *Acknowledge the 2019 failure — "we learned from that; this time we've planned differently."* | Sarah Chen | Late Jan | >80% of affected staff can state the regulatory deadline and one business benefit |
| **Business Case & Regulatory Timeline Poster** | Visual timeline showing Jan 2027 HMRC deadline, Oct 2026 SAP cutoff, project phases. Distributed to all departments, intranet, team meetings. Reinforces urgency without fear-mongering. | James Whitfield + Comms | Jan | Poster on every team's wall; shared in first week team meetings |
| **2019 Project Post-Mortem (transparent)** | Brief (1-page) acknowledgement of what went wrong in 2019 (scope creep, unclear comms, insufficient training), what is different this time (dedicated project team, clear timeline, change manager, peer champions). Shared with Finance team specifically. | Sarah Chen + Karen Patel | Early Feb | Finance team feels heard; skepticism acknowledged but confidence increasing |
| **Monthly "Progress Update" Briefing** | CFO sends brief (5–7 min read) monthly update to all staff on project milestones, upcoming changes, and "why we're doing this." Starts in Feb. | Sarah Chen | Monthly, Feb onward | Staff receive tangible evidence of progress; urgency maintained |

**Expected Outcome by End of Feb**: Staff understand *why* the change is happening (regulatory + business value), not just *that* it's happening. Finance team's anxiety is acknowledged. Skeptics know this time is different.

---

### **STEP 2: BUILD GUIDING COALITION**
**Timing**: February–March 2026  
**Objective**: Assemble the team that will model, advocate and enable change  
**Owner**: Sarah Chen + James Whitfield

| Activity | Description | Owner | Timeline | Success Criteria |
|---|---|---|---|---|
| **Appoint Dedicated Change Manager** | Hire or assign OCM-experienced resource (not PM, not PM's assistant). Must have stakeholder credibility, bandwidth, and change toolkit. Report to Sarah Chen; support to James. **THIS IS CRITICAL and currently missing.** | Sarah Chen + HR | Feb | Change Manager in role by late Feb; has OCM cert or equivalent experience |
| **Change Steering Group (monthly)** | Sarah (sponsor), James (PM), Karen (Head of Finance), David (Procurement), Linda (IT), Tom (Finance champion) + Change Manager. **Elevate David Lowe into this group intentionally** — involve his expertise in process redesign; surface his concerns early; position him as a shaper, not just a recipient. | Change Manager | Fortnightly, Feb onward | All steering group members attend; David's concerns are explicitly surfaced and addressed, not ignored |
| **Identify & Empower Change Champions** | Recruit 8–10 peer champions across Finance (Tom Hughes + 3–4 finance power users), Procurement (1–2 procurement staff who see benefits), HR (1), IT (2), Regional Ops (1). Champions get early access to system, train-the-trainer role, recognized in comms. | Change Manager + Karen + David | Feb–Mar | 10 champions identified and willing; clear role description and time commitment (5 hrs/week during phases 3–4) |
| **Project Board & Change Board Integration** | Clarify roles: Project Board (monthly governance, delivery, budget) vs. Change Board (adoption, engagement, resistance). Change Manager attends both; not duplicative. | James + Change Manager | Feb | Roles documented; no confusion; Change Manager has CFO air cover |
| **Executive Coaching for Sponsor** | Sarah Chen receives 2–3 sessions on visible change sponsorship — what to say in comms, how to model confidence, how to hold teams accountable for adoption (not just delivery). | External OCM coach | Feb–Mar | Sarah can articulate her personal commitment; models the new behaviours in meetings |

**Expected Outcome by End of Mar**: Change team in place. David Lowe is part of the solution, not the problem. Champions identified and energized. Sponsor knows her role.

---

### **STEP 3: DEVELOP CHANGE VISION**
**Timing**: February–March 2026 (runs parallel with Step 2)  
**Objective**: Articulate what "success" looks and feels like for different groups  
**Owner**: Change Manager + Karen + Tom + David

| Activity | Description | Owner | Timeline | Success Criteria |
|---|---|---|---|---|
| **Vision Workshop (cross-functional)** | Bring together Karen, David, Tom, IT lead, Regional Manager rep. Facilitated session: "In October 2026, what does a successful day in Finance/Procurement/Ops look like?" Outputs: 3–4 vision statements tailored to each audience (not one-size-fits-all). | Change Manager | Mar (1 day) | Vision captures: (1) System works reliably, (2) Approval workflows faster, (3) People confident in new process, (4) Time saved = better analysis, not just speed |
| **Vision by Persona** | Translate vision into 4–5 brief narratives (1 page each): (a) Finance Analyst post-go-live, (b) Procurement person post-go-live, (c) Regional Manager, (d) CFO/Exec leader, (e) IT Support person. Concrete, emotional language. Not jargon. | Change Manager | Mar | Narratives resonate; staff see themselves in the future state |
| **"100-Day Vision" Poster/Video** | CFO (Sarah) and Head of Finance (Karen) record a 3–4 min video or poster: "100 days from go-live, here's what we'll achieve together." Emphasis on collaboration, learning from early hiccups, pride in modern system. | Sarah Chen + Karen Patel | Mar | Posted on intranet; shared in team meetings; staff see leadership confidence |

**Expected Outcome by End of Mar**: Vision is clear, motivating, and grounded in reality (not fantasy). People know what they are working toward, not just what they are moving away from.

---

### **STEP 4: COMMUNICATE VISION FOR BUY-IN**
**Timing**: April 2026 onward (intensive during Phases 2 & 3)  
**Objective**: Repeated, multi-channel messaging to build and maintain momentum  
**Owner**: Change Manager + Comms Lead + Sponsor

*See Communications Plan section below for detailed channels and messaging.*

| Cadence | Channel | Message | Audience | Owner |
|---|---|---|---|---|
| **Weekly** | Team huddles (15 min) | Project status, upcoming dates, quick wins | All staff | Line managers + champions |
| **Bi-weekly** | Change Board meeting + updates | Adoption metrics, resistance signals, course correction | Leadership | Change Manager |
| **Monthly** | All-hands + dept briefings | Strategic update, celebrate wins, address concerns | All staff | CFO + Department heads |
| **Monthly** | "Dynamics 360" newsletter | System feature, success story, FAQ | All staff | Change Manager + Comms |
| **Quarterly** | In-depth town halls | Process deep-dive, demo, Q&A | Interested groups | Vendor + Internal experts |
| **As-needed** | 1:1 "office hours" | Individual concerns, reskilling support, anxiety | High-anxiety groups (Finance team, David Lowe) | Change Manager + Line managers |

**Expected Outcome**: Vision is kept alive. Staff hear consistent message from multiple sources. Early wins are celebrated. Resistance signals are surfaced early, not festering.

---

### **STEP 5: EMPOWER BROAD-BASED ACTION**
**Timing**: April–August 2026 (Build & Test, Go-Live Prep phases)  
**Objective**: Remove barriers so people can engage, contribute, and adopt  
**Owner**: James Whitfield (PM) + Change Manager + Department Heads

| Barrier | Action | Owner | Timeline | Success Criteria |
|---|---|---|---|---|
| **Unclear authority** | Publish "Decision Rights Matrix" — who decides what in the new system? Finance Manager? Regional Manager? System constraint? Make it transparent. | Change Manager + James | Apr | One-page matrix shared; staff know who decides |
| **Training fears (Finance team)** | Design phased, just-in-time training (not 6 months ahead). Offer peer-led workshops before formal training. Provide sandbox environment for practice. Clearly separate "how to use the system" (urgent) from "how our process changed" (can learn as you go). | Change Manager + Karen + Tom | Apr–Aug | Finance team attends practice sessions; comfort level increases measurably pre-go-live |
| **Procurement skepticism (David's team)** | Involve David's best people in UAT early (Apr–May). Let them experience the new PO workflow, give feedback, see how it works. Position David as the expert who shaped the solution. | Change Manager + David | Apr–May | Procurement team members can articulate one benefit of new PO workflow |
| **IT understaffing** | Acknowledge the 2 vacant roles + workload. Bring in vendor support for cloud infrastructure & Dynamics config during Apr–Aug. Define IT escalation/support model for post-go-live clearly. Do not overload IT team during build phase. | James + Linda | Apr | Vendor support contracted; IT workload realistic; Linda feels heard on capacity |
| **Regional Manager unawareness** | Targeted engagement plan: (1) Jan briefing on why change matters, (2) Feb training on new approval workflows, (3) Apr UAT invitation for their team, (4) Monthly updates from PM. Position Regional Managers as stakeholders, not afterthoughts. | Change Manager + Regional Ops lead | Jan–Aug | Regional Managers can explain change to their teams; feel heard |
| **Month-end training conflict** | Carve out Finance team members in blocks: (1) Apr–May core team (Tom, key analysts) in deep training, designing new close process; (2) Jun system training for all 45, outside month-end; (3) Jul–Aug simulations during non-month-end days. Protect month-end with temp cover if needed. | Karen + Change Manager | Apr–Aug | All Finance staff trained; month-end not disrupted; team feels supported |
| **Low emotional safety (2019 failure)** | Acknowledge the past failure explicitly in comms. Highlight how this time is different (better planning, change manager, timeline clarity). When issues arise (they will), surface them openly rather than hiding them. Create "no-blame" zone for early hiccups in UAT. | Sarah Chen + Change Manager | Jan onward | Staff increasingly willing to voice concerns; trust rebuilding |

**Expected Outcome**: Barriers are visible and being systematically removed. Staff feel empowered to contribute, ask questions, and adopt change. Anxiety decreases. Momentum builds.

---

### **STEP 6: GENERATE SHORT-TERM WINS**
**Timing**: May–September 2026  
**Objective**: Celebrate early successes to build confidence and momentum  
**Owner**: Change Manager + Project PM + Department heads

| Win | What It Is | When | How to Communicate | Audience | Owner |
|---|---|---|---|---|---|
| **UAT Completion (on time)** | Business users successfully test workflows without major blockers | End May | Email from CFO: "Finance team completed system testing 3 days early — great work. This is real progress." | All staff | Sarah Chen |
| **Procurement Team "Aha!" Moment** | David's team completes PO workflow UAT and finds that digital approval = faster supplier payment = better relationships. Story shared. | Jun | David (Procurement Mgr) tells the story in an all-hands or newsletter: "We were worried the new system would slow us down. Instead, we approved 2x as many POs yesterday because of automated routing." | Finance & Procurement | David Lowe + Change Manager |
| **Finance Close Simulation** | Finance team runs a month-end close *in Dynamics 365 (test environment)* and achieves 6-day close (vs. planned 5-day target by go-live). Celebrated as a practice win. | Jun–Jul | Tom Hughes posts a quick story: "We simulated June close in the new system and hit our target. This is proof the process redesign works." | Finance team | Tom Hughes + Karen Patel |
| **Power BI Dashboard Goes Live (Test)** | Finance team demos a live Power BI dashboard pulling test data. Shows real-time visibility that SAP never had. | Jul | Invite CFO and COO to see the dashboard live. Excitement about the *value* of the new system, not just the pain of migration. | Leadership + Finance | Tom Hughes |
| **Regional Manager Approval Workflow Works** | Expense/budget approvals go live in test environment; Regional Managers see faster approval turnaround. Positive feedback. | Jul | Regional Manager rep tells their peers: "The new approval workflow cut my approval time by 50%. This is something we should be excited about." | Regional Ops | Regional Ops lead |
| **"Go-Live Readiness" Declaration** | Project Board formally declares go-live readiness after final UAT/cutover prep. Leadership publicly commits. | Late Aug | CFO email to all staff: "Team, we are officially ready. Sep 16 go-live is confirmed. I'm confident in your readiness and our plan." | All staff | Sarah Chen + James |

**Why these wins matter**: They shift the narrative from "this is risky and hard" to "we're executing well and the system actually works." Each win builds confidence incrementally. Regional Managers and Procurement team, initially skeptical, become advocates.

---

### **STEP 7: CONSOLIDATE GAINS, NEVER LET UP**
**Timing**: September–December 2026 (Go-Live & Stabilisation)  
**Objective**: Manage the go-live and post-go-live period intensively; avoid declaring victory too soon  
**Owner**: James Whitfield (PM) + Change Manager + Department Heads

| Activity | Timeline | Owner | Focus |
|---|---|---|---|
| **Hypercare Support** | Sep 16–Oct 31 (6 weeks post-go-live) | James + IT + Tom Hughes + David Lowe | 24/7 support line; vendor on-site; champions in every department; escalation path clear. Daily stand-ups to surface issues. Zero tolerance for people reverting to SAP (is down) or paper (POs). |
| **Daily Adoption Huddles** | Sep 16–30 (first 2 weeks) | Department heads + Change Manager | 15-min daily syncs: What's working? What's broken? What do people need? Feed issues to support team immediately. |
| **Weekly All-Staff Updates** | Sep–Nov | CFO + Change Manager | "What we fixed this week, what we're working on, what's next." Transparency about issues builds credibility. |
| **Peer Champion Deployment** | Continuous Sep–Nov | Champions (Tom, David's power users, HR, IT, Regional Ops rep) | In-department support. Answering questions. Coaching colleagues. Recognized in all-hands. |
| **"No Going Back" Messaging** | Sep onward | CFO | SAP is decommissioned Oct 31. New system is the only way forward. Psychologically important: removes the safety net that permits backsliding. |
| **Month-End Close Redesign (real)** | Oct close (first real close on new system) | Karen + Tom | Real test of the redesigned process. Expect it to be 6–7 days (not the target 5 yet; normal learning curve). Celebrate hitting ~target. Normalize that it improves with practice. |
| **Adoption Tracking & Reporting** | Ongoing Sep–Dec | Change Manager | Track usage metrics (# of users logging in daily, # of POs created in Dynamics vs. paper, # of AR/AP transactions processed). Report monthly to steering group. Use data to identify pockets of resistance. |
| **Individual Support for Laggards** | Sep onward | Change Manager + Line managers | Identify staff struggling with adoption. Offer 1:1 coaching, additional training, peer buddies. Do not let anxiety fester. Intervene early. |

**Expected Outcome**: Go-live is managed. Issues are surfaced and resolved quickly. Staff feel supported. Adoption momentum is maintained. No creeping reversion to old systems.

---

### **STEP 8: ANCHOR CHANGE IN CULTURE**
**Timing**: October 2026 onwards (begin during stabilisation; run through Jan 2027 and beyond)  
**Objective**: Embed Dynamics 365 as "the way we work now"  
**Owner**: Sarah Chen (CFO) + Karen Patel + Change Manager + Line Managers

| Lever | How It Works | Timeline | Owner | Success Criteria |
|---|---|---|---|---|
| **Performance Management** | Include "Dynamics 365 adoption" as a success metric in annual reviews (Oct 2026 onward): e.g., "Uses new system for daily work, supports colleagues in adoption, identifies process improvements." Recognize champions. Address resistance individually if it persists. | Oct 2026 onward | Department heads + HR | Staff understand that adoption is expected and valued, not optional. |
| **Process Redesign & Governance** | Formalize the new month-end close process, approval workflows, and P2P/O2C/R2R cycles in Procedure manuals/playbooks. Remove references to SAP. | Oct–Dec 2026 | Karen + David + Tom | New processes are documented and become the reference (not the old way). Embedded in training for new staff. |
| **Technology Refresh & Optimization** | Oct–Dec 2026: Begin Phase 2 improvements (e.g., new Power BI reports that were deferred, additional workflow automations). Shows that the system evolves to meet their needs. | Oct–Dec | Tom Hughes + James | Staff see system improving; not a "one-off migration" but an ongoing evolution. Builds ownership. |
| **Recognition & Storytelling** | Nov/Dec 2026: Celebrate "adoption heroes" — Finance team members who coached colleagues, David Lowe for driving Procurement adoption, Tom Hughes for championing modernization. Stories in newsletter, team meetings, intranet. | Nov–Dec | Sarah Chen + Change Manager | Culture shift: champions are visible; supporting colleagues is valued; change is our new normal. |
| **Leadership Behaviour Modelling** | Sarah (CFO) and Karen (Head of Finance) use Power BI dashboards in meetings, explicitly model the new workflows, ask questions like "What does the dashboard tell us?" vs. "I've got a spreadsheet." | Oct onward, ongoing | Sarah + Karen | Leadership visibly using the system; teams follow. New behaviours normalise. |
| **Post-Go-Live Learning Review** | Dec 2026: Conduct retrospective — what worked, what didn't, what did we learn? Share findings with all staff. Normalize the idea that change is continuous. | Dec | Change Manager + Steering Group | Staff understand that reflecting on change is part of our culture. Foundation for future improvements. |
| **Change Manager Role Transition** | By Jan 2027, Change Manager role shifts from day-to-day adoption to embedding and continuous improvement. Stays in role through Q1 2027 to support the new "BAU with change" mindset. | Jan 2027 | Sarah Chen | Change is not a temporary disruption; it's how we work now. |

**Expected Outcome by Jan 2027**: Dynamics 365 is embedded in daily work, processes, and culture. Staff see this as the new normal, not a temporary burden. Early wins and adoption metrics reinforce the change. Leadership actively models the new behaviours. Foundation for continuous improvement is in place.

---

## 📣 COMMUNICATIONS PLAN

### **Communications Strategy**

**Objectives**:
1. **Build urgency** without fear-mongering (regulatory deadline + competitive need for digital capability)
2. **Address anxiety** specifically (acknowledge 2019 failure; explain why this time is different)
3. **Sustain momentum** through 10-month programme with visible milestones
4. **Enable adoption** by providing clear, just-in-time information on "what changes and why"
5. **Celebrate progress** to maintain morale and counteract resistance

**Key Messages** (consistent across all channels):

| Theme | Message | Why It Matters | Target Audience |
|---|---|---|---|
| **Urgency (Regulatory)**