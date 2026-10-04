import sys, os, json, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import analyse
confs = json.load(open('equality64.json')); rows = []; t0 = time.time()
for i, ks in enumerate(confs):
    rows.append(analyse(ks, 64))
    if i % 500 == 0: print(i, f"{time.time()-t0:.0f}s", flush=True)
json.dump(rows, open('eq64.json', 'w')); print("done", len(rows))
