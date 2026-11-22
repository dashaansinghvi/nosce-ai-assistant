# Nosce

A personal AI assistant system I built and use every day. It runs on my own laptop with Claude Code. I talk to one front door, and a small team of AI agents does the work behind it.

![How one request moves](diagram.svg)

## What it does

- Takes requests from chat, WhatsApp and Telegram, and reads mail and calendar.
- Turns each request into one row on an ask list, so nothing is lost.
- Hands the job to the right agent. Each agent owns one area: business work, college work, personal life, social posts, and system upkeep.
- Checks the proof before it says "done" (a link, a screenshot, a message ID read back).
- Sends a morning note and a night check-in, and a short heads-up before meetings.

## How it works

1. **One front door.** A coordinator agent (Mira) is the only one that talks to me. It decides who does the job.
2. **Heads that sleep.** An area agent wakes for one job, does it, writes a short reply and a handoff note, and stops. No always-on chats burning usage.
3. **A desk.** A queue of job notes and alerts. A small agent reads it, files each ask, and starts the right head. Slow waiting is done by scripts, not by an agent polling.
4. **Helpers.** One-task agents (research, writing, design, building) on cheaper models. A checker agent reviews work before it is called done.
5. **Timers.** Scheduled jobs run with launchd and a small scheduler. Every run is logged. A failure raises an alert to the desk first, and only reaches me if I must act.
6. **Memory in plain files.** Markdown files for rules, decisions and lessons. Every mistake becomes one dated line. The same mistake twice becomes a script or a check.
7. **Safety rules.** Nothing goes out in my name without my yes. One sender per chat. No taking over my screen.

## Real numbers (counted from the project, 22 Nov 2026)

| What | Count |
|---|---|
| Command-line scripts in one folder | 84 |
| Python files / shell files | 36 / 12 |
| Scheduled launchd jobs | 23 |
| AI agent roles (coordinator, heads, helpers, checker) | 14 |
| Memory notes | 56 |
| Lessons logged from mistakes | about 80 |
| Decisions recorded | about 200 |
| Git commits | 400+ in the first week |

## What I learned

- A coordinator that checks proof beats a clever agent that says "done".
- Agents that sleep and wake per job are cheaper and easier to trust than long chats.
- Scripts should wait and poll. Agents should think.
- Plain text files are enough memory, if you keep them short and delete the old ones.
- Writing every mistake down, and turning repeats into checks, makes the system better each week.
- Sending messages is the risky part. One sender per chat, a double-send guard, and my yes first.

## Why this repo has no code

The system runs on my own accounts and chats, so the code stays private. This page is the public write-up. I am happy to walk through it on a call or a screen share.

## Stack

Claude Code, Python, shell, launchd, Markdown, Git and GitHub.

Built by Dashaan Singhvi.
