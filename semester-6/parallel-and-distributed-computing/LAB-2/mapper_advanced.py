#!/usr/bin/env python3
import sys

line_num = 0

for line in sys.stdin:
    line_num += 1
    line = line.strip()
    words = line.split()

    for word in words:
        word = word.lower()
        print(f"{word}\t1\t{line_num}")
