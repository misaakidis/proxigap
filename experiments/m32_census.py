#!/usr/bin/env python3
"""Long-running, checkpointed X_p census at m = 32 (mu_64), lambda ~ 64.

SPEEDUP, exact.  The two meet-in-the-middle halves are not independent: with x of
order 2m = 64 and halves {0..15}, {16..31},

    sum_{j=16}^{31} v_j x^j  =  x^16 * sum_{i=0}^{15} v_{i+16} x^i ,

so the second half's sum set is w * (the FIRST half's sum set), w = x^16.  One
generation, one sort, one unique; then X + 1 = sum_u cnt(u) * cnt(-u * w^{-1}).
Verified against the general two-half routine before use.

    python3 experiments/m32_census.py --verify
    python3 experiments/m32_census.py --run 1000
    python3 experiments/m32_census.py --report
"""
import argparse, json, os, sys, time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exceptional_primes_batch import (order_elem, primes_1_mod, half_sums,
                                      count_ternary, falling, pois_pmf)

STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "orbit_verdict_m32_state.json")
M, ORDER = 32, 64


def count_fast(mult, p):
    """X_p + 1, using the x^16 relation between the halves."""
    A = half_sums(mult[:16], p)
    vals, cnts = np.unique(A, return_counts=True)
    del A
    w = mult[16] % p                      # x^16
    winv = pow(int(w), p - 2, p)
    tgt = ((-vals) % p) * winv % p        # values u' with u + w*u' = 0
    idx = np.searchsorted(vals, tgt)
    idx[idx >= vals.size] = 0
    hit = vals[idx] == tgt
    return int((cnts[hit].astype(object) * cnts[idx[hit]].astype(object)).sum())


def verify():
    print("VERIFY count_fast against the general two-half routine")
    ok = True
    for p in primes_1_mod(ORDER, int((3 ** M - 1) / 64), int((3 ** M - 1) / 64) + 300000, 3):
        x = order_elem(p, ORDER)
        mult = [pow(x, i, p) for i in range(M)]
        t0 = time.time(); a = count_fast(mult, p) - 1; t1 = time.time()
        b = count_ternary(M, mult, p, 0) - 1; t2 = time.time()
        print(f"  p={p}: fast {a} ({t1-t0:.1f}s)  general {b} ({t2-t1:.1f}s)  "
              f"agree {a == b}")
        ok &= (a == b)
    print(f"  {'PASSED' if ok else 'FAILED'}")
    return ok


def load():
    if os.path.exists(STATE):
        with open(STATE) as fh:
            return json.load(fh)
    return {"primes": [], "X": []}


def run(target):
    st = load()
    done = set(st["primes"])
    base = int((3 ** M - 1) / 64)
    plist = primes_1_mod(ORDER, base, base + 60_000_000, target)
    todo = [p for p in plist if p not in done]
    print(f"census: {len(done)} done, target {target}, {len(todo)} to go", flush=True)
    t_start = time.time()
    for n, p in enumerate(todo):
        t0 = time.time()
        x = order_elem(p, ORDER)
        mult = [pow(x, i, p) for i in range(M)]
        X = count_fast(mult, p) - 1
        st["primes"].append(p); st["X"].append(X)
        if n % 5 == 0 or X > 128:
            tmp = STATE + ".tmp"
            with open(tmp, "w") as fh:
                json.dump(st, fh)
            os.replace(tmp, STATE)
        if n % 25 == 0 or X > 128:
            el = time.time() - t_start
            print(f"  [{len(st['X']):>5}] p={p} X={X} 2m|X={X%64==0} "
                  f"{time.time()-t0:.1f}s  elapsed {el/60:.1f}m  "
                  f"eta {(len(todo)-n-1)*el/max(n+1,1)/60:.0f}m", flush=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(st, fh)
    os.replace(tmp, STATE)
    print(f"census complete: {len(st['X'])} primes", flush=True)


def report():
    st = load()
    Xs, ps = st["X"], st["primes"]
    N = len(Xs)
    if not N:
        print("no data"); return
    lams = [(3 ** M - 1) / p for p in ps]
    b = 2 * M
    def D(lam, k):
        nu = lam / b; nmax = int(nu + 12 * nu ** 0.5 + 40); pz = pois_pmf(nu, nmax)
        return sum(pz[z] * falling(b * z, k) for z in range(nmax + 1))
    print("=" * 78)
    print(f"m = 32 (mu_64) MOMENTS — N = {N} primes, lambda in "
          f"[{min(lams):.3f}, {max(lams):.3f}]")
    print("=" * 78)
    from collections import Counter
    print(f"  2m = 64 divides X_p at {sum(1 for X in Xs if X % b == 0)}/{N}")
    print(f"  orbit counts Z = X/64: {sorted(Counter(X//b for X in Xs).items())}")
    print(f"  mean Z = {sum(Xs)/N/b:.4f} vs lambda/2m = {sum(lams)/N/b:.4f}")
    print(f"  {'k':>2} {'measured':>22} {'A naive':>18} {'r':>7} {'D orbit':>20} "
          f"{'r':>7} {'top1%':>7} {'top10%':>7} {'jack r':>7}")
    imax = Xs.index(max(Xs))
    Xj = Xs[:imax] + Xs[imax+1:]; lj = lams[:imax] + lams[imax+1:]
    for k in range(1, 6):
        meas = sum(falling(X, k) for X in Xs)
        pa = sum(l ** k for l in lams)
        pd = sum(D(l, k) for l in lams)
        srt = sorted((falling(X, k) for X in Xs), reverse=True)
        mj = sum(falling(X, k) for X in Xj); pdj = sum(D(l, k) for l in lj)
        print(f"  {k:>2} {meas:>22,} {pa:>18,.0f} {meas/pa:>7.2f} {pd:>20,.0f} "
              f"{meas/pd:>7.2f} {100*srt[0]/meas:>7.2f} "
              f"{100*sum(srt[:10])/meas:>7.2f} {mj/pdj if pdj else 0:>7.2f}")
    srt5 = sorted((falling(X, 5) for X in Xs), reverse=True)
    top5 = 100 * srt5[0] / sum(srt5)
    print(f"  STABILITY: single largest prime supplies {top5:.2f}% of the k=5 moment "
          f"(target <= 5%)  -> {'STABLE' if top5 <= 5 else 'NOT YET STABLE'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--run", type=int, default=0)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.verify: verify()
    if a.run: run(a.run)
    if a.report: report()
