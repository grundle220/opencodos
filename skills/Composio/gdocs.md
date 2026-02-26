# Google Docs — gog CLI

> Read, create, and edit Google Docs via `gog docs`.

## Quick Reference

| Action | Command |
|--------|---------|
| Read doc as text | `gog docs cat <docId> --no-input` |
| Get doc metadata | `gog docs info <docId> --json --no-input` |
| Create doc | `gog docs create "Title" --json --no-input` |
| Create from file | `gog docs create "Title" --file=./content.md --json --no-input` |
| Write content | `gog docs write <docId> "content" --no-input` |
| Insert text | `gog docs insert <docId> "text" --no-input` |
| Find and replace | `gog docs find-replace <docId> "old" "new" --no-input` |
| Export doc | `gog docs export <docId> --format=pdf --no-input` |

All commands require: `GOG_ACCOUNT=dima@docare.io`

## Commands

### cat (read)

Print a Google Doc as plain text. Best way to read document content.

```bash
GOG_ACCOUNT=dima@docare.io gog docs cat <docId> --no-input
```

Flags:
- `--max-bytes=2000000` — Max bytes to read (0 = unlimited)
- `--tab=STRING` — Read specific tab by title or ID
- `--all-tabs` — Show all tabs with headers

### info (get)

Get document metadata (title, ID, revision info).

```bash
GOG_ACCOUNT=dima@docare.io gog docs info <docId> --json --no-input
```

### create

Create a new Google Doc.

```bash
# Empty doc
GOG_ACCOUNT=dima@docare.io gog docs create "Meeting Notes" --json --no-input

# From markdown file
GOG_ACCOUNT=dima@docare.io gog docs create "Meeting Notes" --file=./notes.md --json --no-input

# In specific folder
GOG_ACCOUNT=dima@docare.io gog docs create "Meeting Notes" --parent=<folderId> --json --no-input
```

Flags:
- `--parent=STRING` — Destination folder ID
- `--file=STRING` — Markdown file to import

### write

Write content to a Google Doc (replaces existing content).

```bash
GOG_ACCOUNT=dima@docare.io gog docs write <docId> "New content here" --no-input
```

### insert

Insert text at a specific position.

```bash
GOG_ACCOUNT=dima@docare.io gog docs insert <docId> "Inserted text" --no-input
```

### find-replace

Find and replace text in a document.

```bash
GOG_ACCOUNT=dima@docare.io gog docs find-replace <docId> "old text" "new text" --no-input
```

### export

Export a Google Doc to another format.

```bash
GOG_ACCOUNT=dima@docare.io gog docs export <docId> --format=pdf --out=./doc.pdf --no-input
```

Formats: `pdf`, `docx`, `txt`

### Other Commands

| Command | Description |
|---------|-------------|
| `gog docs copy <docId> "New Title"` | Duplicate a doc |
| `gog docs delete <docId>` | Delete text range (requires `--start` and `--end`) |
| `gog docs update <docId>` | Update content |
| `gog docs list-tabs <docId>` | List all tabs in a doc |
| `gog docs comments list <docId>` | List comments |

## Finding Documents

Google Docs has no built-in search. Use Google Drive to find docs first, then read via Docs.

```bash
# 1. Search Drive for Google Docs matching a query
GOG_ACCOUNT=dima@docare.io gog drive search "meeting notes" --raw-query --json --no-input

# Or search with mime type filter:
GOG_ACCOUNT=dima@docare.io gog drive search "mimeType='application/vnd.google-apps.document' and name contains 'meeting'" --raw-query --json --no-input

# 2. Read the doc content
GOG_ACCOUNT=dima@docare.io gog docs cat <docId> --no-input
```

## Common Workflows

### Read a Document

```bash
# If you have the doc ID (from URL: docs.google.com/document/d/{ID}/edit):
GOG_ACCOUNT=dima@docare.io gog docs cat <docId> --no-input

# If you need to find it first:
GOG_ACCOUNT=dima@docare.io gog drive search "proposal" --json --no-input
# Then read:
GOG_ACCOUNT=dima@docare.io gog docs cat <docId> --no-input
```

### Create and Populate a Doc

```bash
# Create
GOG_ACCOUNT=dima@docare.io gog docs create "Weekly Report" --parent=<folderId> --json --no-input

# Write content
GOG_ACCOUNT=dima@docare.io gog docs write <docId> "Report content here..." --no-input
```

## Notes

- Doc ID is from the URL: `docs.google.com/document/d/{ID}/edit`
- Use `gog docs cat` to read content (returns plain text)
- Use `gog drive search` to find docs by name (Docs has no native search)
- New docs are created in My Drive root unless `--parent` is specified
- Use `--json --no-input` for all scripting
