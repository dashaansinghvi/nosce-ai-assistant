#!/usr/bin/env python3
"""desk-wait: sleep until there is work in a queue folder, claim it, print the paths, exit.

Run it as a background command from an agent session. The agent goes idle (and costs nothing while it waits).
When a file lands in <desk>/queue/, this script moves it into <desk>/working/ and prints its
new path, which ends the command and wakes the agent with exactly the files it now owns.

Claiming is a rename on the same filesystem, which is atomic: if two waits race for the same
file, exactly one wins and the other skips it. So a job is never handled twice.

Output (one of):
  one claimed path per line   -> handle each, then move it to <desk>/done/ (or delete it)
  timeout                     -> nothing arrived in --timeout seconds; start a new wait if you like

Usage:
  desk-wait.py [--desk DIR] [--timeout SECONDS] [--interval SECONDS] [--settle SECONDS]

Python 3.8+, standard library only. MIT licensed.
"""
import argparse
import os
import sys
import time


def candidates(queue):
    """Files ready in the queue: regular, non-empty, not hidden. Oldest first."""
    try:
        names = os.listdir(queue)
    except FileNotFoundError:
        return []
    out = []
    for n in names:
        p = os.path.join(queue, n)
        if n.startswith(".") or not os.path.isfile(p):
            continue
        try:
            if os.path.getsize(p) == 0:   # still being written: leave it for the next pass
                continue
            out.append((os.path.getmtime(p), p))
        except FileNotFoundError:          # another wait took it between listdir and stat
            continue
    return [p for _, p in sorted(out)]


def claim(path, working):
    """Move path into working/. Return the new path, or None if someone else got it first."""
    name = os.path.basename(path)
    dest = os.path.join(working, name)
    if os.path.exists(dest):               # never overwrite an older claim with the same name
        root, ext = os.path.splitext(name)
        dest = os.path.join(working, f"{root}-{os.getpid()}-{time.time_ns()}{ext}")
    try:
        os.rename(path, dest)              # atomic within one filesystem
    except FileNotFoundError:
        return None                        # lost the race: fine, it is someone else's now
    os.utime(dest)                         # mark claim time, so "claimed N min ago" checks work
    return dest


def main():
    ap = argparse.ArgumentParser(description="Wait for files in a queue folder and claim them.")
    ap.add_argument("--desk", default=os.environ.get("DESK_DIR", "desk"),
                    help="desk folder holding queue/ and working/ (default: $DESK_DIR or ./desk)")
    ap.add_argument("--timeout", type=float, default=3300, help="seconds to wait before printing 'timeout'")
    ap.add_argument("--interval", type=float, default=3, help="seconds between checks")
    ap.add_argument("--settle", type=float, default=2,
                    help="after the first file appears, wait this long so a burst arrives together")
    a = ap.parse_args()

    queue = os.path.join(a.desk, "queue")
    working = os.path.join(a.desk, "working")
    os.makedirs(queue, exist_ok=True)
    os.makedirs(working, exist_ok=True)

    end = time.monotonic() + a.timeout
    while time.monotonic() < end:
        if candidates(queue):
            time.sleep(a.settle)
            got = [d for d in (claim(p, working) for p in candidates(queue)) if d]
            if got:
                print("\n".join(got), flush=True)
                return 0
        time.sleep(a.interval)
    print("timeout", flush=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("stopped", flush=True)
        sys.exit(0)
