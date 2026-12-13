#!/usr/bin/env python3
import sys

current_word = None
current_count = 0
line_numbers = []

for line in sys.stdin:
    parts = line.strip().split('\t')
    
    word = parts[0]
    count = int(parts[1])
    line_num = parts[2]

    if current_word == word:
        current_count += count
        line_numbers.append(line_num)
    else:
        if current_word:
            print(f"{current_word}\t{current_count}\t{','.join(line_numbers)}")
        
        current_word = word
        current_count = count
        line_numbers = [line_num]

# print last word
if current_word:
    print(f"{current_word}\t{current_count}\t{','.join(line_numbers)}")
