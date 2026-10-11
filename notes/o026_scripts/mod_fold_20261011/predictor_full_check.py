"""Run the final predictor of harness o026lu (section M15) over all 11,440 lift-0 seven-class sets at level 64.

Reads acc64.jsonl (made by accidents.py) from the working directory and compares predict_fe with the floor excess recorded there.
Result on 2026-10-11: {True: 11440}, about 10 s.  The earlier scratch predictor.py leaves the 16 cascade-tail sets open; this check
covers them with the harness's rules, the last two by the fitted bit of step 6.
"""
import collections
import json
import sys
import time

sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026lu_accident_predictor import predict_fe  # noqa: E402

t0 = time.time()
tab, bad = collections.Counter(), []
for line in open('acc64.jsonl'):
    r = json.loads(line)
    got = predict_fe(r['cs'])
    tab[got == r['fe']] += 1
    if got != r['fe']:
        bad.append((r['cs'], r['fe'], got))
print(dict(tab), bad[:5], f'{time.time() - t0:.0f} s')
