---
name: wr-manpro
description: Construction and MEP project management system from tender to handover and retention release. Use when setting up a new project, organizing project folders, building estimates, controlling cost and purchases, preparing payment requests, tracking progress and billing, handling variations, closing a final account, running testing and commissioning, or auditing project files for consistency. Generic for any contractor, with technical layers (HVAC included) for discipline-specific rules.
---

# wr-manpro: Project Management System

A working system for running a construction or MEP project from tender to retention release. The core is discipline-neutral. Discipline rules (how to take off, test and hand over a specific system) live in `layers/`.

Read this file first. Load the reference files only when the task needs them:

| File | Load when |
|---|---|
| `references/registers.md` | Creating or editing any register, log or tracker |
| `references/dashboard.md` | Building or reviewing the project dashboard |
| `references/drive-setup.md` | Setting up a project on Google Drive, or creating the Project Control workbook |
| `layers/<discipline>.md` | Any technical work: selection, takeoff, QC, testing, handover for that discipline |
| `templates/README.md` | Adding or using document templates |

---

## 1. Ground rules

These rules apply to every phase and every file.

1. **One source of numbers.** Each project has one Project Control workbook. Contract value, budget, commitments, progress and billing live there. Other files either link to it or state that they copied from it and when.
2. **One list of categories.** Cost categories, statuses and other dropdown values come from the `Lists` tab only. Never retype a category name in another file.
3. **Key figures are recorded once.** Unit or point count, contract value, active drawing revision and contract dates are recorded in `Parameters`. If more than one version of a figure exists, record all of them, state which one governs and why, and log the decision.
4. **No guessing.** Missing or unreadable data becomes a FLAG and the value stays empty. Collect all open questions into one list and ask them together.
5. **Every number has a source.** Document, page or sheet, floor or zone, tag.
6. **Latest drawing revision only.** State the revision used on every output.
7. **Draft until approved.** Anything that leaves the team (letters, invoices, minutes, handover documents, quotations) stays DRAFT until the project owner approves it.
8. **Every change is logged.** Scope, time and cost changes go to the Decision Log. Any budget increase must point to the variation or addendum that justifies it.
9. **Use it or remove it.** Every dashboard block and report that exists must be filled. If a part of the system is not used on this project, remove it instead of leaving zeros.
10. **Nothing in the project root.** Unsorted files go to `98_INBOX`. Files from other projects never stay in this project's folders.
11. **One governing version per document.** Superseded versions and backups go to `99_ARCHIVE`. Working folders hold only the current version.
12. **Separate net from allowance.** Quantities are recorded net. Waste factors and unit conversions come from `Parameters`, never from memory.

---

## 2. Parameters

Filled during setup (Phase 0). Stored in the `Parameters` tab. Every value has a source or is FLAGGED.

- Project code, project name, location
- Our role: main contractor, subcontractor (name of main contractor), or supplier
- Executing entity and its bank account for payments
- Client, consultant or construction manager (MK), main contractor
- Contracts: number of contracts (for example supply and installation as separate contracts), value, tax rate, down payment, payment terms, retention rate, defects liability period, penalties
- Contract start, contract finish, key milestone dates
- Active drawing revision
- Systems in scope and the technical layer(s) to load
- Waste factors and unit conversions (length per roll, length per bar, and so on)
- Location factor, overhead and profit rate
- Tag convention
- Approval thresholds: payment request value, purchase order value, schedule deviation tolerance, minimum margin
- Payment request number format: `NNN/[ENTITY]-[CODE]/[MM]/[YYYY]`
- Routine check interval
- Dashboard thresholds (green, amber, red)
- Links: Drive root folder, Project Control workbook

---

## 3. Folder structure

```
[PROJECT-CODE]/
├─ 00_REGISTER       Project Control workbook, charter, organization chart, RACI
├─ 01_CONTRACT       tender documents, negotiation minutes, contracts, addenda, client BOQ, agreed rationalized BOQ
├─ 02_DRAWINGS       PDFs by floor and system
│  ├─ CAD            source drawing files
│  ├─ SHOP DRAWING
│  └─ AS-BUILT
├─ 03_ESTIMATE       technical selection, takeoff, unit price analysis, cost build-up, quotation and attachments
├─ 04_PROCUREMENT    RFQs, vendor quotations, purchase orders, delivery orders, delivery notes
│  └─ SUPPLY         only when there is a separate supply contract
├─ 05_EXECUTION      schedule, method statement, installation checklists, measurement, daily and weekly reports
│  └─ SITE STORE     stock cards, material requests, tool register, safety documents
├─ 06_FINANCE        cash flow, cash reconciliation, progress claims, invoices, retention claims
│  ├─ PAYMENT FINAL      final payment requests with receipts
│  └─ PAYMENT PENDING    payment requests not yet final
├─ 07_VARIATION-FA   variation claims, omission records, addenda, final account
│  └─ FA MEETING PACK
├─ 08_HANDOVER       testing and commissioning, punch list, handover minutes, warranties, O&M manuals, PHO, BAST, FHO
├─ 09_CORRESPONDENCE letters in and out, work orders, employment agreements, meeting minutes
├─ 98_INBOX          unsorted files
└─ 99_ARCHIVE        superseded versions and dated backups
```

The `SUPPLY` subfolder and any second execution stream exist only when the project context needs them, for example when equipment supply and installation are under separate contracts.

### File naming

`[CODE]_[TYPE]_[Description]_[YYYYMMDD]_v[N]`

Every revision increases N. The old version moves to `99_ARCHIVE`.

Exception for payment requests: `PR NNN Description.pdf`.

### File status prefixes

Status prefixes mark files in `06_FINANCE/PAYMENT FINAL`. The definitions below are provisional. Confirm them with the project owner at the next routine check, then update this table if needed.

| Prefix | Meaning |
|---|---|
| `[LOGGED]` | Recorded in the Purchases register |
| `[LOGGED] DUPLICATE` | Recorded, and this file is a copy of one already logged |
| `[MANUAL CHECK]` | Needs a person to verify before it can be treated as final |

### Spreadsheet color code

| Color | Meaning |
|---|---|
| Red text | Linked or calculated from the source of numbers. Never type over it |
| Yellow fill | Input cell |
| Green fill | Total or subtotal row |
| Blue fill | Header |

---

## 4. Phases and gates

Each phase lists input, steps, output and a gate. The next phase does not start until the gate passes. Indonesian practice terms are used where they are the industry standard (see README glossary).

### Phase 0. Setup
- **Steps:** create folders, create the Project Control workbook (`references/drive-setup.md`), fill `Parameters`, set up `Lists`, load the technical layer(s).
- **Output:** folder tree, Project Control workbook.
- **Gate:** `Parameters` complete, or every gap recorded in `Flags`.

### Phase 1. Drawings, estimate, quotation
- **Input:** tender drawings, client BOQ, specifications.
- **Steps:** register drawings, technical selection (layer), takeoff per tag per floor, unit price analysis, cost build-up, compare client BOQ volume against drawing volume, prepare quotation.
- **Output:** `03_ESTIMATE` files, quotation with attachments.
- **Gate:** quotation approved internally.

### Phase 2. Contract and baseline
- **Steps:** negotiation minutes, contract, rationalized BOQ, mutual check at start (MC-0) to align BOQ with site and drawings, lock contract figures into `Budget`, summarize obligations (payment terms, retention, penalties, defects period).
- **Output:** signed contract, locked `Budget`.
- **Gate:** baseline locked: scope, value, schedule.

### Phase 3. Kick-off
- **Output:** kick-off presentation, project charter, organization chart and RACI, risk register, master schedule and weekly detail schedule, work orders for subcontractors or foremen, staff agreements.
- **Gate:** kick-off held with minutes.

### Phase 4. Procurement
- **Steps:** RFQ, compare vendors, purchase order, delivery order or delivery note, receive and record in stock, reconcile received against contract.
- **Gate:** specification approved before purchase.

### Phase 5. Execution
- **Steps:** method statement, installation checklist per tag, daily report, weekly measurement, site store control (in, daily issue, balance), stage inspections (layer).
- **Output:** weekly actual progress to `Progress` and `Dashboard`.

### Phase 6. Running finance
- **Payment requests:** receipt or invoice, confirm items and prices, payment request PDF, move to `PAYMENT FINAL`, log in `Purchases`, add status prefix.
- **Cost control:** commitment, actual paid and unpaid per category; payables and receivables; findings and follow-up.
- **Billing:** joint measurement, progress claim (progress minutes and attachments), invoice.
- **Cash reconciliation:** cash book against `Purchases` at every routine check.
- **Gate:** progress verified before it is billed.

### Phase 7. Variation and final account
- **Steps:** variation claims (additions) and omission records with item detail, addendum, final takeoff per tag, mutual check at completion (MC-100), recap against BOQ, FA meeting pack (presentation, detail, claim position sheet, internal notes, outstanding work checklist), FA minutes.
- **Gate:** FA minutes signed.

### Phase 8. Handover and retention
- **Steps:** testing and commissioning per layer criteria, punch list, T&C and training minutes, equipment completeness handover and cover letter, warranty statement, as-built drawings, O&M manuals, provisional handover (PHO, BAST), defects liability period, final handover (FHO), retention claim, lessons learned, archive.
- **Gate:** PHO and FHO release retention.

---

## 5. Cadence

| When | Activity | Output |
|---|---|---|
| Daily | Daily report (weather, manpower, equipment, material in and out, work by area, issues, safety, photos), store issues, incoming payment requests | Daily report, stock card |
| Weekly | Physical progress measurement, S-curve update (plan against actual), 2 to 3 week lookahead with percent plan complete (PPC) for last week, update `Purchases` and `Dashboard`, review issues, weekly meeting with minutes | Weekly report, dashboard |
| Every 2 weeks | Review `Risks & Issues`, review submittals and RFIs | Updated registers |
| Monthly | Cost report (budget, committed, actual, ETC, EAC, variance), cash flow forecast, cash reconciliation, monthly report to client | Cost report, monthly report |
| Each payment term | Joint measurement, progress claim with attachments, invoice, tax invoice | Claim pack |
| Each event | Variation, drawing change, letter, decision | `Changes`, `Decisions`, letter |
| Milestone | MC-0, MC-100, T&C, PHO, FHO | Minutes for each |
| Routine check (interval in `Parameters`) | Confirm file status prefixes, review open flags, run the consistency audit | Updated `Flags` |

---

## 6. Registers

Twelve core registers live as tabs in the Project Control workbook. Full column specifications, dropdowns and formulas are in `references/registers.md`.

1. Flags
2. Decisions
3. Drawings
4. Takeoff
5. Materials
6. Purchases
7. Cost Report
8. Progress
9. Changes
10. Billing
11. Risks & Issues
12. Punch List

Optional registers: Submittals and RFIs, Transmittals, Final Account recap, Stock cards, Tool register.

---

## 7. Consistency audit

Run when asked, and at every routine check. Report findings as a list; change nothing without approval.

- `Budget` totals equal the locked baseline plus approved `Changes`
- Category names in every register match `Lists` exactly
- Key figures (unit count, contract value, drawing revision) match across all files
- Every budget increase has a linked change or addendum
- No files in the project root, no duplicate versions in working folders, nothing from other projects in `98_INBOX`
- Dashboard blocks are populated, not zero
- Every payment request in `PAYMENT FINAL` has a matching row in `Purchases`, and every row has a document link
- Materials: received is not below installed, and needed matches `Takeoff`

---

## 8. How Claude works with this skill

- **Session start:** read `Parameters`, open `Flags` and the last entries of `Decisions`. State in two or three lines: project, active drawing revision, current phase, open flags.
- **If the Project Control workbook does not exist:** run Phase 0 first.
- **Output:** show results in chat first. Create or change files only when the user explicitly asks.
- **Final folders:** only final documents go into final folders (`PAYMENT FINAL`, signed minutes, approved drawings).
- **Payment requests:** confirm items, prices and recipient account before producing the PDF. Recalculate totals from the receipt. Flag unclear handwriting and assumed account numbers.
- **Questions:** batch all open questions into one list.
- **Layers:** when the work touches a discipline, load its layer file and follow it. If no layer exists for that discipline, say so and work from the core rules only.

---

## 9. Templates

Document templates are listed here once added. See `templates/README.md` for how to add one.

| Template | Phase | Use |
|---|---|---|
| (none yet) | | |
