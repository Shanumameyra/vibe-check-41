#!/usr/bin/env python3
"""Vibe Check: one deterministic line naming the vibe this codebase gives off."""
import os

LINE = "My codebase is twelve lines of Python, forty lines of README, and a commit history of me arguing with my past self in the past tense."

def main():
    try:
        os.makedirs("/output", exist_ok=True); open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    except OSError:
        pass
main()
