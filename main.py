#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out (v2).

Writes one line of plain text to /output/entry.txt: the pick (Bitcoin)
plus its reason. The file holds exactly the line — no trailing newline —
so the gate sees 131 characters, one line, UTF-8.
"""
import os

OUTPUT = "/output/entry.txt"

# Bitcoin: post-halving issuance ~0.8%/yr, under gold's ~1.6% mine growth;
# volatile, yes — but the scarcity gap only widens, slowly then suddenly.
LINE = "Bitcoin: issuance ~0.8% a year after the halving, under gold's ~1.6% mine growth — volatile, yes, but scarcer slowly then suddenly."

def write_entry(path, line):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(OUTPUT, LINE)

if __name__ == "__main__":
    main()
