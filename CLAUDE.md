# OCM Advisor

An AI-powered Organizational Change Management consultant that reviews project materials and produces a scaled OCM plan calibrated to the actual size and complexity of the change.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Analyse specific files
python ocm_advisor.py brief.pdf slides.pptx -p "ERP migration" -o ocm_plan.md

# Scan an entire project folder
python ocm_advisor.py --folder ./my_project/ -p "Team restructure" -o ocm_plan.md

# Focus on one OCM area
python ocm_advisor.py brief.pdf --focus stakeholders -o stakeholders.md
python ocm_advisor.py --folder ./project/ --focus comms -o comms_plan.md
```

## Focus options
- `stakeholders` — Stakeholder map and engagement strategy
- `comms`        — Communications plan
- `resistance`   — Resistance and risk analysis
- `roadmap`      — Change roadmap (Kotter 8-step where appropriate)
- `impact`       — Change impact assessment (McKinsey 7S)

## Supported file types
PDF, DOCX, DOC, PPTX, PPT, CSV, XLSX, XLS, PNG, JPG, JPEG, GIF, WEBP

## How it works

1. Reads all project materials from files or a folder
2. Assesses the **Change Scale** (Level 1–4) from the content:
   - **Level 1 — Minor**: Small tweak, one team, short timeframe
   - **Level 2 — Moderate**: One department, weeks to months
   - **Level 3 — Significant**: Multi-team, months-long programme
   - **Level 4 — Transformational**: Org-wide, multi-year
3. Produces OCM outputs **calibrated to that scale** — no over-engineering for small changes
4. References actual project details from the materials

## Output sections (scaled to change level)
- Change Scale Assessment
- Stakeholder Map
- Change Impact Assessment
- Change Roadmap
- Communications Plan
- Resistance & Risk
- Change Team & Roles
- Embedding & Sustainability (L3/L4 only)
- Immediate Next Steps (always)

## Model
Currently using `claude-haiku-4-5` (Tier 1 account).

To upgrade to Sonnet/Opus once account reaches higher tier:
```bash
sed -i '' 's/claude-haiku-4-5/claude-sonnet-4-6/' ocm_advisor.py
```
