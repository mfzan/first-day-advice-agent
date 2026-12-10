#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent -- make.fun entry.

A tiny deterministic program: it writes one line of first-day advice
(129 characters) to /output/entry.txt and exits 0.
"""
import os

LINE = "Day one: don't touch the deploy button \u2014 read the incident log first. The system confesses in its errors what the docs never say."


def main():
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
