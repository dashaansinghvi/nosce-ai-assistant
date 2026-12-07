# Job note

Format adapted from Vanilla Paradox.

Every job one agent hands to another uses exactly these fields. One note per job, one file per note. The receiver reads only this note, so it must hold everything the job needs.

```
id:        <YYYYMMDD-HHMM>-<short-name>
from:      <who asked>            to: <the agent doing it>
task:      <one line, verb first>
inputs:    <files, links and facts it needs>
done when: <what finished looks like, and the proof that shows it>
limits:    <what it must NOT do without a human yes: send, pay, delete, publish, promise a date>
model:     <which model, and why if it is not the default>
reply:     last line "done: <proof>" or "blocked: <why>", written to replies/<id>.md, then stop
```

## Why each field is there

- **id.** Date plus a short name. The same id means the same job, so a retry never becomes a second job.
- **from / to.** One owner per job. The receiver knows who to answer.
- **task.** One line. If it needs two lines, it is two jobs.
- **inputs.** The receiver starts with no context. Point it at files instead of pasting them.
- **done when.** Proof, not a claim. "A file exists" is not proof; a link, a test run or a screenshot is.
- **limits.** The risky actions are named up front, so the agent stops and asks instead of guessing.
- **model.** Cheap models for doing, a stronger model for planning and checking.
- **reply.** One line, in one known place. A script can watch that folder and wake the sender (see `desk/`).

## Example

```
id:        20260101-0930-weekly-report
from:      coordinator            to: writer
task:      Write the weekly summary from this week's reply files.
inputs:    replies/ (this week's files), memory/decisions.md (last 30 lines)
done when: summary.md exists, under 300 words, every claim links to a reply file
limits:    do not send or post it anywhere
model:     a small model (plain summarising)
reply:     "done: summary.md, 240 words" or "blocked: <why>" -> replies/20260101-0930-weekly-report.md, then stop
```
