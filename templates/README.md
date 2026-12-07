# Templates

Small, generic pieces from Nosce that you can copy into your own Claude Code setup. Nothing here is tied to my accounts. MIT licensed (see `../LICENSE`).

| File | What it is |
|---|---|
| [`job-note.md`](job-note.md) | The hand-off format for every job between agents. |
| [`agents/head-example.md`](agents/head-example.md) | A "head": an area owner that wakes for one job, then sleeps. |
| [`agents/helper-example.md`](agents/helper-example.md) | A helper: does one task from a job note, owns nothing. |
| [`desk/`](desk/) | `desk-wait.py` and the desk/queue pattern: agents sleep until there is work. |
| [`memory-files.md`](memory-files.md) | The lessons and decisions file convention. |

To use the agent files, copy them into `.claude/agents/` in your project (or `~/.claude/agents/` for all projects) and change the names, areas and paths.
