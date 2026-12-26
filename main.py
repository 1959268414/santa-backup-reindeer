#!/usr/bin/env python3
"""Write one line naming Santa's backup reindeer to /output/entry.txt."""
import os
import sys

line = (
    "Plan B-olph: the reindeer on standby, ready to fly the sleigh "
    "the night Rudolph's nose takes a personal day."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line + "\n")

# Also print so a local run shows it
print(line)
