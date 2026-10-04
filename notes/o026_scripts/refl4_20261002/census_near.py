# Census of the near structure at horizon 64 (harness n = 64): for random admissible 7-pair configurations record, per rung m,
# the reduced folded multiset, the exact multiplicity e_m, the Newton height at slope 1/m, the residue polynomial, and the sunk blocks;
# plus w0, M, w_K. Output: one JSON line per configuration (scratch; the law is to be read off afterwards).
import sys, json, random, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resid2 import report
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 120
n = 64
labels = [1 + 4 * j for j in range(16)]          # residues = 1 mod 4 modulo 64; lift by 0 or 64
out = open(sys.argv[3] if len(sys.argv) > 3 else "census_near.jsonl", "a")
seen = set()
t0 = time.time()
for _ in range(N):
    ks = tuple(sorted((l + 64 * rng.randint(0, 1) + 64) % 128 - 64 for l in rng.sample(labels, 7)))   # balanced representatives in (-64, 64]
    if ks in seen: continue
    seen.add(ks)
    w0, rows, sunk = report(list(ks), n)
    M = sum(m * e for m, e, eta, near, res, red in rows) + 3      # + e_0 = 3 for (t-1)^3 (always)
    rec = {"ks": list(ks), "w0": w0, "M": M, "wK": w0 - M, "sunk": sunk,
           "rungs": [{"m": m, "e": e, "height": eta, "near": near, "residue": res, "reduced": red} for m, e, eta, near, res, red in rows]}
    out.write(json.dumps(rec) + "\n"); out.flush()
print(f"done {len(seen)} configurations in {time.time()-t0:.0f}s")
