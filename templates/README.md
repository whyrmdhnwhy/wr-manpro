# Templates

This folder is intentionally empty. It holds blank, ready-to-use documents that follow the skill: forms, letters, minutes, checklists.

## What belongs here
- Blank forms and letters used in one of the phases (for example a payment request form, daily report, handover minutes, warranty statement)
- No project names, company names, brand names, logos or project figures
- Placeholders in `[BRACKETS]`, for example `[PROJECT_NAME]`, `[CLIENT]`, `[DATE]`

## How to add a template
1. Create a subfolder per phase if it does not exist:
   `0-setup`, `1-estimate`, `2-contract`, `3-kickoff`, `4-procurement`, `5-execution`, `6-finance`, `7-variation-fa`, `8-handover`, `9-correspondence`.
2. Name the file `[TYPE]_[Description]_TEMPLATE.[ext]`, for example `MIN_Handover_TEMPLATE.docx`.
3. Use only `[BRACKETS]` placeholders. Any value that comes from the project must match a key in `Parameters` (see `references/registers.md`), for example `[PROJECT_CODE]`, `[CONTRACT_VALUE]`.
4. If the template feeds a register, add a note at the top of the file: which register and which columns it fills.
5. Add one row to the Templates table in `SKILL.md` section 9:

   | Template | Phase | Use |
   |---|---|---|
   | `8-handover/MIN_Handover_TEMPLATE.docx` | 8 | Provisional handover minutes |

6. If the template is discipline-specific, put it under `templates/<phase>/<discipline>/` and mention it in the layer file's Handover or T&C section.

## How Claude uses templates
When a phase step needs a document, Claude checks the Templates table first. If a template exists, Claude fills the placeholders from `Parameters` and the registers, flags any placeholder it cannot fill, and keeps the output as DRAFT until approved. If none exists, Claude drafts the document from the core rules and offers to save a cleaned, placeholder-only copy here.
