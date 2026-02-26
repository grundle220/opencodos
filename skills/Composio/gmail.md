# Gmail — gog CLI

> Search emails, read threads, send messages, and manage drafts via `gog gmail`.

## Quick Reference

| Action | Command |
|--------|---------|
| Search threads | `gog gmail search "query" --json --no-input` |
| Search messages | `gog gmail messages search "query" --json --no-input` |
| Get message | `gog gmail get <messageId> --json --no-input` |
| Get thread | `gog gmail thread get <threadId> --json --no-input` |
| Send email | `gog gmail send --to=... --subject=... --body=... --json --no-input` |
| Create draft | `gog gmail drafts create --to=... --subject=... --body=... --json --no-input` |
| List drafts | `gog gmail drafts list --json --no-input` |

All commands require: `GOG_ACCOUNT=dima@docare.io`

## Commands

### search (threads)

Search threads using Gmail query syntax. Returns thread summaries.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail search "from:alex newer_than:7d" --max=10 --json --no-input
```

Flags:
- `--max=10` — Max results (default 10)
- `--page=STRING` — Page token for pagination
- `--all` — Fetch all pages
- `--fail-empty` — Exit code 3 if no results
- `--timezone=STRING` — Output timezone (e.g. `Europe/Madrid`)

### messages search

Search individual messages (not grouped by thread). Useful when you need per-message detail.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail messages search "is:unread" --max=5 --include-body --json --no-input
```

Additional flag:
- `--include-body` — Include decoded message body in output

### get (message)

Get a single message by ID. Supports `full`, `metadata`, or `raw` format.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail get <messageId> --format=full --json --no-input
```

Flags:
- `--format="full"` — `full` | `metadata` | `raw`
- `--headers=STRING` — Comma-separated headers (only for `--format=metadata`)

### thread get

Get a full thread with all messages. Best for reading conversations.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail thread get <threadId> --full --json --no-input
```

Flags:
- `--full` — Show full message bodies
- `--download` — Download attachments
- `--out-dir=STRING` — Directory to write attachments to

### send

Send an email.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail send \
  --to="user@example.com" \
  --subject="Meeting follow-up" \
  --body="Hi, thanks for the call today." \
  --json --no-input
```

Flags:
- `--to=STRING` — Recipients (comma-separated, required)
- `--cc=STRING` — CC recipients
- `--bcc=STRING` — BCC recipients
- `--subject=STRING` — Subject (required)
- `--body=STRING` — Body plain text (required unless `--body-html`)
- `--body-file=STRING` — Body from file (`-` for stdin)
- `--body-html=STRING` — HTML body
- `--attach=PATH,...` — File attachments (repeatable)
- `--reply-to-message-id=STRING` — Reply to a specific message
- `--thread-id=STRING` — Reply within a thread
- `--reply-all` — Auto-populate recipients from original message
- `--quote` — Include quoted original in reply

### drafts create

Create an email draft.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail drafts create \
  --to="user@example.com" \
  --subject="Proposal" \
  --body="Draft content here" \
  --json --no-input
```

Same flags as `send` (minus `--reply-all`, `--quote`, `--track`).

### drafts list

List existing drafts.

```bash
GOG_ACCOUNT=dima@docare.io gog gmail drafts list --json --no-input
```

## Common Workflows

### Check Inbox (Two-Phase)

```bash
# Phase 1: Search recent threads (lightweight)
GOG_ACCOUNT=dima@docare.io gog gmail search "newer_than:1d" --max=20 --json --no-input

# Phase 2: Read specific thread
GOG_ACCOUNT=dima@docare.io gog gmail thread get <threadId> --full --json --no-input
```

### Reply to Thread

```bash
# 1. Find the thread
GOG_ACCOUNT=dima@docare.io gog gmail search "from:alex subject:proposal" --json --no-input

# 2. Reply
GOG_ACCOUNT=dima@docare.io gog gmail send \
  --thread-id="<threadId>" \
  --reply-all \
  --body="Sounds good, let's proceed." \
  --json --no-input
```

### Send with Attachment

```bash
GOG_ACCOUNT=dima@docare.io gog gmail send \
  --to="user@example.com" \
  --subject="Report attached" \
  --body="Please find the report attached." \
  --attach="/path/to/report.pdf" \
  --json --no-input
```

## Gmail Search Query Syntax

| Operator | Example | Description |
|----------|---------|-------------|
| `from:` | `from:alex@example.com` | Sender |
| `to:` | `to:team@example.com` | Recipient |
| `subject:` | `subject:meeting` | Subject line |
| `newer_than:` | `newer_than:7d` | Age (d=days, m=months, y=years) |
| `older_than:` | `older_than:30d` | Older than |
| `is:unread` | `is:unread` | Unread emails |
| `is:starred` | `is:starred` | Starred emails |
| `has:attachment` | `has:attachment` | Has attachments |
| `filename:` | `filename:pdf` | Attachment type |
| `label:` | `label:important` | By label |
| `in:` | `in:sent` | In folder (sent, trash, spam) |
| `{a b}` | `{from:a from:b}` | OR (curly braces) |
| `-` | `-from:noreply` | NOT (exclude) |

Combine operators: `from:alex subject:budget newer_than:7d has:attachment`

## Output: Save to Inbox

Save fetched emails to: `Vault/1 - Inbox (Last 7 days)/Gmail/{date}.md`

Format:
```markdown
# Gmail — {date}

> Fetched: {date}, last 24h emails

## Emails

| Time | Sender | Subject |
|------|--------|---------|
| {time} | {sender} | {subject} |

## Summary

- {count} emails total
- {key observations: action items, important senders}
```

Filter out noise (calendar accepts, marketing) and highlight action items.

## Notes

- Thread IDs differ from message IDs
- Use `--json --no-input` for all scripting
- Use `--select=field1,field2` to narrow JSON output
- Use `--results-only` to drop envelope fields (nextPageToken etc.)
