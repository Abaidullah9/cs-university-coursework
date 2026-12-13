#!/usr/bin/env python3
import sys

current_region = None
current_total = 0

for line in sys.stdin:
    line = line.strip()
    try:
        region, total = line.split('\t')
        total = int(total)
        
        if current_region == region:
            current_total += total
        else:
            if current_region:
                print(f"{current_region}\t{current_total}")
            current_region = region
            current_total = total
    except:
        pass

if current_region:
    print(f"{current_region}\t{current_total}")
