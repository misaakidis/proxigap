# Read the census and test: (i) exact zero iff reduced multiset short; (ii) near height > 0 only at exact-zero rungs;
# (iii) is the near height at rung m a function of (reduced at m, reduced at 2m)?  (iv) distribution of w_K.
import json, sys
from collections import defaultdict, Counter
recs = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else "census_near.jsonl")]
print(f"{len(recs)} configurations")
short = lambda red: (sum(red) <= 3) or (len(red) == 1)
bad_exact = 0; bad_near = 0; rows = 0
law = defaultdict(Counter)        # key (m, reduced_m, reduced_2m) -> Counter of near heights
law1 = defaultdict(Counter)       # key (m, reduced_m) -> Counter of near heights
wK = Counter(); maxrung_near = Counter(); heights = Counter()
for r in recs:
    wK[r["wK"]] += 1
    rungs = {row["m"]: row for row in r["rungs"]}
    for m, row in rungs.items():
        if m > 64: continue
        rows += 1
        if (row["e"] > 0) != short(row["reduced"]): bad_exact += 1
        if row["near"] > 0 and row["e"] == 0: bad_near += 1
        if row["near"] > 0: maxrung_near[m] += 1; heights[(m, row["near"])] += 1
        up = rungs.get(2 * m)
        key = (m, tuple(row["reduced"]), tuple(up["reduced"]) if up else None)
        law[key][row["near"]] += 1
        law1[(m, tuple(row["reduced"]))][row["near"]] += 1
print(f"rung-rows {rows}: exact-zero rule violations {bad_exact}; near roots at non-degenerate rungs {bad_near}")
print("near-height occurrences by rung:", dict(sorted(maxrung_near.items())), " (m, height) counts:", dict(sorted(heights.items())))
print("w_K distribution:", dict(sorted(wK.items())), " max", max(wK), " n = 64")
amb1 = {k: dict(v) for k, v in law1.items() if len(v) > 1}
amb2 = {k: dict(v) for k, v in law.items() if len(v) > 1}
print(f"\n(iii) near height determined by (m, reduced_m)? ambiguous keys: {len(amb1)} of {len(law1)}")
for k, v in sorted(amb1.items()): print("   ", k, v)
print(f"      determined by (m, reduced_m, reduced_2m)? ambiguous keys: {len(amb2)} of {len(law)}")
for k, v in sorted(amb2.items(), key=str): print("   ", k, v)
print("\nnear-height table by (m, reduced_m, reduced_2m) [only keys with near > 0 somewhere]:")
for k, v in sorted(law.items(), key=str):
    if any(h > 0 for h in v): print("   ", k, dict(v))
