# Google Calendar — gog CLI

> List events, create meetings, find free slots, and manage schedule via `gog calendar`.

## Quick Reference

| Action | Command |
|--------|---------|
| Today's events | `gog calendar events --today --json --no-input` |
| Events in range | `gog calendar events --from=today --to=friday --json --no-input` |
| This week | `gog calendar events --week --json --no-input` |
| Create event | `gog calendar create primary --summary=... --from=... --to=... --json --no-input` |
| Update event | `gog calendar update primary <eventId> --summary=... --json --no-input` |
| Delete event | `gog calendar delete primary <eventId> --force --no-input` |
| Free/busy | `gog calendar freebusy primary --from=... --to=... --json --no-input` |
| Search events | `gog calendar search "query" --json --no-input` |
| List calendars | `gog calendar calendars --json --no-input` |

All commands require: `GOG_ACCOUNT=dima@docare.io`

## Commands

### events (list)

List events from a calendar or all calendars.

```bash
# Today's events
GOG_ACCOUNT=dima@docare.io gog calendar events --today --json --no-input

# Next 7 days
GOG_ACCOUNT=dima@docare.io gog calendar events --days=7 --json --no-input

# Specific range
GOG_ACCOUNT=dima@docare.io gog calendar events --from=monday --to=friday --json --no-input

# All calendars
GOG_ACCOUNT=dima@docare.io gog calendar events --today --all --json --no-input
```

Flags:
- `--from=STRING` — Start time (RFC3339, date, or relative: `today`, `tomorrow`, `monday`)
- `--to=STRING` — End time (same format)
- `--today` — Today only (timezone-aware)
- `--tomorrow` — Tomorrow only
- `--week` — This week (Mon-Sun by default)
- `--days=N` — Next N days
- `--max=10` — Max results
- `--all` — All calendars
- `--query=STRING` — Free text search within events
- `--fields=STRING` — Comma-separated fields to return
- `--weekday` — Include day-of-week columns

### create

Create a new event.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar create primary \
  --summary="Call with Alex" \
  --from="2026-02-21T10:00:00+01:00" \
  --to="2026-02-21T11:00:00+01:00" \
  --attendees="alex@example.com" \
  --with-meet \
  --json --no-input
```

Flags:
- `--summary=STRING` — Event title
- `--from=STRING` — Start time (RFC3339)
- `--to=STRING` — End time (RFC3339)
- `--description=STRING` — Description
- `--location=STRING` — Location
- `--attendees=STRING` — Comma-separated emails
- `--all-day` — All-day event (use date-only in `--from`/`--to`)
- `--with-meet` — Create Google Meet link
- `--visibility=STRING` — `default`, `public`, `private`, `confidential`
- `--transparency=STRING` — `busy` (opaque) or `free` (transparent)
- `--send-updates=STRING` — `all`, `externalOnly`, `none` (default: none)
- `--rrule=STRING` — Recurrence rule (e.g. `RRULE:FREQ=WEEKLY;BYDAY=MO`)
- `--reminder=STRING` — e.g. `popup:30m`, `email:1d` (max 5)
- `--event-color=STRING` — Color ID 1-11

### update

Update an existing event.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar update primary <eventId> \
  --from="2026-02-21T14:00:00+01:00" \
  --to="2026-02-21T15:00:00+01:00" \
  --json --no-input
```

Same flags as `create`, plus:
- `--add-attendee=STRING` — Add attendees without replacing existing ones
- `--scope="all"` — For recurring: `single`, `future`, `all`

### delete

Delete an event.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar delete primary <eventId> --force --no-input
```

Flags:
- `--scope="all"` — For recurring: `single`, `future`, `all`
- `--send-updates=STRING` — Notification mode

### freebusy

Check free/busy status for one or more calendars.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar freebusy primary \
  --from="2026-02-21T09:00:00+01:00" \
  --to="2026-02-21T18:00:00+01:00" \
  --json --no-input
```

Arguments:
- `<calendarIds>` — Comma-separated calendar IDs

Flags:
- `--from=STRING` — Start time (RFC3339, required)
- `--to=STRING` — End time (RFC3339, required)

### search

Search events by text query.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar search "standup" --json --no-input
```

### calendars

List all calendars.

```bash
GOG_ACCOUNT=dima@docare.io gog calendar calendars --json --no-input
```

## Common Workflows

### Check Today's Schedule

```bash
GOG_ACCOUNT=dima@docare.io gog calendar events --today --all --json --no-input
```

### Schedule a Meeting

```bash
# 1. Check free/busy
GOG_ACCOUNT=dima@docare.io gog calendar freebusy primary --from=tomorrow --to=tomorrow --json --no-input

# 2. Create event in a free slot
GOG_ACCOUNT=dima@docare.io gog calendar create primary \
  --summary="Sync with Team" \
  --from="2026-02-21T14:00:00+01:00" \
  --to="2026-02-21T14:30:00+01:00" \
  --attendees="team@example.com" \
  --with-meet \
  --json --no-input
```

### Reschedule Event

```bash
# 1. Find event
GOG_ACCOUNT=dima@docare.io gog calendar search "Sync with Team" --json --no-input

# 2. Update time
GOG_ACCOUNT=dima@docare.io gog calendar update primary <eventId> \
  --from="2026-02-22T10:00:00+01:00" \
  --to="2026-02-22T10:30:00+01:00" \
  --json --no-input
```

## Time Formats

| Format | Example |
|--------|---------|
| RFC3339 | `2026-02-21T10:00:00+01:00` |
| Date only | `2026-02-21` (for all-day or range boundaries) |
| Relative | `today`, `tomorrow`, `monday`, `friday` |

Timezone: **CET / Europe/Madrid** (+01:00, or +02:00 during CEST).

Always include timezone offset in RFC3339 timestamps.

## Output: Save to Inbox

Save fetched events to: `Vault/1 - Inbox (Last 7 days)/Calendar/{date}.md`

Format:
```markdown
# Calendar — {date}

> Fetched: {date}

## Events

| Time | Event | Attendees | Link |
|------|-------|-----------|------|
| {start} - {end} | {title} | {attendees} | [Meet]({link}) |

## Summary

- {count} events today
- {key observations}
```

## Notes

- Default calendar ID is `primary`
- Use `--all` on events to fetch from all calendars
- Use `--json --no-input` for all scripting
- Use `--select=field1,field2` to narrow JSON output
- Use `--results-only` to drop envelope fields
