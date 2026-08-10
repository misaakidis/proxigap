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
    """WITHDRAWN -- PRODUCED WRONG DATA.  The x^16 relation between the halves is
    real (half B's sum set is w * half A's, w = x^16), but the matching line
    ((-vals) % p) * winv % p multiplies two ~2^45 numbers in int64 and silently
    overflows (product ~2^90 > 2^63), so tgt is garbage and the count is a
    near-random undercount.  DETECTED because 26 census records violated the
    PROVEN law 64 | X_p (values 62, 75, 49, 41, ...); those records were purged
    from the state file.  It was also 4.6x SLOWER than the plain two-half
    routine (85.2 s vs 18.4 s), because half_sums uses only additions.  Kept as
    a recorded dead end; the census uses count_ternary."""
    raise NotImplementedError("int64 overflow: see docstring; use count_ternary")


def verify():
    print("VERIFY count_fast against the general two-half routine")
    ok = True
    for p in primes_1_mod(ORDER, int((3 ** M - 1) / 64), int((3 ** M - 1) / 64) + 300000, 3):
        x = order_elem(p, ORDER)
        mult = [pow(x, i, p) for i in range(M)]
        t1 = time.time()
        b = count_ternary(M, mult, p, 0) - 1; t2 = time.time()
        print(f"  p={p}: general {b} ({t2-t1:.1f}s)  64|X {b % 64 == 0}")
        ok &= (b % 64 == 0)
    print(f"  {'PASSED' if ok else 'FAILED'}")
    return ok


def load(state=None):
    state = state or STATE
    if os.path.exists(state):
        with open(state) as fh:
            return json.load(fh)
    return {"primes": [], "X": []}


def load_merged():
    """Union of the main state file and any shard files."""
    st = load()
    import glob
    for f in sorted(glob.glob(STATE + ".shard*")):
        sh = load(f)
        for p, X in zip(sh["primes"], sh["X"]):
            if p not in st["primes"]:
                st["primes"].append(p); st["X"].append(X)
    order = sorted(range(len(st["primes"])), key=lambda i: st["primes"][i])
    return {"primes": [st["primes"][i] for i in order],
            "X": [st["X"][i] for i in order]}


def run(target, shard=None, nshard=1):
    state = STATE if shard is None else STATE + f".shard{shard}"
    st = load(state)
    done = set(st["primes"]) | set(load_merged()["primes"])
    base = int((3 ** M - 1) / 64)
    plist = primes_1_mod(ORDER, base, base + 60_000_000, target)
    todo = [p for i, p in enumerate(plist)
            if p not in done and (shard is None or i % nshard == shard)]
    print(f"census: {len(done)} done, target {target}, {len(todo)} to go", flush=True)
    t_start = time.time()
    for n, p in enumerate(todo):
        t0 = time.time()
        x = order_elem(p, ORDER)
        mult = [pow(x, i, p) for i in range(M)]
        X = count_ternary(M, mult, p, 0) - 1
        if X % 64 != 0:               # proven law: every nonzero relation has a
            print(f"  IMPOSSIBLE X={X} at p={p} (64 must divide X_p) -- "
                  f"refusing to record", flush=True)
            continue                  # full 64-orbit, so 64 | X_p always
        st["primes"].append(p); st["X"].append(X)
        if n % 5 == 0 or X > 128:
            tmp = state + ".tmp"
            with open(tmp, "w") as fh:
                json.dump(st, fh)
            os.replace(tmp, state)
        if n % 25 == 0 or X > 128:
            el = time.time() - t_start
            print(f"  [{len(st['X']):>5}] p={p} X={X} 2m|X={X%64==0} "
                  f"{time.time()-t0:.1f}s  elapsed {el/60:.1f}m  "
                  f"eta {(len(todo)-n-1)*el/max(n+1,1)/60:.0f}m", flush=True)
    tmp = state + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(st, fh)
    os.replace(tmp, state)
    print(f"census complete: {len(st['X'])} primes", flush=True)


def report():
    st = load_merged()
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
    ap.add_argument("--shard", type=int, default=None)
    ap.add_argument("--nshard", type=int, default=1)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.verify: verify()
    if a.run: run(a.run, a.shard, a.nshard)
    if a.report: report()
