#!/usr/bin/env python3
"""Gas-size distribution on the window-monoprime `both` stratum.

Root set of f inside mu_n mod q splits as  condensate (a full subgroup mu_d,
forced by the block condition sum_{e=r mod d} f_e = 0)  +  gas (isolated roots).
Fold OK on `both` <=> gas contains an element of order exactly n/2.
This measures the gas-size distribution and asks whether it predicts the
observed q|Nbeta rate.
"""
import sys, time
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path('experiments').resolve()))
from c1_chebotarev_oddpart import classify, is_prime_odd, iter_orbit_reps
from c1_chebotarev_char0_lib import fD_of

def omega_of(n, q):
    for a in range(2, 500):
        w = pow(a, (q-1)//n, q)
        if pow(w, n, q) == 1 and pow(w, n//2, q) != 1:
            return w
    return None

def root_orders(f, n, q, w):
    """orders (within mu_n) of the roots of f in mu_n, mod q."""
    out = []
    for j in range(n):
        x = pow(w, j, q)
        if sum(c * pow(x, e, q) for e, c in f.items()) % q == 0:
            o = 1; y = x
            while y != 1:
                y = y * x % q; o += 1
            out.append(o)
    return out

def condensate_degree(f, n):
    """largest d | n with sum_{e = r mod d} f_e = 0 for all r  (f vanishes on mu_d)."""
    best = 1; d = 1
    while d <= n:
        if all(sum(v for e, v in f.items() if e % d == r) == 0 for r in range(d)):
            best = d
        d *= 2
    return best

def run(n, cap=0):
    lo, hi = n*n, 4*n*n
    t0 = time.time()
    tot = win_mono = both_win = 0
    gas_dist = Counter(); gas_ok = Counter(); cond_dist = Counter()
    gas_orders = Counter(); half_present = Counter()
    qdiv = 0
    for ms, ms2 in iter_orbit_reps(n):
        c = classify(ms, ms2, n)
        if c is None: continue
        tot += 1
        if cap and tot >= cap: break
        o = int(c["odd"])
        if not (is_prime_odd(o) and lo <= o <= hi): continue
        win_mono += 1
        if c["kind"] != "both": continue
        both_win += 1
        f = fD_of(ms, ms2)
        ok = (int(c["Nb"]) % o == 0)
        qdiv += ok
        if (o-1) % n:                      # need mu_n inside F_q to read orders
            gas_dist["q!=1modn"] += 1
            continue
        w = omega_of(n, o)
        if w is None: continue
        ords = root_orders(f, n, o, w)
        d = condensate_degree(f, n)
        cond_dist[d] += 1
        gasl = [x for x in ords if x > d]       # roots outside the condensate mu_d
        gas = len(gasl)
        gas_dist[gas] += 1
        gas_orders[tuple(sorted(gasl))] += 1
        has_half = (n//2) in gasl
        half_present[has_half] += 1
        if ok: gas_ok[gas] += 1
        if has_half != ok:
            print(f"   MISMATCH has_half={has_half} ok={ok} f={f} q={o} ords={ords} d={d}")
    return dict(n=n, tot=tot, win_mono=win_mono, both_win=both_win, qdiv=qdiv,
                gas_dist=gas_dist, gas_ok=gas_ok, cond_dist=cond_dist,
                gas_orders=gas_orders, half_present=half_present,
                secs=time.time()-t0)

def report(r):
    print(f"n={r['n']}  reps {r['tot']}  window-mono {r['win_mono']}  "
          f"window-both {r['both_win']}  q|Nbeta {r['qdiv']}  ({r['secs']:.0f}s)")
    print(f"  condensate degree d: {dict(sorted(r['cond_dist'].items(), key=lambda kv: str(kv[0])))}")
    print(f"  gas size distribution (roots outside mu_d):")
    for g in sorted(r['gas_dist'], key=str):
        c = r['gas_dist'][g]; ok = r['gas_ok'].get(g, 0)
        print(f"     gas={g!s:>10}  count {c:7d}   foldOK {ok:6d}")
    print(f"  gas contains an element of order exactly n/2 ?  {dict(r['half_present'])}")
    print(f"  most common gas order-multisets:")
    for k, c in r['gas_orders'].most_common(12):
        print(f"     {str(k):40s} {c:7d}")

if __name__ == "__main__":
    n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    report(run(n, cap))
