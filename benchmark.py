"""Aggregate anonymized observations locally. No outbound requests."""
import csv
import json
import math
import statistics
import sys
from collections import defaultdict

samples = defaultdict(list)
for line in sys.stdin:
    row = json.loads(line)
    if not all(type(row[k]) in (float,int) and math.isfinite(row[k]) and row[k]>=0 for k in ['ms','usd']):
        raise ValueError('Expected non-negative ms and usd')
    if not isinstance(row['passed'],bool):
        raise ValueError('Expected boolean passed')
    samples[row['suite'], row['model']].append(row)
writer = csv.writer(sys.stdout)
writer.writerow(['suite','model','attempts','passed','pass_rate','median_ms','p95_ms','usd_per_pass'])
for (suite, mid), rows in sorted(samples.items()):
    n=len(rows)
    passed=sum(r['passed'] for r in rows)
    elapsed=sorted(r['ms'] for r in rows)
    total=sum(r['usd'] for r in rows)
    writer.writerow([suite,mid,n,passed,round(passed/n,4),statistics.median(elapsed),
                     elapsed[math.ceil(n*.95)-1],round(total/passed,8) if passed else ''])
