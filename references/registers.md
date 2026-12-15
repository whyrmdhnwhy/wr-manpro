# Registers

All registers are tabs in one workbook: `[CODE] Project Control`. This file defines every tab: columns, which cells are input, which are formulas, and which dropdowns apply.

Conventions:
- **Input** columns are yellow. **Formula** columns are protected and use red text.
- **Dropdown** means data validation from a named column in the `Lists` tab.
- Row 1 is a title, row 2 a one-line instruction, row 3 the header. Data starts at row 4.
- Dates use ISO format `YYYY-MM-DD`.
- Money has no currency symbol in the cell; the currency is set once in `Parameters`.

---

## Support tabs

### README
What the workbook is, who edits which tab, color code, link to the skill.

### Parameters
| Column | Type | Notes |
|---|---|---|
| Key | fixed | Short code used by formulas, for example `CONTRACT_VALUE` |
| Parameter | fixed | Plain description |
| Value | input | The value |
| Source | input | Document and page |
| Flag | input | Note if missing or uncertain |

Required keys (formulas depend on their row positions, so do not reorder):

| Key | Meaning |
|---|---|
| `PROJECT_CODE` | Project code |
| `PROJECT_NAME` | Project name |
| `CURRENCY` | Currency label |
| `CONTRACT_VALUE` | Original contract value, excluding tax |
| `TAX_RATE` | Tax rate as a decimal |
| `DP_RATE` | Down payment rate as a decimal |
| `RETENTION_RATE` | Retention rate as a decimal |
| `START_DATE` | Contract start |
| `FINISH_DATE` | Contract finish |
| `DRAWING_REV` | Active drawing revision |
| `UNIT_COUNT` | Governing unit or point count |
| `SPI_AMBER` / `SPI_RED` | Schedule performance thresholds |
| `CPI_AMBER` / `CPI_RED` | Cost performance thresholds |
| `MARGIN_MIN` | Minimum acceptable forecast margin as a decimal |
| `RISK_HIGH` / `RISK_MED` | Risk score thresholds |
| `PR_APPROVAL_LIMIT` | Payment request value that needs owner approval |
| `CHECK_INTERVAL_DAYS` | Routine check interval |
| `DRIVE_ROOT` | Link to the project Drive folder |

Further rows below the required block are free: role, entities, client, consultant, waste factors, unit conversions, layer parameters.

### Lists
One column per dropdown. Every dropdown in the workbook reads from here.

| List | Default values |
|---|---|
| Categories | Defined per project. Material categories come from the technical layer; the non-material categories below are the default |
| Groups | Material, Labour, Preliminaries, Staff, Overhead, Contingency |
| Payment Status | Paid, Unpaid, Partial, Down Payment, Advance, Reimbursement |
| Check Flag | OK, Possible Duplicate, Check Category, Check Amount, Check Vendor, No Evidence |
| File Status | (blank), [LOGGED], [LOGGED] DUPLICATE, [MANUAL CHECK] |
| Change Type | Addition, Omission |
| Change Status | Draft, Submitted, Approved, Rejected |
| Flag Status | Open, Answered, Closed |
| Drawing Status | Tender, For Construction, Shop Drawing, As-built, Superseded |
| Yes No | Yes, No |
| Risk Type | Risk, Issue |
| Item Status | Open, In Progress, Closed |
| Punch Source | Internal QC, Client, Consultant, T&C |
| Billing Status | Draft, Submitted, Paid |

Default non-material categories: Installation Labour, Site Office and Store, Safety and PPE, Utilities and Cleaning, Mobilization and Demobilization, Tools and Equipment, Engineering and Drafting, Project Staff, Overhead, Contingency.

### Budget
The locked baseline. Filled once at Phase 2 from the estimate. Changed only through approved `Changes`.

| Column | Type | Notes |
|---|---|---|
| Category | dropdown | From `Lists` Categories |
| Group | dropdown | From `Lists` Groups |
| Baseline Budget | input | Locked at Phase 2 |
| Source | input | Estimate file and sheet |

Total row at the bottom.

---

## Core registers

### 1. Flags
Every open question and missing data point.

| Column | Type |
|---|---|
| No | input |
| Date Raised | input |
| Source | input (document, sheet, tag) |
| Question | input |
| Asked To | input |
| Answer | input |
| Status | dropdown Flag Status |
| Date Closed | input |

### 2. Decisions
| Column | Type |
|---|---|
| No | input |
| Date | input |
| Decision | input |
| Basis | input |
| Cost Impact | input |
| Time Impact (days) | input |
| Approved By | input |
| Link | input |

### 3. Drawings
| Column | Type |
|---|---|
| Drawing No | input |
| Title | input |
| System | input |
| Floor / Zone | input |
| Revision | input |
| Date | input |
| Status | dropdown Drawing Status |
| Governing | dropdown Yes No |
| Link | input |

Rule: one drawing number has exactly one row with Governing = Yes.

### 4. Takeoff
One row per tag per item. Layer files define how each item is measured.

| Column | Type | Formula |
|---|---|---|
| Floor / Zone | input | |
| Location | input | |
| Tag | input | |
| System | input | |
| Item | input | Must match `Materials` Item |
| Spec | input | Must match `Materials` Spec |
| Unit | input | |
| Qty Horizontal | input | |
| Qty Vertical | input | |
| Multiplier | input | Default 1. Example: 2 when a run needs two parallel lines |
| Net | formula | `(Qty Horizontal + Qty Vertical) x Multiplier` |
| Waste Factor | input | Decimal, taken from `Parameters` |
| Gross | formula | `Net x (1 + Waste Factor)` |
| Source | input | Drawing no, revision, sheet |
| Flag | input | |

### 5. Materials
From needed to installed. One row per Item + Spec.

| Column | Type | Formula |
|---|---|---|
| Item | input | |
| Spec | input | |
| Unit | input | |
| Category | dropdown | |
| Needed | formula | `SUMIFS(Takeoff Gross, Takeoff Item, Item, Takeoff Spec, Spec)` |
| Ordered | input | |
| Received | input | |
| Installed | input | |
| Stock | formula | `Received - Installed` |
| Order Gap | formula | `Ordered - Needed` (negative = short) |
| Status | formula | `Short` if Order Gap < 0, `Excess` if > 0, else `OK`. Blank when Needed and Ordered are both empty |

### 6. Purchases
Every commitment: purchase orders, payment requests, wages, reimbursements.

| Column | Type | Formula |
|---|---|---|
| No | input | |
| Date | input | |
| PR / PO No | input | |
| Vendor / Payee | input | |
| Description | input | |
| Category | dropdown | |
| Commitment | input | Full value of the order or invoice |
| Paid | input | Cash actually out |
| Unpaid | formula | `Commitment - Paid` |
| Payment Status | dropdown | |
| Check Flag | dropdown | |
| File Status | dropdown | |
| Document Link | input | |
| Notes | input | |

### 7. Cost Report
One row per category. Everything except ETC is a formula.

| Column | Type | Formula |
|---|---|---|
| Category | formula | Mirrors `Budget` |
| Baseline | formula | From `Budget` |
| Approved Changes | formula | `SUMIFS(Changes Cost Impact, Changes Category, Category, Changes Status, "Approved")` |
| Current Budget | formula | `Baseline + Approved Changes` |
| Committed | formula | `SUMIFS(Purchases Commitment, Purchases Category, Category)` |
| Paid | formula | `SUMIFS(Purchases Paid, ...)` |
| Unpaid | formula | `Committed - Paid` |
| ETC | input | Estimated cost still to commit |
| EAC | formula | `Committed + ETC` |
| Variance | formula | `Current Budget - EAC` (negative = overrun) |
| % Committed | formula | `Committed / Current Budget` |

### 8. Progress
Weighted physical progress, plus the S-curve table.

Item table:

| Column | Type | Formula |
|---|---|---|
| Item No | input | |
| Work Item | input | |
| Contract Value | input | From contract BOQ |
| Weight | formula | `Contract Value / total Contract Value` |
| Plan % | input | Planned completion to date |
| Actual % | input | Measured completion |
| Weighted Plan | formula | `Weight x Plan %` |
| Weighted Actual | formula | `Weight x Actual %` |
| Billed % | input | Progress already claimed |

S-curve table, beside the item table:

| Column | Type |
|---|---|
| Week | input |
| Week Ending | input |
| Plan Cumulative % | input (from schedule) |
| Actual Cumulative % | input (copy of total Weighted Actual at week end) |

### 9. Changes
Variations to the client contract and their cost effect.

| Column | Type | Formula |
|---|---|---|
| No | input | |
| Date | input | |
| Description | input | |
| Type | dropdown Change Type | |
| Category | dropdown | Cost category affected |
| Qty | input | |
| Unit | input | |
| Sell Rate | input | Rate charged to client |
| Value | formula | `Qty x Sell Rate`, negative for Omission |
| Cost Impact | input | Budget change for this item, negative for Omission |
| Basis | input | Instruction, drawing, minutes |
| Status | dropdown Change Status | |
| Addendum No | input | |
| Link | input | |

### 10. Billing
| Column | Type | Formula |
|---|---|---|
| Term | input | |
| Description | input | |
| Cumulative % | input | Progress recognized to date |
| Cumulative Gross | formula | `Cumulative % x Current Contract Value` |
| This Claim Gross | formula | `Cumulative Gross - previous row Cumulative Gross` |
| DP Deduction | formula | `This Claim Gross x DP_RATE` |
| Retention | formula | `This Claim Gross x RETENTION_RATE` |
| Net Before Tax | formula | `This Claim Gross - DP Deduction - Retention` |
| Tax | formula | `Net Before Tax x TAX_RATE` |
| Invoice Total | formula | `Net Before Tax + Tax` |
| Submitted | input | Date |
| Paid Date | input | |
| Amount Received | input | |
| Status | dropdown Billing Status | |

Down payment invoice and retention release are added as their own rows with the formula columns overwritten and a note in Description.

### 11. Risks & Issues
| Column | Type | Formula |
|---|---|---|
| No | input | |
| Type | dropdown Risk Type | |
| Description | input | |
| Likelihood (1-5) | input | |
| Impact (1-5) | input | |
| Score | formula | `Likelihood x Impact` |
| Level | formula | High if Score >= `RISK_HIGH`, Medium if >= `RISK_MED`, else Low |
| Mitigation / Action | input | |
| Owner | input | |
| Due | input | |
| Status | dropdown Item Status | |
| Last Review | input | |

### 12. Punch List
| Column | Type |
|---|---|
| No | input |
| Location / Tag | input |
| Finding | input |
| Source | dropdown Punch Source |
| Owner | input |
| Raised | input |
| Due | input |
| Status | dropdown Item Status |
| Closed Date | input |
| Photo Link | input |

---

## Optional registers

| Register | Columns |
|---|---|
| Submittals and RFIs | No, Type (Submittal or RFI), Subject, Sent, Response Due, Response, Status, Link |
| Transmittals | No, Date, To, Documents, Purpose, Received By |
| Final Account recap | Item, Spec, Unit, BOQ, Final Net, Allowance, Purchased, Diff vs BOQ, Diff vs Purchased, Status, Notes |
| Stock card | Date, Item, In, Out, Balance, Reference |
| Tool register | Tool, Qty, Value, Location, Holder, Condition |

Add optional registers as extra tabs only when the project uses them (ground rule 9).
