# Google Drive — gog CLI

> Search files, list folders, download content, and upload files via `gog drive`.

## Quick Reference

| Action | Command |
|--------|---------|
| Full-text search | `gog drive search "query" --json --no-input` |
| List folder | `gog drive ls --parent=<folderId> --json --no-input` |
| Get file metadata | `gog drive get <fileId> --json --no-input` |
| Download file | `gog drive download <fileId> --out=./file.pdf --no-input` |
| Upload file | `gog drive upload ./file.pdf --json --no-input` |
| Create folder | `gog drive mkdir "Folder Name" --json --no-input` |

All commands require: `GOG_ACCOUNT=dima@docare.io`

## Commands

### search

Full-text search across Drive. Searches file names and content.

```bash
GOG_ACCOUNT=dima@docare.io gog drive search "Q4 report" --max=10 --json --no-input
```

Flags:
- `--max=20` — Max results
- `--page=STRING` — Page token for pagination
- `--raw-query` — Treat query as Drive query language (pass through)
- `--[no-]all-drives` — Include shared drives (default: true)

For advanced queries, use `--raw-query`:
```bash
GOG_ACCOUNT=dima@docare.io gog drive search "name contains 'budget' and mimeType='application/vnd.google-apps.spreadsheet'" --raw-query --json --no-input
```

### ls (list)

List files in a folder.

```bash
# List root folder
GOG_ACCOUNT=dima@docare.io gog drive ls --json --no-input

# List specific folder
GOG_ACCOUNT=dima@docare.io gog drive ls --parent=<folderId> --max=50 --json --no-input
```

Flags:
- `--parent=STRING` — Folder ID (default: root)
- `--max=20` — Max results
- `--query=STRING` — Drive query filter
- `--[no-]all-drives` — Include shared drives

### get

Get file metadata (name, type, size, modified date, permissions).

```bash
GOG_ACCOUNT=dima@docare.io gog drive get <fileId> --json --no-input
```

### download

Download a file. Exports Google Docs formats automatically.

```bash
# Download to specific path
GOG_ACCOUNT=dima@docare.io gog drive download <fileId> --out=./report.pdf --no-input

# Export Google Doc as text
GOG_ACCOUNT=dima@docare.io gog drive download <fileId> --format=txt --out=./doc.txt --no-input
```

Flags:
- `--out=STRING` — Output file path (default: gog config dir)
- `--format=STRING` — Export format for Google Docs: `pdf`, `csv`, `xlsx`, `pptx`, `txt`, `png`, `docx`

### upload

Upload a file to Drive.

```bash
# Upload to root
GOG_ACCOUNT=dima@docare.io gog drive upload ./report.pdf --json --no-input

# Upload to specific folder
GOG_ACCOUNT=dima@docare.io gog drive upload ./report.pdf --parent=<folderId> --json --no-input

# Upload and convert to Google Doc
GOG_ACCOUNT=dima@docare.io gog drive upload ./doc.md --convert-to=doc --json --no-input
```

Flags:
- `--name=STRING` — Override filename
- `--parent=STRING` — Destination folder ID
- `--replace=STRING` — Replace existing file by ID (preserves link/permissions)
- `--mime-type=STRING` — Override MIME type
- `--convert` — Auto-convert to native Google format
- `--convert-to=STRING` — Convert to specific format: `doc`, `sheet`, `slides`

### mkdir

Create a folder.

```bash
GOG_ACCOUNT=dima@docare.io gog drive mkdir "Project Files" --parent=<folderId> --json --no-input
```

### Other Commands

| Command | Description |
|---------|-------------|
| `gog drive copy <fileId> "New Name"` | Copy a file |
| `gog drive delete <fileId>` | Move to trash |
| `gog drive move <fileId> --parent=<folderId>` | Move to folder |
| `gog drive rename <fileId> "New Name"` | Rename file |
| `gog drive share <fileId>` | Share a file |
| `gog drive url <fileId>` | Print web URL |
| `gog drive permissions <fileId>` | List permissions |

## Drive Search Query Syntax (for --raw-query)

| Query | Example |
|-------|---------|
| By name | `name contains 'report'` |
| By type | `mimeType = 'application/vnd.google-apps.document'` |
| By folder | `'<folderId>' in parents` |
| Full text | `fullText contains 'budget'` |
| Modified after | `modifiedTime > '2026-01-01'` |
| Combine | `name contains 'Q4' and mimeType = 'application/pdf'` |

## MIME Types

| Type | MIME |
|------|------|
| Google Doc | `application/vnd.google-apps.document` |
| Google Sheet | `application/vnd.google-apps.spreadsheet` |
| Google Slides | `application/vnd.google-apps.presentation` |
| Folder | `application/vnd.google-apps.folder` |
| PDF | `application/pdf` |

## Common Workflows

### Find and Read a Document

```bash
# 1. Search Drive
GOG_ACCOUNT=dima@docare.io gog drive search "meeting notes" --json --no-input

# 2. For Google Docs, read content via Docs API:
GOG_ACCOUNT=dima@docare.io gog docs cat <docId> --no-input

# 3. For other files, download:
GOG_ACCOUNT=dima@docare.io gog drive download <fileId> --out=./file.pdf --no-input
```

### Upload and Share

```bash
# 1. Upload
GOG_ACCOUNT=dima@docare.io gog drive upload ./deck.pdf --parent=<folderId> --json --no-input

# 2. Share
GOG_ACCOUNT=dima@docare.io gog drive share <fileId> --json --no-input
```

## Notes

- File IDs are long alphanumeric strings from the URL
- For Google Docs/Sheets content, use `gog docs cat` or `gog sheets get` instead of download
- Use `--json --no-input` for all scripting
- Use `--select=field1,field2` to narrow JSON output
- Use `--results-only` to drop envelope fields
