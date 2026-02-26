# Google Sheets — gog CLI

> Read, write, and manage spreadsheet data via `gog sheets`.

## Quick Reference

| Action | Command |
|--------|---------|
| Read range | `gog sheets get <spreadsheetId> "Sheet1!A1:D10" --json --no-input` |
| Get metadata | `gog sheets metadata <spreadsheetId> --json --no-input` |
| Update cells | `gog sheets update <spreadsheetId> "Sheet1!A1:B2" "a\|b" "c\|d" --no-input` |
| Append row | `gog sheets append <spreadsheetId> "Sheet1!A:D" "val1\|val2\|val3\|val4" --no-input` |
| Clear range | `gog sheets clear <spreadsheetId> "Sheet1!A1:D10" --no-input` |
| Create sheet | `gog sheets create "Title" --json --no-input` |
| Export | `gog sheets export <spreadsheetId> --format=csv --no-input` |

All commands require: `GOG_ACCOUNT=dima@docare.io`

## Commands

### get (read)

Get values from a range.

```bash
GOG_ACCOUNT=dima@docare.io gog sheets get <spreadsheetId> "Sheet1!A1:D10" --json --no-input
```

Flags:
- `--dimension=STRING` — Major dimension: `ROWS` or `COLUMNS`
- `--render=STRING` — Value render: `FORMATTED_VALUE`, `UNFORMATTED_VALUE`, or `FORMULA`

### metadata (info)

Get spreadsheet metadata (title, sheets, dimensions).

```bash
GOG_ACCOUNT=dima@docare.io gog sheets metadata <spreadsheetId> --json --no-input
```

### update (edit)

Update values in a range. Values are pipe-separated cells, comma-separated rows.

```bash
# Update a single cell
GOG_ACCOUNT=dima@docare.io gog sheets update <spreadsheetId> "Sheet1!A1" "New Value" --no-input

# Update multiple cells (pipe = cell separator, space = row separator)
GOG_ACCOUNT=dima@docare.io gog sheets update <spreadsheetId> "Sheet1!A1:B2" "a|b" "c|d" --no-input

# Update from JSON
GOG_ACCOUNT=dima@docare.io gog sheets update <spreadsheetId> "Sheet1!A1:B2" \
  --values-json='[["a","b"],["c","d"]]' --no-input
```

Flags:
- `--input="USER_ENTERED"` — Value input: `RAW` or `USER_ENTERED` (interprets formulas)
- `--values-json=STRING` — Values as JSON 2D array
- `--copy-validation-from=STRING` — Copy data validation from range (e.g. `Sheet1!A2:D2`)

### append (add)

Append values to the end of a range.

```bash
GOG_ACCOUNT=dima@docare.io gog sheets append <spreadsheetId> "Sheet1!A:D" "val1|val2|val3|val4" --no-input
```

### clear

Clear values in a range.

```bash
GOG_ACCOUNT=dima@docare.io gog sheets clear <spreadsheetId> "Sheet1!A10:D20" --no-input
```

### create

Create a new spreadsheet.

```bash
GOG_ACCOUNT=dima@docare.io gog sheets create "Budget 2026" --json --no-input
```

### export

Export spreadsheet as PDF, XLSX, or CSV.

```bash
GOG_ACCOUNT=dima@docare.io gog sheets export <spreadsheetId> --format=csv --no-input
```

### Other Commands

| Command | Description |
|---------|-------------|
| `gog sheets copy <id> "Title"` | Duplicate spreadsheet |
| `gog sheets format <id> "A1:D1"` | Apply formatting |
| `gog sheets notes <id> "A1:A10"` | Get cell notes |

## Range Notation

| Range | Meaning |
|-------|---------|
| `Sheet1!A1:B10` | Specific range on Sheet1 |
| `Sheet1!A:A` | Entire column A on Sheet1 |
| `Sheet1!1:1` | Entire row 1 on Sheet1 |
| `Sheet1` | All data on Sheet1 |
| `A1:B10` | Range on default (first) sheet |

## Finding Spreadsheets

Use Google Drive to find spreadsheets by name.

```bash
# Search by name
GOG_ACCOUNT=dima@docare.io gog drive search "budget" --json --no-input

# Or filter by MIME type
GOG_ACCOUNT=dima@docare.io gog drive search "mimeType='application/vnd.google-apps.spreadsheet' and name contains 'budget'" --raw-query --json --no-input
```

## Common Workflows

### Read Spreadsheet Data

```bash
# 1. Find the spreadsheet
GOG_ACCOUNT=dima@docare.io gog drive search "Budget 2026" --json --no-input

# 2. Check structure (sheet names, dimensions)
GOG_ACCOUNT=dima@docare.io gog sheets metadata <spreadsheetId> --json --no-input

# 3. Read data
GOG_ACCOUNT=dima@docare.io gog sheets get <spreadsheetId> "Sheet1!A1:Z100" --json --no-input
```

### Add a Row

```bash
GOG_ACCOUNT=dima@docare.io gog sheets append <spreadsheetId> "Sheet1!A:D" "Item|100|USD|2026-02-20" --no-input
```

### Update a Cell

```bash
GOG_ACCOUNT=dima@docare.io gog sheets update <spreadsheetId> "Sheet1!B5" "Updated Value" --no-input
```

### Bulk Update with JSON

```bash
GOG_ACCOUNT=dima@docare.io gog sheets update <spreadsheetId> "Sheet1!A1:C3" \
  --values-json='[["Name","Amount","Date"],["Item A","100","2026-02-20"],["Item B","200","2026-02-21"]]' \
  --no-input
```

## Notes

- Spreadsheet ID is from the URL: `docs.google.com/spreadsheets/d/{ID}/edit`
- First row usually contains headers
- Use `USER_ENTERED` input option to interpret formulas (e.g. `=SUM(A1:A10)`)
- Use `--json --no-input` for all scripting
- Use `--select=field1,field2` to narrow JSON output
- Use `--results-only` to drop envelope fields
- Values use `|` as cell separator within a row
