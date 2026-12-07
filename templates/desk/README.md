# The desk: agents sleep until there is work

## The problem

An agent that waits by itself ("check the folder, sleep, check again") pays for every check, and long waits eat the session. Agents should think. Scripts should wait.

## The pattern

```
desk/
  queue/     new job notes and replies land here (one file each)
  working/   a file moves here the moment one agent claims it
  done/      finished files (or just delete them)
```

1. Anyone (a person, another agent, a timer) drops a file into `desk/queue/`. Usually a job note (`../job-note.md`) or a one-line reply.
2. The coordinator agent starts `desk-wait.py` as a **background** command and goes idle.
3. When a file arrives, the script **moves** it into `desk/working/` and prints the new path. The command ends, which wakes the agent.
4. The agent handles each printed file, moves it to `desk/done/` (or deletes it), and starts a new wait.

Claiming is a single `rename`, which is atomic on one filesystem. If two agents wait on the same desk, each file goes to exactly one of them. A job is never done twice.

If nothing arrives before `--timeout`, the script prints `timeout`. Set the timeout below your harness's limit for background commands so the wait ends cleanly instead of being killed.

## Try it

```sh
mkdir -p /tmp/demo-desk/queue
./desk-wait.py --desk /tmp/demo-desk --timeout 30 &
echo "id: 20260101-0930-test" > /tmp/demo-desk/queue/20260101-0930-test.md
wait
# prints: /tmp/demo-desk/working/20260101-0930-test.md
```

## With Claude Code

In the coordinator's instructions:

> When you have nothing to do, run `templates/desk/desk-wait.py --desk desk` as a background command and stop. When it finishes, handle every path it printed, move each to `desk/done/`, then start the wait again. If it printed `timeout`, just start it again.

Set the `reply` path in each job note to `desk/queue/<job id>.md`. Then a helper's reply wakes the coordinator by itself.

## Notes

- Empty files are skipped until they have content, so a half-written file is not claimed early. Write files in one go, or write to a temp name outside `queue/` and move them in.
- Files whose names start with `.` are ignored.
- Python 3.8+, standard library only.
