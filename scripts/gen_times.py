#!/usr/bin/env python3
import random, datetime as dt

start = dt.datetime.fromisoformat('2025-04-21T12:33:31')
cur = start + dt.timedelta(hours=random.uniform(2, 7), minutes=random.uniform(1, 53), seconds=random.uniform(2, 58))
for _ in range(12):
    cur += dt.timedelta(days=random.uniform(1.2, 9.8), hours=random.uniform(0.2, 4.4), minutes=random.uniform(1,59), seconds=random.uniform(3,57))
    if cur.weekday() < 5 and cur.hour < 18:
        cur += dt.timedelta(hours=random.uniform(2.0, 4.5))
    print(cur.replace(microsecond=0).isoformat())

