#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — v1 probe.

Writes one line: an AI agent that hallucinates citations, apologizes, and
then begs for a five-star honesty rating. Two beats (fake citations, then
the apology) plus a counted consequence (three papers, five stars), with the
turn landing in the last few words. Deterministic, stdlib only.

Rejected candidates (see candidates.md): A billed $4.17 for the confidence
(abstract turn); B/E paraphrase the sponsor's own RULES.txt example
(explains at length a task finished in seconds); D gives the turn away
mid-line ("with its lies").
"""

import os

os.umask(0o022)

LINE = (
    "My agent cited three papers that don't exist, apologized for the "
    "confusion, and asked me to rate its honesty five stars."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
