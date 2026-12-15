# wr-manpro

A project management skill for construction and MEP contractors, from tender to retention release. Built from a real installation project and stripped of every project-specific name and figure.

It gives an AI assistant (or a project team) one way to run every project:

- one folder structure
- one Project Control workbook on Google Drive as the source of truth, with 12 registers and a live dashboard
- phases with gates, from estimate to final handover
- a cadence (daily, weekly, monthly, per payment term)
- a consistency audit that catches mismatched figures before they reach the client
- technical layers for discipline rules (HVAC included)

## Contents

```
wr-manpro/
├─ SKILL.md                core rules, folders, phases, cadence
├─ references/
│  ├─ registers.md         columns, dropdowns, formulas for every tab
│  ├─ dashboard.md         dashboard metrics and thresholds
│  └─ drive-setup.md       Google Drive setup, roles, protection
├─ tools/
│  └─ build_project_control.py   builds the Project Control workbook (.xlsx)
├─ layers/
│  ├─ _TEMPLATE.md         skeleton for a new discipline layer
│  └─ hvac.md              HVAC layer
└─ templates/
   └─ README.md            how to add document templates
```

## Install

**Claude (claude.ai or desktop):** download this repository as a ZIP, keep the `wr-manpro` folder as the root, and upload it as a skill in Settings, Capabilities, Skills.

**Claude Code:** clone into your skills folder:
```
git clone https://github.com/whyrmdhnwhy/wr-manpro ~/.claude/skills/wr-manpro
```

**Any other assistant:** paste `SKILL.md` into the project instructions and attach the `references` and `layers` files as knowledge.

## Quick start
1. Ask: "Set up a new project with wr-manpro." The assistant asks for the project code, name and Drive folder, then creates the folder tree and the Project Control workbook.
2. Fill `Parameters`. Anything you do not know yet becomes a Flag.
3. Lock the budget at contract stage.
4. Work through the phases. Ask for the consistency audit at every routine check.

## Adding a discipline
Copy `layers/_TEMPLATE.md` to `layers/<discipline>.md` and fill all sections. Keep technical values as parameters, not numbers.

## Glossary
Indonesian construction terms kept as-is because they are the industry standard:

| Term | Meaning |
|---|---|
| BOQ | Bill of quantities |
| Rasionalisasi | Rationalized BOQ agreed with the client after award |
| MC-0 / MC-100 | Mutual check at start and at completion: joint measurement that adjusts BOQ to site and to as-built |
| Opname | Joint progress measurement |
| Termin | Payment term or progress claim |
| BAP / BAPP | Progress minutes and progress payment minutes |
| MK | Construction manager or supervising consultant |
| PHO | Provisional hand over |
| FHO | Final hand over, after the defects liability period |
| BAST | Handover minutes (Berita Acara Serah Terima) |
| Retensi | Retention held from each claim, released after handover |
| RFP / PR | Payment request |
| T&C | Testing and commissioning |

## License
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). You may use, share and adapt this work for non-commercial purposes with attribution. Commercial use requires permission from the author.
