#!/usr/bin/env python3
import time

start_time = time.time()

region_totals = {}

with open('sales_data.csv', 'r') as f:
    next(f)  # Skip header
    for line in f:
        parts = line.strip().split(',')
        if len(parts) >= 5:
            region = parts[1]
            quantity = int(parts[3])
            price = int(parts[4])
            total = quantity * price
            
            if region not in region_totals:
                region_totals[region] = 0
            region_totals[region] += total

print("\nSequential Processing Results:")
for region in sorted(region_totals.keys()):
    print(f"{region}: ${region_totals[region]:,}")

elapsed = time.time() - start_time
print(f"\nSequential processing took: {elapsed:.2f} seconds")
