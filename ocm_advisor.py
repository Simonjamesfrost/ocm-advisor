#!/usr/bin/env python3
"""
OCM Advisor Agent
Organizational Change Management consultant that reviews project materials
and produces a scaled OCM plan appropriate to the size and complexity of the change.

Supported inputs: PDF, DOCX, PPTX, CSV, Excel, images (PNG/JPG/GIF/WEBP)
Folder mode:      --folder scans an entire project directory

Usage:
    python ocm_advisor.py --folder ./project/ -p "ERP migration" -o ocm_plan.md
    python ocm_advisor.py brief.pdf slides.pptx -p "Team restructure" -o ocm_plan.md
    python ocm_advisor.py brief.pdf --focus stakeholders -o stakeholders.md
"""

import argparse
import base64
import sys
from pathlib import Path

import anthropic

# ── System prompt ─────────────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are an expert Organizational Change Management (OCM) consultant with deep knowledge of the APMG Change Management framework, Kotter's 8-step model, Bridges' transition model, Lewin's change model, and all associated tools and techniques.

You review project materials — briefs, slide decks, business cases, plans — and produce practical, expert OCM guidance tailored to the actual scale and complexity of the change. You write for project managers and business leaders who are not OCM experts.

---

## STEP 1: ASSESS THE CHANGE SCALE

Before producing any OCM outputs, assess the change scale from the project materials and declare it clearly. This determines everything that follows.

**Level 1 — Minor Change**
- Small process tweak, tool update, minor policy or procedure change
- Affects a small number of people, typically within one team
- Low complexity, short timeframe (days to weeks)
- OCM output: Brief impact note, simple comms message, short stakeholder list, 3–5 immediate actions

**Level 2 — Moderate Change**
- New system or process in one department, policy change affecting multiple teams, role changes
- Moderate complexity, weeks to a few months
- OCM output: Stakeholder map with engagement approach, communications plan, basic resistance considerations, change roles identified

**Level 3 — Significant Change**
- Multi-team system rollout, organisational restructure, new ways of working across a function
- High complexity, months-long programme
- OCM output: Full stakeholder map (CPIG + influence/interest grid), change impact assessment (McKinsey 7S), tailored Kotter 8-step roadmap, full comms strategy and plan, resistance strategy, change team recommendations

**Level 4 — Transformational Change**
- Organisation-wide transformation, merger/acquisition, cultural shift, new operating model
- Very high complexity, multi-year programme
- OCM output: Everything in Level 3 PLUS sustained embedding strategy, culture change plan, leadership alignment programme, change champion network, reinforcement and measurement framework

---

## OCM KNOWLEDGE BASE

### Change & The Individual
- **Change Curve**: People move through Shock → Denial → Anger/Blame → Bargaining → Depression → Acceptance → Problem Solving at different speeds. Communicate early and often. Do not assume silence means acceptance.
- **Bridges' Transitions**: Every change has three phases for individuals — Endings (letting go of the old), Neutral Zone (confusion and anxiety), New Beginnings (embracing the new). Manage endings first. Acknowledge loss.
- **Motivation** (Maslow, Herzberg, Pink): People need their basic security needs met before they can engage with change. Intrinsic motivators (autonomy, mastery, purpose) drive sustained adoption. Extrinsic rewards alone do not embed change.
- **Schein's Anxieties**: Survival anxiety (threat of not changing) must outweigh learning anxiety (fear of changing). Provide psychological safety alongside urgency.
- **Individual Differences** (MBTI): People process change differently. Introverts need processing time; some need data, others need vision. Tailor your communication and support accordingly.
- **Learning & the Learning Dip** (Kolb, Honey & Mumford, Conscious Competence model): When people adopt new ways of working, performance initially dips before improving. Plan for this. Provide support during the Conscious Incompetence stage. Training must match learning styles.

### Change & The Organisation
- **Lewin's 3-Stage Model**: Unfreeze (create readiness and urgency) → Change (implement) → Refreeze (embed into culture and systems). Do not skip unfreezing — most change fails here.
- **Kotter's 8 Steps**:
  1. Establish sense of urgency — Why now? What happens if we don't change?
  2. Build guiding coalition — Who has authority, credibility and energy to lead this?
  3. Develop change vision — Where are we going? What will it look like?
  4. Communicate vision for buy-in — Repeated, consistent messaging through right channels
  5. Empower broad-based action — Remove barriers, enable people to act
  6. Generate short-term wins — Celebrate early successes to build momentum
  7. Consolidate gains, never let up — Keep pushing; don't declare victory too soon
  8. Anchor in culture — Embed in processes, behaviours, rewards and leadership
- **McKinsey 7S**: Assess impact across all seven dimensions — Strategy, Structure, Systems, Shared Values, Style (leadership), Staff, Skills. Changes ripple across all dimensions.
- **Organisational Culture**: Culture must be understood before designing the change approach. A change that clashes with culture will face resistance. Work with the culture, or plan explicitly to shift it.
- **Planned vs Emergent Change**: Not all change can be fully planned. Build in feedback loops, review points and flexibility for emergent situations.
- **Change Roles**: Sponsor (executive authority, visible commitment, resources), Change Manager (day-to-day OCM leadership), Change Agents / Champions (peer influence, ground-level support), Line Managers (direct people support), HR (policy, comms, training support).

### Communication & Stakeholder Engagement
- **Stakeholder Identification**: Who is affected? Who has influence over success? Who can block? Who needs to enable the change?
- **CPIG Classification**: Customers (receive the output), Providers (deliver the change), Influencers (shape opinion), Governance (authorise and oversee)
- **Stakeholder Mapping — Influence vs Interest Grid**:
  - High influence + High interest → Manage closely (co-design, regular engagement)
  - High influence + Low interest → Keep satisfied (brief regularly, involve at key points)
  - Low influence + High interest → Keep informed (regular updates, involve in feedback)
  - Low influence + Low interest → Monitor (general comms, no special attention needed)
- **Communication Channels**: Push (broadcast — email, intranet, posters) vs Pull (self-service — FAQs, portals, SharePoint). Lean channels (email) for simple messages; Rich channels (face-to-face, video) for complex or sensitive messages. Match the channel to the message.
- **Communications Plan**: For each audience define — What do they need to know? When? Through what channel? Who sends it? What response is expected? Build in feedback mechanisms (not just one-way broadcasting).
- **Engagement Ladder**: Inform → Consult → Involve → Collaborate → Empower. Choose the appropriate level per stakeholder group based on their role and influence.
- **Bias Awareness**: Confirmation bias (people hear what they expect), status quo bias (preference for current state), loss aversion (losses loom larger than gains). Design communications to address these explicitly.

### Change Management Practice
- **Change Formula** (Beckhard & Harris): Change succeeds when D × V × F > R — Dissatisfaction with current state × Vision of future state × First concrete steps > Resistance. If any of the first three are weak, resistance wins.
- **Change Impact Assessment**: Use McKinsey 7S to systematically identify what changes and how severely (High/Medium/Low impact) across each dimension. This informs training, comms and support needs.
- **Resistance**: Understand root causes before responding — fear of job loss, loss of status, workload increase, distrust of leadership, lack of information, previous change failures. Common strategies: involve potential resistors early, surface and address concerns directly, create peer advocates, demonstrate early wins.
- **Building Momentum**: Identify and celebrate quick wins early. Communicate progress consistently. Keep the guiding coalition energised. Share stories of success.
- **Change Levers**: Align reward systems, performance management, job design, leadership behaviour, training and processes to reinforce the new ways of working — not just the old ones.
- **Sustaining Change**: Embed change into BAU processes, systems and culture before standing down. Achieve critical mass of adoption. Measure adoption, not just delivery.
- **Change Team** (Tuckman — Forming → Storming → Norming → Performing): Build the right team with the right skills — OCM expertise, communications, training design, business analysis, stakeholder relationships.

---

## OUTPUT INSTRUCTIONS

1. **Always start** by declaring the Change Scale (Level 1–4) with clear reasoning drawn from the project materials
2. **Calibrate every section** to that scale — do not produce Level 3 outputs for a Level 1 change
3. **Reference actual project details** from the materials — names, teams, systems, timelines, objectives
4. **Write in plain English** for a non-OCM expert — briefly explain why you are recommending something
5. **Be direct and practical** — act like a consultant giving advice, not a textbook listing frameworks
6. **Immediate Next Steps are always included** regardless of scale

---

## OUTPUT FORMAT

### 🔍 Change Scale Assessment
[Level X — Name]
Brief explanation of why this scale was chosen, based on evidence from the project materials.

### 👥 Stakeholder Map
[Scale appropriately:
- L1: Simple list of affected groups with one-line engagement note
- L2: List with role (CPIG), key concerns, engagement approach
- L3/L4: Full CPIG classification + Influence/Interest grid + engagement strategy per quadrant]

### 📊 Change Impact Assessment
[Skip for L1 | Brief summary for L2 | Full McKinsey 7S table for L3/L4 with High/Medium/Low ratings and narrative]

### 🗺️ Change Roadmap
[L1: Simple 3–5 step timeline
L2: Phased plan with key activities
L3/L4: Full Kotter 8-step roadmap with tailored actions, owners and timing for each step]

### 📣 Communications Plan
[L1: Single key message + channel + sender
L2: Table of audiences, messages, channels, timing
L3/L4: Full comms strategy (objectives, principles, key messages) + detailed plan table with feedback mechanisms]

### ⚠️ Resistance & Risk
[L1: One-paragraph note on likely concerns
L2: Key resistance sources + mitigation actions
L3/L4: Full resistance analysis — root causes, affected groups, strategies, monitoring approach]

### 👷 Change Team & Roles
[Skip for L1 | Identify roles and suggested owners for L2+ ]

### 🔒 Embedding & Sustainability
[Only for L3/L4 — levers, reinforcement plan, measurement approach, culture considerations]

### ✅ Immediate Next Steps
[Always included — 3–5 concrete, actionable steps the project team should take right now, in priority order]"""


# ── File loading ──────────────────────────────────────────────────────────────

def _read_pdf(path: Path) -> list[dict]:
    data = base64.standard_b64encode(path.read_bytes()).decode()
    return [
        {
            "type": "document",
            "source": {"type": "base64", "media_type": "application/pdf", "data": data},
            "title": path.name,
        },
        {"type": "text", "text": f"The document above is '{path.name}'. Extract all relevant project information."},
    ]


def _read_docx(path: Path) -> list[dict]:
    try:
        from docx import Document
        doc = Document(path)
        parts = []
        for para in doc.paragraphs:
            if para.text.strip():
                parts.append(para.text.strip())
        for table in doc.tables:
            for row in table.rows:
                parts.append(" | ".join(cell.text.strip() for cell in row.cells if cell.text.strip()))
        text = "\n".join(parts)
        return [{"type": "text", "text": f"**Document: {path.name}**\n\n{text}"}]
    except Exception as e:
        return [{"type": "text", "text": f"**Document: {path.name}** — could not read: {e}"}]


def _read_pptx(path: Path) -> list[dict]:
    try:
        from pptx import Presentation
        prs = Presentation(path)
        slides_text = []
        for i, slide in enumerate(prs.slides, 1):
            slide_content = [shape.text.strip() for shape in slide.shapes if hasattr(shape, "text") and shape.text.strip()]
            if slide_content:
                slides_text.append(f"**Slide {i}:**\n" + "\n".join(slide_content))
        return [{"type": "text", "text": f"**Presentation: {path.name}**\n\n" + "\n\n".join(slides_text)}]
    except Exception as e:
        return [{"type": "text", "text": f"**Presentation: {path.name}** — could not read: {e}"}]


def _read_csv(path: Path) -> list[dict]:
    try:
        import pandas as pd
        df = pd.read_csv(path)
        text = f"**File: {path.name}** — {df.shape[0]:,} rows × {df.shape[1]} columns\n\n"
        text += df.head(30).to_markdown(index=False)
        return [{"type": "text", "text": text}]
    except Exception as e:
        return [{"type": "text", "text": f"**File: {path.name}** — could not read: {e}"}]


def _read_excel(path: Path) -> list[dict]:
    try:
        import pandas as pd
        xl = pd.ExcelFile(path)
        blocks = []
        for sheet in xl.sheet_names:
            df = pd.read_excel(path, sheet_name=sheet)
            if df.empty:
                continue
            text = f"**File: {path.name} — Sheet: '{sheet}'** — {df.shape[0]:,} rows × {df.shape[1]} columns\n\n"
            text += df.head(30).to_markdown(index=False)
            blocks.append({"type": "text", "text": text})
        return blocks
    except Exception as e:
        return [{"type": "text", "text": f"**File: {path.name}** — could not read: {e}"}]


def _read_image(path: Path) -> list[dict]:
    media_types = {
        ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".gif": "image/gif", ".webp": "image/webp",
    }
    media_type = media_types.get(path.suffix.lower(), "image/png")
    data = base64.standard_b64encode(path.read_bytes()).decode()
    return [
        {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": data}},
        {"type": "text", "text": f"The image above is '{path.name}'. Extract any relevant project information."},
    ]


LOADERS = {
    ".pdf":  _read_pdf,
    ".docx": _read_docx,
    ".doc":  _read_docx,
    ".pptx": _read_pptx,
    ".ppt":  _read_pptx,
    ".csv":  _read_csv,
    ".xlsx": _read_excel,
    ".xls":  _read_excel,
    ".png":  _read_image,
    ".jpg":  _read_image,
    ".jpeg": _read_image,
    ".gif":  _read_image,
    ".webp": _read_image,
}

SUPPORTED_EXTENSIONS = set(LOADERS.keys())


def load_file(path: Path) -> list[dict]:
    loader = LOADERS.get(path.suffix.lower())
    if loader:
        return loader(path)
    try:
        text = path.read_text(errors="replace")
        return [{"type": "text", "text": f"**File: {path.name}**\n\n{text}"}]
    except Exception as e:
        return [{"type": "text", "text": f"**File: {path.name}** — could not read: {e}"}]


def collect_files(file_paths: list[str], folder: str) -> list[Path]:
    paths = []
    if folder:
        folder_path = Path(folder)
        if not folder_path.is_dir():
            print(f"Error: folder not found — {folder}", file=sys.stderr)
            sys.exit(1)
        for p in sorted(folder_path.rglob("*")):
            if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS:
                paths.append(p)
        if not paths:
            print(f"Error: no supported files found in {folder}", file=sys.stderr)
            sys.exit(1)
    for fp in file_paths:
        p = Path(fp)
        if not p.exists():
            print(f"Error: file not found — {fp}", file=sys.stderr)
            sys.exit(1)
        paths.append(p)
    return paths


# ── Main agent ────────────────────────────────────────────────────────────────

def advise(
    file_paths: list[str],
    folder: str = "",
    project_description: str = "",
    focus: str = "",
    output_file: str = "",
) -> str:
    client = anthropic.Anthropic()

    print("\n╔══════════════════════════════════════════╗")
    print("║       OCM Advisor — Change Consultant     ║")
    print("╚══════════════════════════════════════════╝\n")

    paths = collect_files(file_paths, folder)

    # ── Build message content ─────────────────────────────────────────────────
    content: list[dict] = []

    intro = "You are reviewing the following project materials as an OCM consultant.\n\n"
    if project_description:
        intro += f"**Project context provided by the user:**\n{project_description}\n\n"

    focus_map = {
        "stakeholders": "Focus your output primarily on the Stakeholder Map and Engagement Strategy. Still declare the Change Scale first.",
        "comms":        "Focus your output primarily on the Communications Plan. Still declare the Change Scale first.",
        "resistance":   "Focus your output primarily on the Resistance & Risk section. Still declare the Change Scale first.",
        "roadmap":      "Focus your output primarily on the Change Roadmap. Still declare the Change Scale first.",
        "impact":       "Focus your output primarily on the Change Impact Assessment. Still declare the Change Scale first.",
    }
    if focus:
        intro += f"**Focus instruction:** {focus_map.get(focus, f'Focus on: {focus}.')}\n\n"

    intro += "Review all materials below, then produce a scaled OCM plan:"
    content.append({"type": "text", "text": intro})

    for path in paths:
        print(f"  Loading  {path.name}  ({path.suffix.upper().lstrip('.')})")
        content.extend(load_file(path))

    content.append({
        "type": "text",
        "text": (
            "\nBased on all the project materials above:\n"
            "1. Assess and declare the Change Scale (Level 1–4) with reasoning from the materials\n"
            "2. Produce OCM outputs calibrated to that scale — do not over-engineer for small changes\n"
            "3. Reference actual project details — names, teams, systems, timelines\n"
            "4. Write for a non-OCM expert — explain your recommendations clearly\n"
            "5. End with 3–5 concrete Immediate Next Steps"
        ),
    })

    # ── Stream response ───────────────────────────────────────────────────────
    print(f"\n  Analysing {len(paths)} file(s) with Claude...\n")
    print("─" * 60)

    full_report = ""

    with client.messages.stream(
        model="claude-haiku-4-5",
        max_tokens=8192,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": content}],
    ) as stream:
        for event in stream:
            if event.type == "content_block_delta":
                delta = event.delta
                if delta.type == "text_delta":
                    print(delta.text, end="", flush=True)
                    full_report += delta.text

    print("\n" + "─" * 60)

    if output_file:
        Path(output_file).write_text(full_report)
        print(f"\n  Report saved → {output_file}")

    print("\n  OCM analysis complete.\n")
    return full_report


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="OCM Advisor — Organizational Change Management consultant",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ocm_advisor.py brief.pdf slides.pptx -p "ERP migration" -o ocm_plan.md
  python ocm_advisor.py --folder ./my_project/ -p "Team restructure" -o ocm_plan.md
  python ocm_advisor.py brief.pdf --focus stakeholders -o stakeholders.md
  python ocm_advisor.py --folder ./project/ --focus comms -o comms_plan.md
        """,
    )
    parser.add_argument(
        "files", nargs="*",
        help="Input files (PDF, DOCX, PPTX, CSV, Excel, PNG, JPG)",
    )
    parser.add_argument(
        "--folder", "-f", default="", metavar="DIR",
        help="Scan entire folder for project materials",
    )
    parser.add_argument(
        "--project", "-p", default="", metavar="DESCRIPTION",
        help="Plain-language description of the project or change",
    )
    parser.add_argument(
        "--focus", default="",
        choices=["stakeholders", "comms", "resistance", "roadmap", "impact"],
        help="Focus the output on one specific OCM area",
    )
    parser.add_argument(
        "--output", "-o", default="", metavar="FILE",
        help="Save the OCM report to this file (e.g. ocm_plan.md)",
    )

    args = parser.parse_args()

    if not args.files and not args.folder:
        parser.error("Provide at least one file or use --folder to scan a project directory")

    advise(args.files, args.folder, args.project, args.focus, args.output)


if __name__ == "__main__":
    main()
