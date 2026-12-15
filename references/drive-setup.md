# Google Drive setup

Google Drive is the shared source of truth. Documents live in the Drive folder tree. Numbers and statuses live in one Google Sheet: `[CODE] Project Control`.

## Why one workbook
Links between separate Google Sheets need `IMPORTRANGE`, which is slow and breaks easily. Keeping every register and the dashboard in one workbook keeps formulas simple and gives everyone one place to look.

The estimate stays a separate file in `03_ESTIMATE` because unit price analysis and takeoff build-up are heavy. When the baseline is locked (Phase 2), the budget per category is copied into the `Budget` tab. From that point the Project Control workbook is the source of numbers.

## Setup steps

### With Google Drive tools available
1. Ask for the project code, project name and the parent folder in Drive.
2. Create the folder tree from `SKILL.md` section 3 under `[PROJECT-CODE]/`. Skip `04_PROCUREMENT/SUPPLY` unless there is a separate supply contract.
3. Create the Project Control workbook in `00_REGISTER` with the tabs in this order:
   `README`, `Parameters`, `Lists`, `Budget`, `Dashboard`, `Flags`, `Decisions`, `Drawings`, `Takeoff`, `Materials`, `Purchases`, `Cost Report`, `Progress`, `Changes`, `Billing`, `Risks & Issues`, `Punch List`.
4. Build each tab from `references/registers.md` and the dashboard from `references/dashboard.md`: headers, input colors, formulas, dropdowns from `Lists`.
5. Load the technical layer and add its material categories to `Lists` Categories and its parameters below the required block in `Parameters`.
6. Write the folder link and workbook link into `Parameters` (`DRIVE_ROOT`).
7. Report what was created, with links, and list the `Parameters` still empty as Flags.

### Without Google Drive tools
Build the same workbook as `.xlsx` with identical tabs, then tell the user to upload it to Drive with "Convert uploads to Google Docs editor format" turned on. Provide the folder tree as a list they can create.

### Building from .xlsx
A workbook built in `.xlsx` and converted on upload keeps formulas, data validation and conditional formatting. Charts usually convert but may need restyling. After conversion, check that dropdowns still read from `Lists`.

## Roles and protection

| Role | Edit rights |
|---|---|
| Project manager | All tabs |
| Site team | Progress (Actual %), Materials (Received, Installed), Punch List, Flags, Takeoff |
| Finance | Purchases, Billing (dates, Amount Received, Status), Cost Report (ETC) |
| Client or viewer | View only, or a separate shared copy of Dashboard |

Protect every formula column and the whole `Dashboard`, `Lists` and `Parameters` tabs (editable by project manager only). Version history in Drive replaces manual dated backups.

## Working offline
Install Google Drive for Desktop so the folder tree also appears on the laptop. Large CAD files can stay there and sync.

## Sharing
- Share the root project folder, not individual files, so new documents inherit access.
- Never share the internal FA notes or cost build-up with the client. Keep client-facing documents in clearly named files.
