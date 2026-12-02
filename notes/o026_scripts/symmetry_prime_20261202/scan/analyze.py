import json, sys, math
import numpy as np
fn = sys.argv[1]
rows = sorted((json.loads(l) for l in open(fn) if l.strip()), key=lambda o: o["p"])
classes = sorted({int(k) for o in rows for k in o["acc_overlap"]})
print("p      lines  " + "  ".join(f"ov{c}:rate" for c in classes) + "   adv_max  adv_finals")
for o in rows:
    L = o["random_lines"]
    rates = [o["acc_overlap"].get(str(c), 0) / L for c in classes]
    print(f"{o['p']:6d} {L:6d}  " + "  ".join(f"{r:9.2e}" for r in rates) + f"   {o['adv_max_excess']:3d}   {o['adv_final_excess']}")
print("\nfit log(rate) = alpha*log(p) + beta, per overlap class (counts >= 5 only):")
for c in classes:
    xs, ys, ws = [], [], []
    for o in rows:
        n = o["acc_overlap"].get(str(c), 0)
        if n >= 5:
            xs.append(math.log(o["p"])); ys.append(math.log(n / o["random_lines"])); ws.append(math.sqrt(n))
    if len(xs) >= 3:
        A = np.vstack([xs, np.ones(len(xs))]).T * np.array(ws)[:, None]
        sol, *_ = np.linalg.lstsq(A, np.array(ys) * np.array(ws), rcond=None)
        print(f"  overlap {c}: alpha = {sol[0]:.3f}  (from {len(xs)} primes, p in [{math.exp(min(xs)):.0f}, {math.exp(max(xs)):.0f}])")
