# Layer: HVAC

Air conditioning (split, cassette, ducted split, VRF), ventilation fans, smoke exhaust and stair pressurization ducting.

---

## 1. Scope
- Indoor and outdoor AC units and their refrigerant piping
- Pipe insulation
- Condensate drain piping
- Power and control cabling, conduit and cable tray for HVAC
- Ventilation and exhaust fans
- Ducting, flexible duct, grilles, diffusers, dampers
- Smoke exhaust and stair pressurization systems

## 2. Tag convention
- Indoor unit: `IU.[FLOOR].[NO]`
- Outdoor unit: `OU.[FLOOR].[NO]`, paired with its indoor unit number where the system is one to one
- Fan: `F.[FLOOR].[NO]`
- Shaft or riser: `SH.[ID]`

Record the governing unit count once in `Parameters` (`UNIT_COUNT`). When tender, quotation and final drawings show different counts, list all of them in `Decisions` with the governing one marked.

## 3. Parameters added

| Key | Meaning | Where the value comes from |
|---|---|---|
| `REFRIGERANT` | Refrigerant type | Unit specification |
| `PIPE_SIZE_TABLE` | Liquid and gas pipe size per unit capacity | Manufacturer installation manual |
| `VERT_ALLOW_CASSETTE` | Vertical allowance per pipe for ceiling cassette units | Shop drawing or site standard |
| `VERT_ALLOW_WALL` | Vertical allowance per pipe for wall-mounted units | Shop drawing or site standard |
| `PRECHARGE_LENGTH` | Pipe length covered by factory charge | Manufacturer manual |
| `WASTE_PIPE` | Waste factor for refrigerant pipe | Company standard |
| `WASTE_DUCT` | Waste factor for ducting | Company standard |
| `PIPE_ROLL_LENGTH` | Length per pipe roll | Supplier |
| `DRAIN_SIZE_BRANCH` / `DRAIN_SIZE_HEADER` | Drain pipe sizes | Specification |
| `TC_VOLT_TOL` | Allowed supply voltage deviation | Specification or manufacturer |
| `TC_CURRENT_TOL` | Allowed running current above nameplate | Specification or manufacturer |
| `TC_DELTA_T_MIN` | Minimum return minus supply air temperature | Specification or manufacturer |
| `TC_RUN_MIN` | Minimum running time before measuring | Specification |
| `TC_SAMPLE_PER_FLOOR` | Sample units measured per floor | Agreed with consultant |

## 4. Material categories
Main Equipment (only when supply is in our scope), Refrigerant Pipe, Refrigerant Fittings, Pipe Insulation, Drain and Fresh Air Pipe, Cable Conduit and Tray, Ducting and Flexible, Grilles and Diffusers, Ventilation Fans, Supports Brackets and Consumables.

## 5. Technical selection
1. Cooling load per room from the drawings and room use.
2. Unit type and capacity per room. Record in an equipment list with tags.
3. Compare at least two manufacturers on capacity match, price and delivery.
4. Pipe sizes per unit from `PIPE_SIZE_TABLE`. Maximum pipe size follows the largest unit capacity, not a generic table for larger systems.
5. Confirm refrigerant type matches the selected units.
6. Reconcile the equipment list against the shop drawings (unit count and capacity per tag) and record differences as Flags.

## 6. Takeoff rules

| Item | Unit | Rule |
|---|---|---|
| Refrigerant pipe | m | Per unit: horizontal route from indoor to outdoor unit measured on CAD, plus vertical allowance per pipe by unit type, multiplied by 2 (liquid and gas line), split by pipe diameter |
| Pipe insulation | m | Equal to refrigerant pipe length per diameter, sized to the pipe it covers |
| Drain pipe | m | Per unit to the nearest header, plus headers per floor, split by size |
| Power and control cable | m | Per unit route, split by cable type |
| Cable tray | m | Shared route length; record the sharing assumption in Source |
| Fans | unit | Count per drawing and schedule |
| Ducting | m2 or m | Per shaft and per floor, by size |
| Grilles, diffusers, dampers | unit | Count per drawing |

Use the copy of each floor plan whose labels match the governing equipment list when CAD files contain several copies. Units not yet drawn are estimated and FLAGGED.

## 7. Paired quantities
- Insulation length per diameter = refrigerant pipe length per diameter
- Liquid line length = gas line length per unit
- Outdoor unit count = indoor unit count for one-to-one systems
- Installed units per floor = units on the governing equipment list for that floor

## 8. Stage inspections
- Pipe route and supports before insulation
- Brazing and flare joints
- Pressure test with nitrogen, hold time and pressure per manufacturer
- Vacuum to the manufacturer level before charging
- Insulation complete with no gaps before ceiling close-up
- Drain slope and water test before ceiling close-up
- Nameplate check: installed unit capacity matches the tag

## 9. Testing and commissioning
**Every unit:** cooling, drain flow, remote and modes, noise and vibration. Result OK or NOT OK.

**Sample units** (`TC_SAMPLE_PER_FLOOR`, selected by the consultant): measure supply voltage, running current and air temperature difference after `TC_RUN_MIN`.

**Pass criteria:**
- Voltage within `TC_VOLT_TOL` of nominal
- Running current not above nameplate by more than `TC_CURRENT_TOL`
- Return minus supply air temperature at least `TC_DELTA_T_MIN`

**Forms:** criteria sheet, unit checklist, punch list, T&C minutes, training attendance.

Failed units go to `Punch List`, are fixed and retested on the same row.

**Ventilation, smoke exhaust and pressurization:** airflow per fan, pressure differential across stair doors, interlock with the fire alarm. Criteria from the specification.

## 10. Handover documents
- Equipment completeness handover (remotes, manuals, accessories per unit) with cover letter
- T&C and training minutes with attendance
- Warranty statement
- As-built piping and ducting drawings
- Equipment list with final tags and serial numbers

## 11. Common risks
- Unit count differs between tender, quotation and final drawings. Lock one count early and log the others.
- Wrong capacity installed at a tag. Check nameplates against the equipment list before ceiling close-up.
- Insulation bought without matching pipe quantities per diameter.
- Refrigerant pipe under-counted by measuring one line instead of liquid plus gas.
- Pipe oversized by using a sizing table meant for larger systems.
- Material bought for the whole project at once when floors are released one at a time. Buy per floor and carry leftover rolls forward.
- Field material requests that are internally inconsistent (implied length per unit differs by diameter). Check before ordering.
