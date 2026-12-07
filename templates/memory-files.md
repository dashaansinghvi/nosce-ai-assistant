# Memory in plain files: lessons and decisions

Two append-only Markdown files do most of the remembering. Every agent reads them at the start of a session. They are short, dated, and one line per entry, so they stay cheap to load and easy to search with `grep`.

## `memory/LESSONS.md`: one line per mistake

When a human points out a mistake, the agent that made it adds one line **before** it fixes it:

```
# LESSONS: one dated line per mistake. Read at every start.

## Sending
- 2026-01-04 · Sent a reminder without the meeting link. Every reminder now carries the link.
## Files
- 2026-01-06 · Said "done" because the file existed; it was empty. Proof is opening it, not seeing it.
```

Rules:
- One line, dated, plain words: what went wrong and what we do now.
- Group lines under a few headings so the file reads as a checklist.
- **The same mistake twice becomes a script or a check** that cannot be skipped (a guard in the send script, a test, a pre-commit hook). Then the line can point to that check.

## `memory/decisions.md`: one line per human decision

Whenever the human answers or decides anything, in any chat, the agent that heard it appends one line at once:

```
2026-01-04 11:30 · Projects · Weekly report goes out Fridays, not Mondays.
2026-01-05 09:10 · Coordinator · Small helper jobs may use the cheaper model.
```

Format: `<date> <time> · <area> · <the decision, in plain words>`.

Rules:
- Append only. A later line overrides an earlier one; do not edit old lines.
- Agents read the last ~60 lines at the start of a session, so recent decisions are always in view without loading the whole history.
- Before an agent asks the human something, it searches this file first (`grep -i "<words>" memory/decisions.md`). If the answer is there, it does not ask again.
- Never write credentials, access keys or ID numbers here.

## Lasting facts: `memory/` notes plus an index

A fact that is neither a lesson nor a decision (how a tool works, a person's preference, a standing rule) gets one small file in `memory/` and one line in `memory/INDEX.md`:

```
- [Weekly report](weekly-report.md): what goes in it, who reads it, when it goes out
```

Agents load only `INDEX.md` at the start and open a note when a task needs it.

## Keep it short

- Delete what is no longer true. Git keeps the old copy.
- If a file gets long, fold old lines into a rule or a check and remove them.
