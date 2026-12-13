#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if line.startswith('Date'):
        continue
    
    try:
        parts = line.split(',')
        if len(parts) >= 5:
            region = parts[1]
            quantity = int(parts[3])
            price = int(parts[4])
            total = quantity * price
            print(f"{region}\t{total}")
    except:
        pass
