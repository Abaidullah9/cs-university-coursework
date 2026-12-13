#!/usr/bin/env python3
import random
from datetime import datetime, timedelta

regions = ["North", "South", "East", "West", "Central"]
products = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard", "Mouse"]
print("Date,Region,Product,Quantity,Price")
start_date = datetime(2024, 1, 1)
for i in range(100000):  # 100,000 records
    date = start_date + timedelta(days=random.randint(0, 365))
    region = random.choice(regions)
    product = random.choice(products)
    quantity = random.randint(1, 50)
    price = random.randint(10, 1000)
    print(f"{date.strftime('%Y-%m-%d')},{region},{product},{quantity},{price}")
