# Dashboard

The `Dashboard` tab is formulas only. Nobody types on it. If a block shows zero, either the source register is empty or the block is not used on this project; fill the register or remove the block (ground rule 9).

Thresholds come from `Parameters`. Nothing is hard-coded.

## Blocks

### A. Contract and margin
| Metric | Formula |
|---|---|
| Original Contract | `CONTRACT_VALUE` |
| Approved Variations | `SUMIFS(Changes Value, Changes Status, "Approved")` |
| Current Contract | Original + Approved Variations |
| Current Budget | Cost Report total Current Budget |
| EAC | Cost Report total EAC |
| Planned Margin | Current Contract - Current Budget |
| Forecast Margin | Current Contract - EAC |
| Forecast Margin % | Forecast Margin / Current Contract |

Status: red if Forecast Margin % < `MARGIN_MIN`.

### B. Schedule
| Metric | Formula |
|---|---|
| Time Elapsed % | `(TODAY - START_DATE) / (FINISH_DATE - START_DATE)`, capped 0 to 100% |
| Plan % | Progress total Weighted Plan |
| Actual % | Progress total Weighted Actual |
| Deviation | Actual % - Plan % |
| SPI | Actual % / Plan % |

Status: green if SPI >= `SPI_AMBER`, amber if >= `SPI_RED`, else red.

### C. Cost
| Metric | Formula |
|---|---|
| Committed | Cost Report total Committed |
| Paid | Cost Report total Paid |
| Earned Value | Actual % x Current Budget |
| CPI (approx.) | Earned Value / Committed |
| Categories over budget | count of Cost Report rows with Variance < 0 |

CPI here is an approximation: committed cost includes orders not yet installed, so CPI reads low early in the project. Use it as a trend, not an absolute.

Status: green if CPI >= `CPI_AMBER`, amber if >= `CPI_RED`, else red.

### D. Cash
| Metric | Formula |
|---|---|
| Cash In | Billing total Amount Received |
| Cash Out | Purchases total Paid |
| Balance | Cash In - Cash Out |
| Payables | Purchases total Unpaid |
| Receivables | Billing Invoice Total where Status = Submitted, minus Amount Received on those rows |

### E. Billing
| Metric | Formula |
|---|---|
| Terms Submitted | count Status = Submitted |
| Terms Paid | count Status = Paid |
| Retention Held | Billing total Retention |
| Last Claimed % | max Cumulative % |

### F. Changes
Count and value by status: Draft, Submitted, Approved, Rejected.

### G. Control
| Metric | Formula |
|---|---|
| Open Flags | count Flags Status = Open |
| High Risks Open | count Risks Level = High and Status not Closed |
| Open Punch Items | count Punch Status not Closed |
| Materials Short | count Materials Status = Short |
| Purchases to Check | count Purchases Check Flag not OK and not blank |

## Charts
1. **S-curve:** Plan Cumulative % and Actual Cumulative % by week, from the Progress S-curve table.
2. **Cost by category:** Current Budget against EAC per category, from Cost Report.

## Review rhythm
- Weekly: blocks B, G
- Monthly: all blocks
- Before every client meeting: A, B, E, F
