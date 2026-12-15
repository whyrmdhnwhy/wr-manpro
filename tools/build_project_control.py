# Build the wr-manpro Project Control workbook (.xlsx).
# Usage: python3 build_project_control.py [output.xlsx] [--sample]
# Requires: openpyxl. Upload to Google Drive with conversion, then re-apply dropdowns, status colors, S-curve series and protection (see references/drive-setup.md).
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import LineChart, BarChart, Reference
from openpyxl.utils import get_column_letter as L

SAMPLE = "--sample" in sys.argv
OUT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "Project_Control.xlsx"

BLUE = PatternFill("solid", fgColor="2F4F6F")
YEL = PatternFill("solid", fgColor="FFF4C2")
GRN = PatternFill("solid", fgColor="DDEFD8")
PAPER = PatternFill("solid", fgColor="FAF7F0")
HF = Font(bold=True, color="FFFFFF")
RED = Font(color="C00000")
TITLE = Font(bold=True, size=14)
NOTE = Font(italic=True, color="666666")
thin = Side(style="thin", color="D0C8B8")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)

N = 200  # data rows per register
FIRST, LAST = 4, 4 + N - 1

wb = Workbook()
wb.remove(wb.active)

def sheet(name, title, note, headers, widths=None):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TITLE
    ws["A2"] = note; ws["A2"].font = NOTE
    for i, h in enumerate(headers, 1):
        c = ws.cell(3, i, h); c.fill = BLUE; c.font = HF
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(i)].width = (widths[i-1] if widths else 16)
    ws.freeze_panes = "A4"
    ws.sheet_properties.tabColor = "C9B99A"
    return ws

def inputs(ws, cols, rows=(FIRST, LAST)):
    for col in cols:
        for r in range(rows[0], rows[1] + 1):
            ws[f"{col}{r}"].fill = YEL

def formula(ws, col, tmpl, rows=(FIRST, LAST), fmt=None):
    for r in range(rows[0], rows[1] + 1):
        c = ws[f"{col}{r}"]; c.value = tmpl.format(r=r, p=r-1); c.font = RED
        if fmt: c.number_format = fmt

def dv(ws, col, listcol, rows=(FIRST, LAST)):
    v = DataValidation(type="list", formula1=f"=Lists!${listcol}$4:${listcol}$60", allow_blank=True)
    ws.add_data_validation(v); v.add(f"{col}{rows[0]}:{col}{rows[1]}")

MONEY = '#,##0;[Red]-#,##0'
PCT = '0.0%'
DATE = 'yyyy-mm-dd'

# ---------------- README
ws = wb.create_sheet("README")
ws.column_dimensions["A"].width = 110
lines = [
 ("[PROJECT_CODE] Project Control", TITLE),
 ("Source of truth for numbers and statuses. Built from the wr-manpro skill: github.com/whyrmdhnwhy/wr-manpro", NOTE),
 ("", None),
 ("Color code", Font(bold=True)),
 ("Red text = formula. Never type over it.", RED),
 ("Yellow fill = input cell.", None),
 ("Green fill = total row.  Blue fill = header.", None),
 ("", None),
 ("Tabs", Font(bold=True)),
 ("Parameters: project settings and thresholds. Lists: every dropdown. Budget: locked baseline per category.", None),
 ("Dashboard: formulas only. Registers: Flags, Decisions, Drawings, Takeoff, Materials, Purchases, Cost Report, Progress, Changes, Billing, Risks & Issues, Punch List.", None),
 ("", None),
 ("Who edits what", Font(bold=True)),
 ("Project manager: all tabs. Site: Progress (Actual %), Materials (Received, Installed), Punch List, Flags, Takeoff.", None),
 ("Finance: Purchases, Billing (dates, Amount Received, Status), Cost Report (ETC). Client: view only.", None),
 ("", None),
 ("Rules", Font(bold=True)),
 ("Category names come only from Lists. Missing data becomes a Flag. Budget changes only through approved Changes.", None),
 ("Never insert rows above row 4 or reorder Parameters rows 4 to 24: formulas depend on them.", None),
]
for i, (t, f) in enumerate(lines, 1):
    ws.cell(i, 1, t)
    if f: ws.cell(i, 1).font = f

# ---------------- Parameters
P = sheet("Parameters", "Parameters", "Yellow = input. Do not reorder rows 4 to 24. Add layer parameters below row 26.",
          ["Key", "Parameter", "Value", "Source", "Flag"], [22, 46, 22, 30, 30])
params = [
 ("PROJECT_CODE", "Project code", None, None),
 ("PROJECT_NAME", "Project name", None, None),
 ("CURRENCY", "Currency label", None, None),
 ("CONTRACT_VALUE", "Original contract value excl. tax", None, MONEY),
 ("TAX_RATE", "Tax rate (decimal)", None, PCT),
 ("DP_RATE", "Down payment rate (decimal)", None, PCT),
 ("RETENTION_RATE", "Retention rate (decimal)", None, PCT),
 ("START_DATE", "Contract start", None, DATE),
 ("FINISH_DATE", "Contract finish", None, DATE),
 ("DRAWING_REV", "Active drawing revision", None, None),
 ("UNIT_COUNT", "Governing unit or point count", None, None),
 ("SPI_AMBER", "SPI at or above this = green", 0.95, '0.00'),
 ("SPI_RED", "SPI below this = red", 0.85, '0.00'),
 ("CPI_AMBER", "CPI at or above this = green", 0.95, '0.00'),
 ("CPI_RED", "CPI below this = red", 0.85, '0.00'),
 ("MARGIN_MIN", "Minimum forecast margin (decimal)", None, PCT),
 ("RISK_HIGH", "Risk score at or above = High", 15, None),
 ("RISK_MED", "Risk score at or above = Medium", 8, None),
 ("PR_APPROVAL_LIMIT", "Payment request value needing owner approval", None, MONEY),
 ("CHECK_INTERVAL_DAYS", "Routine check interval (days)", None, None),
 ("DRIVE_ROOT", "Link to project Drive folder", None, None),
]
for i, (k, d, v, f) in enumerate(params, 4):
    P.cell(i, 1, k); P.cell(i, 2, d); c = P.cell(i, 3, v); c.fill = YEL
    if f: c.number_format = f
    if v is not None: P.cell(i, 4, "Default, adjust per project")
    P.cell(i, 4).fill = YEL; P.cell(i, 5).fill = YEL
P["A26"] = "LAYER: HVAC"; P["A26"].font = Font(bold=True)
layer = [("REFRIGERANT","Refrigerant type"),("PIPE_SIZE_TABLE","Pipe size per unit capacity (link to manual)"),
 ("VERT_ALLOW_CASSETTE","Vertical allowance per pipe, cassette"),("VERT_ALLOW_WALL","Vertical allowance per pipe, wall unit"),
 ("PRECHARGE_LENGTH","Pipe length covered by factory charge"),("WASTE_PIPE","Waste factor refrigerant pipe"),
 ("WASTE_DUCT","Waste factor ducting"),("PIPE_ROLL_LENGTH","Length per pipe roll"),
 ("DRAIN_SIZE_BRANCH","Drain pipe size, branch"),("DRAIN_SIZE_HEADER","Drain pipe size, header"),
 ("TC_VOLT_TOL","T&C voltage tolerance"),("TC_CURRENT_TOL","T&C current above nameplate"),
 ("TC_DELTA_T_MIN","T&C minimum return minus supply temp"),("TC_RUN_MIN","T&C minimum running time"),
 ("TC_SAMPLE_PER_FLOOR","T&C sample units per floor")]
for i, (k, d) in enumerate(layer, 27):
    P.cell(i, 1, k); P.cell(i, 2, d)
    for c in (3, 4, 5): P.cell(i, c).fill = YEL

# ---------------- Lists
lists = {
 "A": ("Categories", ["Main Equipment","Refrigerant Pipe","Refrigerant Fittings","Pipe Insulation","Drain and Fresh Air Pipe",
       "Cable Conduit and Tray","Ducting and Flexible","Grilles and Diffusers","Ventilation Fans","Supports Brackets and Consumables",
       "Installation Labour","Site Office and Store","Safety and PPE","Utilities and Cleaning","Mobilization and Demobilization",
       "Tools and Equipment","Engineering and Drafting","Project Staff","Overhead","Contingency"]),
 "B": ("Groups", ["Material","Labour","Preliminaries","Staff","Overhead","Contingency"]),
 "C": ("Payment Status", ["Paid","Unpaid","Partial","Down Payment","Advance","Reimbursement"]),
 "D": ("Check Flag", ["OK","Possible Duplicate","Check Category","Check Amount","Check Vendor","No Evidence"]),
 "E": ("File Status", ["[LOGGED]","[LOGGED] DUPLICATE","[MANUAL CHECK]"]),
 "F": ("Change Type", ["Addition","Omission"]),
 "G": ("Change Status", ["Draft","Submitted","Approved","Rejected"]),
 "H": ("Flag Status", ["Open","Answered","Closed"]),
 "I": ("Drawing Status", ["Tender","For Construction","Shop Drawing","As-built","Superseded"]),
 "J": ("Yes No", ["Yes","No"]),
 "K": ("Risk Type", ["Risk","Issue"]),
 "L": ("Item Status", ["Open","In Progress","Closed"]),
 "M": ("Punch Source", ["Internal QC","Client","Consultant","T&C"]),
 "N": ("Billing Status", ["Draft","Submitted","Paid"]),
}
Ls = sheet("Lists", "Lists", "Every dropdown reads from here. Edit values here only. Categories rows 4 to 60.",
           [v[0] for v in lists.values()], [30] + [18]*13)
groups = {"Main Equipment":"Material","Installation Labour":"Labour","Project Staff":"Staff","Overhead":"Overhead","Contingency":"Contingency"}
for col, (h, vals) in lists.items():
    for i, v in enumerate(vals, 4):
        Ls[f"{col}{i}"] = v
    for r in range(4, 61): Ls[f"{col}{r}"].fill = YEL

# ---------------- Budget (rows 4..60, total 62)
B = sheet("Budget", "Budget (locked baseline)", "Filled once at contract stage. Changed only through approved Changes.",
          ["Category", "Group", "Baseline Budget", "Source"], [34, 16, 20, 40])
cats = lists["A"][1]
def grp(c):
    if c in groups: return groups[c]
    if c in cats[:10]: return "Material"
    return "Preliminaries"
for i in range(4, 61):
    if i - 4 < len(cats):
        B[f"A{i}"] = cats[i-4]; B[f"B{i}"] = grp(cats[i-4])
    for c in "ABCD": B[f"{c}{i}"].fill = YEL
    B[f"C{i}"].number_format = MONEY
dv(B, "A", "A", (4, 60)); dv(B, "B", "B", (4, 60))
B["A62"] = "TOTAL"; B["C62"] = "=SUM(C4:C60)"
for c in "ABCD": B[f"{c}62"].fill = GRN; B[f"{c}62"].font = Font(bold=True)
B["C62"].number_format = MONEY

# ---------------- Flags
F = sheet("Flags", "Flags", "Every open question and missing data point.",
          ["No","Date Raised","Source","Question","Asked To","Answer","Status","Date Closed"], [6,12,26,50,16,40,12,12])
inputs(F, "ABCDEFGH"); dv(F, "G", "H")
# ---------------- Decisions
D = sheet("Decisions", "Decision Log", "Scope, time and cost decisions.",
          ["No","Date","Decision","Basis","Cost Impact","Time Impact (days)","Approved By","Link"], [6,12,50,36,16,12,16,30])
inputs(D, "ABCDEFGH")
# ---------------- Drawings
Dr = sheet("Drawings", "Drawing Register", "One drawing number has exactly one row with Governing = Yes.",
           ["Drawing No","Title","System","Floor / Zone","Revision","Date","Status","Governing","Link"], [16,36,14,12,10,12,16,10,30])
inputs(Dr, "ABCDEFGHI"); dv(Dr, "G", "I"); dv(Dr, "H", "J")
# ---------------- Takeoff (rows 4..2003)
TL = 2003
T = sheet("Takeoff", "Takeoff", "One row per tag per item. Item + Spec must match Materials.",
          ["Floor / Zone","Location","Tag","System","Item","Spec","Unit","Qty Horizontal","Qty Vertical","Multiplier","Net","Waste Factor","Gross","Source","Flag"],
          [10,18,12,12,22,14,8,12,12,10,12,10,12,26,20])
inputs(T, "ABCDEFGHIJLNO", (4, 303))
formula(T, "K", '=IF(AND(H{r}="",I{r}=""),"",(N(H{r})+N(I{r}))*IF(J{r}="",1,J{r}))', (4, TL), '#,##0.00')
formula(T, "M", '=IF(K{r}="","",K{r}*(1+N(L{r})))', (4, TL), '#,##0.00')
# ---------------- Materials
M = sheet("Materials", "Material Tracker", "Needed comes from Takeoff Gross. Negative Order Gap = short.",
          ["Item","Spec","Unit","Category","Needed","Ordered","Received","Installed","Stock","Order Gap","Status"], [24,14,8,28,12,12,12,12,12,12,10])
inputs(M, "ABCDFGH"); dv(M, "D", "A")
formula(M, "E", f'=IF(A{{r}}="","",SUMIFS(Takeoff!$M$4:$M${TL},Takeoff!$E$4:$E${TL},A{{r}},Takeoff!$F$4:$F${TL},B{{r}}))', fmt='#,##0.00')
formula(M, "I", '=IF(A{r}="","",N(G{r})-N(H{r}))', fmt='#,##0.00')
formula(M, "J", '=IF(A{r}="","",N(F{r})-N(E{r}))', fmt='#,##0.00')
formula(M, "K", '=IF(A{r}="","",IF(AND(N(E{r})=0,N(F{r})=0),"",IF(J{r}<0,"Short",IF(J{r}>0,"Excess","OK"))))')
# ---------------- Purchases (rows 4..1003)
PL = 1003
Pu = sheet("Purchases", "Purchases (commitments and payments)", "Every PO, payment request, wage and reimbursement. Category from Lists only.",
           ["No","Date","PR / PO No","Vendor / Payee","Description","Category","Commitment","Paid","Unpaid","Payment Status","Check Flag","File Status","Document Link","Notes"],
           [6,12,18,22,36,28,16,16,16,14,16,18,30,24])
inputs(Pu, "ABCDEFGHJKLMN", (4, 303))
for r in range(4, PL+1):
    for c in "GH": Pu[f"{c}{r}"].number_format = MONEY
formula(Pu, "I", '=IF(G{r}="","",G{r}-N(H{r}))', (4, PL), MONEY)
dv(Pu, "F", "A", (4, PL)); dv(Pu, "J", "C", (4, PL)); dv(Pu, "K", "D", (4, PL)); dv(Pu, "L", "E", (4, PL))
# ---------------- Changes
CL = 503
Ch = sheet("Changes", "Changes (variations)", "Value = Qty x Sell Rate, negative for Omission. Cost Impact feeds Cost Report when Approved.",
           ["No","Date","Description","Type","Category","Qty","Unit","Sell Rate","Value","Cost Impact","Basis","Status","Addendum No","Link"],
           [6,12,40,12,28,10,8,14,16,16,30,12,12,30])
inputs(Ch, "ABCDEFGHJKLMN", (4, CL))
formula(Ch, "I", '=IF(F{r}="","",F{r}*N(H{r})*IF(D{r}="Omission",-1,1))', (4, CL), MONEY)
for r in range(4, CL+1): Ch[f"J{r}"].number_format = MONEY; Ch[f"H{r}"].number_format = MONEY
dv(Ch, "D", "F", (4, CL)); dv(Ch, "E", "A", (4, CL)); dv(Ch, "L", "G", (4, CL))
# ---------------- Cost Report (rows 4..60 mirror Budget, total 62)
CR = sheet("Cost Report", "Cost Report", "One row per Budget category. Only ETC is input. Variance negative = overrun.",
           ["Category","Baseline","Approved Changes","Current Budget","Committed","Paid","Unpaid","ETC","EAC","Variance","% Committed"],
           [34,16,16,16,16,16,16,16,16,16,12])
rr = (4, 60)
formula(CR, "A", '=IF(Budget!A{r}="","",Budget!A{r})', rr)
formula(CR, "B", '=IF(A{r}="","",N(Budget!C{r}))', rr, MONEY)
formula(CR, "C", f'=IF(A{{r}}="","",SUMIFS(Changes!$J$4:$J${CL},Changes!$E$4:$E${CL},A{{r}},Changes!$L$4:$L${CL},"Approved"))', rr, MONEY)
formula(CR, "D", '=IF(A{r}="","",B{r}+C{r})', rr, MONEY)
formula(CR, "E", f'=IF(A{{r}}="","",SUMIFS(Purchases!$G$4:$G${PL},Purchases!$F$4:$F${PL},A{{r}}))', rr, MONEY)
formula(CR, "F", f'=IF(A{{r}}="","",SUMIFS(Purchases!$H$4:$H${PL},Purchases!$F$4:$F${PL},A{{r}}))', rr, MONEY)
formula(CR, "G", '=IF(A{r}="","",E{r}-F{r})', rr, MONEY)
inputs(CR, "H", rr)
for r in range(4, 61): CR[f"H{r}"].number_format = MONEY
formula(CR, "I", '=IF(A{r}="","",E{r}+N(H{r}))', rr, MONEY)
formula(CR, "J", '=IF(A{r}="","",D{r}-I{r})', rr, MONEY)
formula(CR, "K", '=IF(OR(A{r}="",N(D{r})=0),"",E{r}/D{r})', rr, PCT)
CR["A62"] = "TOTAL"
for c in "BCDEFGHIJ":
    CR[f"{c}62"] = f"=SUM({c}4:{c}60)"; CR[f"{c}62"].number_format = MONEY
CR["K62"] = '=IF(D62=0,"",E62/D62)'; CR["K62"].number_format = PCT
for c in "ABCDEFGHIJK": CR[f"{c}62"].fill = GRN; CR[f"{c}62"].font = Font(bold=True)
# ---------------- Progress (items 4..203, total 205; S-curve K:N rows 4..107)
Pg = sheet("Progress", "Progress", "Item table A:I (total row 205). S-curve table K:N. Actual Cumulative = total Weighted Actual at week end.",
           ["Item No","Work Item","Contract Value","Weight","Plan %","Actual %","Weighted Plan","Weighted Actual","Billed %","","Week","Week Ending","Plan Cumulative %","Actual Cumulative %"],
           [8,36,16,10,10,10,12,12,10,3,8,12,14,14])
inputs(Pg, "ABCEFI"); inputs(Pg, "KLMN", (4, 107))
for r in range(4, LAST+1):
    Pg[f"C{r}"].number_format = MONEY
    for c in "EFI": Pg[f"{c}{r}"].number_format = PCT
for r in range(4, 108):
    for c in "MN": Pg[f"{c}{r}"].number_format = PCT
    Pg[f"L{r}"].number_format = DATE
formula(Pg, "D", f'=IF(C{{r}}="","",C{{r}}/SUM($C$4:$C${LAST}))', fmt=PCT)
formula(Pg, "G", '=IF(D{r}="","",D{r}*N(E{r}))', fmt=PCT)
formula(Pg, "H", '=IF(D{r}="","",D{r}*N(F{r}))', fmt=PCT)
Pg["A205"] = "TOTAL"
Pg["C205"] = f"=SUM(C4:C{LAST})"; Pg["C205"].number_format = MONEY
for c in "DGH": Pg[f"{c}205"] = f"=SUM({c}4:{c}{LAST})"; Pg[f"{c}205"].number_format = PCT
for c in "ABCDEFGHI": Pg[f"{c}205"].fill = GRN; Pg[f"{c}205"].font = Font(bold=True)
# ---------------- Billing (rows 4..103)
BL = 103
CURCON = f'(N(Parameters!$C$7)+SUMIFS(Changes!$I$4:$I${CL},Changes!$L$4:$L${CL},"Approved"))'
Bi = sheet("Billing", "Billing Register", "Cumulative % recognized per term. DP and retention rates from Parameters. Override formulas for DP invoice or retention release rows and note it in Description.",
           ["Term","Description","Cumulative %","Cumulative Gross","This Claim Gross","DP Deduction","Retention","Net Before Tax","Tax","Invoice Total","Submitted","Paid Date","Amount Received","Status"],
           [8,30,12,16,16,14,14,16,14,16,12,12,16,12])
inputs(Bi, "ABCKLMN", (4, BL))
for r in range(4, BL+1):
    Bi[f"C{r}"].number_format = PCT; Bi[f"M{r}"].number_format = MONEY
    for c in "KL": Bi[f"{c}{r}"].number_format = DATE
formula(Bi, "D", '=IF(C{r}="","",C{r}*' + CURCON + ')', (4, BL), MONEY)
formula(Bi, "E", '=IF(C{r}="","",D{r}-N(D{p}))', (4, BL), MONEY)
formula(Bi, "F", '=IF(E{r}="","",E{r}*N(Parameters!$C$9))', (4, BL), MONEY)
formula(Bi, "G", '=IF(E{r}="","",E{r}*N(Parameters!$C$10))', (4, BL), MONEY)
formula(Bi, "H", '=IF(E{r}="","",E{r}-F{r}-G{r})', (4, BL), MONEY)
formula(Bi, "I", '=IF(H{r}="","",H{r}*N(Parameters!$C$8))', (4, BL), MONEY)
formula(Bi, "J", '=IF(H{r}="","",H{r}+I{r})', (4, BL), MONEY)
dv(Bi, "N", "N", (4, BL))
# ---------------- Risks & Issues
RL = 303
R = sheet("Risks & Issues", "Risks & Issues", "Score = Likelihood x Impact. Level thresholds from Parameters.",
          ["No","Type","Description","Likelihood (1-5)","Impact (1-5)","Score","Level","Mitigation / Action","Owner","Due","Status","Last Review"],
          [6,10,44,12,12,8,10,40,14,12,12,12])
inputs(R, "ABCDEHIJKL", (4, RL))
formula(R, "F", '=IF(OR(D{r}="",E{r}=""),"",D{r}*E{r})', (4, RL))
formula(R, "G", '=IF(F{r}="","",IF(F{r}>=Parameters!$C$20,"High",IF(F{r}>=Parameters!$C$21,"Medium","Low")))', (4, RL))
dv(R, "B", "K", (4, RL)); dv(R, "K", "L", (4, RL))
v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True)
R.add_data_validation(v); v.add(f"D4:E{RL}")
# ---------------- Punch List
Pl = sheet("Punch List", "Punch List", "Failed checks and defects until closed.",
           ["No","Location / Tag","Finding","Source","Owner","Raised","Due","Status","Closed Date","Photo Link"],
           [6,16,44,14,14,12,12,12,12,30])
inputs(Pl, "ABCDEFGHIJ", (4, 503)); dv(Pl, "D", "M", (4, 503)); dv(Pl, "H", "L", (4, 503))

# ---------------- Dashboard
Db = wb.create_sheet("Dashboard", 4)
Db.sheet_properties.tabColor = "8A6D3B"
Db.column_dimensions["A"].width = 30; Db.column_dimensions["B"].width = 20; Db.column_dimensions["C"].width = 12
Db.column_dimensions["D"].width = 3
Db.column_dimensions["E"].width = 30; Db.column_dimensions["F"].width = 20; Db.column_dimensions["G"].width = 12
Db["A1"] = '="Dashboard  |  "&IF(Parameters!C4="","[PROJECT_CODE]",Parameters!C4)&"  |  Drawing rev "&IF(Parameters!C13="","-",Parameters!C13)'
Db["A1"].font = TITLE
Db["A2"] = "Formulas only. Do not type here. Thresholds from Parameters."; Db["A2"].font = NOTE

def block(col, row, title, items):
    lc, vc, sc = col, chr(ord(col)+1), chr(ord(col)+2)
    c = Db[f"{lc}{row}"]; c.value = title; c.fill = BLUE; c.font = HF
    Db[f"{vc}{row}"].fill = BLUE; Db[f"{sc}{row}"].fill = BLUE
    refs = {}
    for i, (key, label, f, fmt) in enumerate(items, row+1):
        Db[f"{lc}{i}"] = label
        cell = Db[f"{vc}{i}"]; cell.value = f; cell.font = RED
        if fmt: cell.number_format = fmt
        for x in (lc, vc, sc): Db[f"{x}{i}"].border = BOX; Db[f"{x}{i}"].fill = PAPER
        refs[key] = f"{vc}{i}"
    return refs, row + len(items) + 2

# A. Contract
a, nr = block("A", 4, "A. CONTRACT AND MARGIN", [
 ("orig","Original Contract","=N(Parameters!C7)",MONEY),
 ("var","Approved Variations",f'=SUMIFS(Changes!I4:I{CL},Changes!L4:L{CL},"Approved")',MONEY),
 ("cur","Current Contract",None,MONEY),
 ("bud","Current Budget","='Cost Report'!D62",MONEY),
 ("eac","EAC","='Cost Report'!I62",MONEY),
 ("pm","Planned Margin",None,MONEY),
 ("fm","Forecast Margin",None,MONEY),
 ("fmp","Forecast Margin %",None,PCT),
])
Db[a["cur"]] = f"={a['orig']}+{a['var']}"
Db[a["pm"]] = f"={a['cur']}-{a['bud']}"
Db[a["fm"]] = f"={a['cur']}-{a['eac']}"
Db[a["fmp"]] = f'=IF({a["cur"]}=0,"",{a["fm"]}/{a["cur"]})'
Db["C"+a["fmp"][1:]] = f'=IF(OR({a["fmp"]}="",Parameters!C19=""),"",IF({a["fmp"]}<Parameters!C19,"RED","GREEN"))'
statuses = ["C"+a["fmp"][1:]]

# B. Schedule
b, nr2 = block("A", nr, "B. SCHEDULE", [
 ("te","Time Elapsed %",'=IF(OR(Parameters!C11="",Parameters!C12=""),"",MAX(0,MIN(1,(TODAY()-Parameters!C11)/(Parameters!C12-Parameters!C11))))',PCT),
 ("pl","Plan %","=Progress!G205",PCT),
 ("ac","Actual %","=Progress!H205",PCT),
 ("dev","Deviation",None,PCT),
 ("spi","SPI",None,'0.00'),
])
Db[b["dev"]] = f"={b['ac']}-{b['pl']}"
Db[b["spi"]] = f'=IF(N({b["pl"]})=0,"",{b["ac"]}/{b["pl"]})'
s = "C"+b["spi"][1:]
Db[s] = f'=IF({b["spi"]}="","",IF({b["spi"]}>=Parameters!C15,"GREEN",IF({b["spi"]}>=Parameters!C16,"AMBER","RED")))'
statuses.append(s)

# C. Cost
c_, nr3 = block("A", nr2, "C. COST", [
 ("com","Committed","='Cost Report'!E62",MONEY),
 ("paid","Paid","='Cost Report'!F62",MONEY),
 ("ev","Earned Value",None,MONEY),
 ("cpi","CPI (approx.)",None,'0.00'),
 ("ob","Categories over budget","=COUNTIF('Cost Report'!J4:J60,\"<0\")",None),
])
Db[c_["ev"]] = f"=N({b['ac']})*{a['bud']}"
Db[c_["cpi"]] = f'=IF({c_["com"]}=0,"",{c_["ev"]}/{c_["com"]})'
s = "C"+c_["cpi"][1:]
Db[s] = f'=IF({c_["cpi"]}="","",IF({c_["cpi"]}>=Parameters!C17,"GREEN",IF({c_["cpi"]}>=Parameters!C18,"AMBER","RED")))'
statuses.append(s)

# D. Cash (right column)
d, nr4 = block("E", 4, "D. CASH", [
 ("in","Cash In",f"=SUM(Billing!M4:M{BL})",MONEY),
 ("out","Cash Out",f"=SUM(Purchases!H4:H{PL})",MONEY),
 ("bal","Balance",None,MONEY),
 ("pay","Payables",f"=SUM(Purchases!I4:I{PL})",MONEY),
 ("rec","Receivables",f'=SUMIFS(Billing!J4:J{BL},Billing!N4:N{BL},"Submitted")-SUMIFS(Billing!M4:M{BL},Billing!N4:N{BL},"Submitted")',MONEY),
])
Db[d["bal"]] = f"={d['in']}-{d['out']}"
# E. Billing
e, nr5 = block("E", nr4, "E. BILLING", [
 ("sub","Terms Submitted",f'=COUNTIF(Billing!N4:N{BL},"Submitted")',None),
 ("pd","Terms Paid",f'=COUNTIF(Billing!N4:N{BL},"Paid")',None),
 ("ret","Retention Held",f"=SUM(Billing!G4:G{BL})",MONEY),
 ("lc","Last Claimed %",f"=MAX(Billing!C4:C{BL})",PCT),
])
# F. Changes
f_, nr6 = block("E", nr5, "F. CHANGES (count | value)", [
 (st, st, f'=COUNTIF(Changes!L4:L{CL},"{st}")', None) for st in ["Draft","Submitted","Approved","Rejected"]
])
for st in ["Draft","Submitted","Approved","Rejected"]:
    rw = f_[st][1:]
    Db[f"G{rw}"] = f'=SUMIFS(Changes!I4:I{CL},Changes!L4:L{CL},"{st}")'; Db[f"G{rw}"].number_format = MONEY; Db[f"G{rw}"].font = RED
Db.column_dimensions["G"].width = 16
# G. Control
g, nr7 = block("E", nr6, "G. CONTROL", [
 ("fl","Open Flags",'=COUNTIF(Flags!G4:G1000,"Open")',None),
 ("hr","High Risks Open",f'=COUNTIFS(\'Risks & Issues\'!G4:G{RL},"High",\'Risks & Issues\'!K4:K{RL},"<>Closed")',None),
 ("pu","Open Punch Items",'=COUNTIFS(\'Punch List\'!C4:C503,"<>",\'Punch List\'!H4:H503,"<>Closed")',None),
 ("ms","Materials Short",'=COUNTIF(Materials!K4:K203,"Short")',None),
 ("pc","Purchases to Check",f'=COUNTIFS(Purchases!K4:K{PL},"<>OK",Purchases!K4:K{PL},"<>")',None),
])
for k in ("fl","hr","pu","ms","pc"):
    sc = "G"+g[k][1:]
    Db[sc] = f'=IF({g[k]}>0,"AMBER","GREEN")'; statuses.append(sc)

for sc in statuses:
    Db.conditional_formatting.add(sc, CellIsRule(operator="equal", formula=['"GREEN"'], fill=PatternFill("solid", fgColor="B7E1A1")))
    Db.conditional_formatting.add(sc, CellIsRule(operator="equal", formula=['"AMBER"'], fill=PatternFill("solid", fgColor="FFD966")))
    Db.conditional_formatting.add(sc, CellIsRule(operator="equal", formula=['"RED"'], fill=PatternFill("solid", fgColor="F4A6A6")))
    Db[sc].alignment = Alignment(horizontal="center"); Db[sc].font = Font(bold=True)

# Charts
lc = LineChart(); lc.title = "S-curve"; lc.y_axis.title = "Cumulative %"; lc.x_axis.title = "Week"
lc.y_axis.number_format = '0%'; lc.height = 8; lc.width = 16
data = Reference(Pg, min_col=13, max_col=14, min_row=3, max_row=107)
lc.add_data(data, titles_from_data=True); lc.set_categories(Reference(Pg, min_col=11, min_row=4, max_row=107))
Db.add_chart(lc, f"A{max(nr3, nr7)+1}")
bc = BarChart(); bc.title = "Current Budget vs EAC by category"; bc.type = "bar"; bc.height = 12; bc.width = 16
bc.add_data(Reference(CR, min_col=4, max_col=4, min_row=3, max_row=60), titles_from_data=True)
bc.add_data(Reference(CR, min_col=9, max_col=9, min_row=3, max_row=60), titles_from_data=True)
bc.set_categories(Reference(CR, min_col=1, min_row=4, max_row=60))
Db.add_chart(bc, f"E{max(nr3, nr7)+1}")

# ---------------- sample data for testing only
if SAMPLE:
    P["C7"] = 1000000; P["C8"] = 0.11; P["C9"] = 0.2; P["C10"] = 0.05; P["C19"] = 0.1
    import datetime as dt
    P["C11"] = dt.date(2026, 1, 1); P["C12"] = dt.date(2026, 12, 31)
    B["C4"] = 300000; B["C5"] = 200000; B["C14"] = 200000
    T.append  # noop
    for r, row in enumerate([("1","A","IU.1.1","AC","Refrigerant Pipe","1/4",'m',5,2,2,None,0.1),
                             ("1","B","IU.1.2","AC","Refrigerant Pipe","1/4",'m',3,None,2,None,0.1)], 4):
        for c, v in zip("ABCDEFGHIJ", row[:10]): T[f"{c}{r}"] = v
        T[f"L{r}"] = row[11]
    M["A4"] = "Refrigerant Pipe"; M["B4"] = "1/4"; M["F4"] = 20; M["G4"] = 18; M["H4"] = 10
    Pu["F4"] = "Refrigerant Pipe"; Pu["G4"] = 250000; Pu["H4"] = 200000; Pu["K4"] = "OK"
    Pu["F5"] = "Main Equipment"; Pu["G5"] = 280000; Pu["H5"] = 280000; Pu["K5"] = "Check Amount"
    Ch["D4"] = "Addition"; Ch["E4"] = "Refrigerant Pipe"; Ch["F4"] = 10; Ch["H4"] = 5000; Ch["J4"] = 30000; Ch["L4"] = "Approved"
    Ch["D5"] = "Omission"; Ch["F5"] = 2; Ch["H5"] = 1000; Ch["L5"] = "Submitted"
    CR["H5"] = 10000
    Pg["C4"] = 600000; Pg["C5"] = 400000; Pg["E4"] = 0.5; Pg["F4"] = 0.4; Pg["E5"] = 0.2; Pg["F5"] = 0.25
    Pg["K4"] = 1; Pg["M4"] = 0.1; Pg["N4"] = 0.08; Pg["K5"] = 2; Pg["M5"] = 0.3; Pg["N5"] = 0.26
    Bi["C4"] = 0.3; Bi["N4"] = "Paid"; Bi["M4"] = 250000; Bi["C5"] = 0.5; Bi["N5"] = "Submitted"
    R["D4"] = 4; R["E4"] = 4; R["K4"] = "Open"; R["C4"] = "x"
    Pl["C4"] = "leak"; Pl["H4"] = "Open"
    F["G4"] = "Open"

wb.save(OUT)
print("saved", OUT)
