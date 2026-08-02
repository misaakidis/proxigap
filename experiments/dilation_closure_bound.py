#!/usr/bin/env python3
r"""
dilation_closure_bound.py
=========================
THE ONE CONSTRAINT THE CODING MACHINERY CANNOT SEE: the condensate fibre is mu_n-INVARIANT.

G3 (general_crystal_theorems_G1-G4.md) proves the symmetry group of the fibre structure is
exactly the dilation group of order n.  Dilation by lambda sends the syndrome
z = (z_1, .., z_w) to (lambda z_1, lambda^2 z_2, ..), so THE FIBRE OVER z = 0 IS CARRIED TO
ITSELF.  Hence if M lies in fibre(0), so does every rotation rot_k(M) -- and any two
DISTINCT fibre members must sit at an ACHIEVABLE distance.  Therefore

    M in fibre(0)  ==>  for every k,  either rot_k(M) = M,  or  m - |M cap rot_k(M)| in Allowed.

Call an M satisfying that DILATION-CLOSED.  Then  Lambda_max(0) <= #{dilation-closed M}.
No LP, no scheme, no eigenvalues -- and no coding-theoretic bound can express it, because
it is a statement about a group action on the code, not about its distance distribution.

WHEN IT BITES.  Typical |M cap rot_k M| is about m^2/n, i.e. SMALL, so typical rotation
distances are LARGE, near m -- and Allowed = {w+1, .., m} normally contains exactly those.
So the constraint is vacuous at small w.  It bites when the arithmetic has stripped Allowed
down to a few LARGE distances, which is the large-w regime.  The extreme case is
Allowed = {m}: then every rotation must be either the identity on M or DISJOINT from M,
and disjointness from all rotations is impossible for |M| >= 2 (the difference set of M is
nonempty), so fibre(0) can contain ONLY M with rot_k(M) = M for some k -- i.e. only unions
of cosets of a subgroup, THE CRYSTALLINE CONFIGURATIONS.  The bound then reproduces
Lambda_0 = C(n/d, m/d) from a completely different direction.

SCOPE.  This bounds the CONDENSATE fibre, not max_z.  Under the two measured hypotheses
(d0 = 2w divides gcd(n,m), and p >= n^2) the argmax is z = 0, and there the bound applies
to Lambda_max itself -- but that argmax fact is MEASURED, not proved, so the unconditional
reading of this file is a bound on Lambda_max(0).

Every value is ASSERTED against the exact fibre(0) count at the same prime.

BIT-GAIN ON harith: ZERO.
"""
import itertools, json, math, os, sys
import functools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g
    raise RuntimeError


def rot(masks, k, n):
    """rotate the bit pattern of an n-bit mask left by k, cyclically."""
    full = (np.int64(1) << n) - 1
    return ((masks << np.int64(k)) | (masks >> np.int64(n - k))) & full


def main():
    print(__doc__, flush=True)
    src = json.load(open(os.path.join(HERE, "arithmetic_triples_and_recursion.json")))["recursion"]
    print("=" * 112)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>6} {'allowed':>18} {'prev best':>10} "
          f"{'DIL-CLOSED':>11} {'fibre(0)':>9} {'slack':>9}")
    print("   (DIL-CLOSED bounds fibre(0) ONLY; the max_z column is context, never min-ed)")
    print("=" * 112)
    out, wins = [], 0
    for rec in sorted(src, key=lambda r: (r["n"], r["m"], r["w"])):
        n, m, w, p = rec["n"], rec["m"], rec["w"], rec["p"]
        if C(n, m) > 13_000_000: continue
        allowed = set(rec["allowed"])
        combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
        masks = np.zeros(len(combs), dtype=np.int64)
        for c in range(m):
            masks |= (np.int64(1) << combs[:, c])
        alive = np.ones(len(masks), dtype=bool)
        for k in range(1, n):
            rk = rot(masks, k, n)
            dist = m - np.bitwise_count(masks & rk).astype(np.int64)
            ok = (rk == masks)                       # rot_k fixes M
            for a in allowed:
                ok |= (dist == a)
            alive &= ok
        closed = int(alive.sum())
        # exact fibre(0) count at this prime, for the assertion
        z = pow(primitive_root(p), (p - 1) // n, p)
        key = np.zeros(len(combs), dtype=np.int64)
        for j in range(w):
            a = np.array([pow(z, (j + 1) * r, p) for r in range(n)], dtype=np.int64)
            key = key * p + a[combs].sum(axis=1) % p
        f0 = int((key == 0).sum())
        assert closed >= f0, ("DILATION BOUND VIOLATED", n, m, w, p, closed, f0)
        # `closed` bounds fibre(0) ONLY.  It must NOT be min-ed against the max_z bounds
        # from the LP/recursion: doing so produced the absurd claim "Lambda_max <= 0" at
        # cells where fibre(0) is empty while other fibres are not.
        prev = rec["best"]                       # max_z bound, shown as context only
        tight = (closed == f0)
        if tight: wins += 1
        print(f"{n:>4} {m:>4} {w:>3} {p:>6} {str(sorted(allowed)):>18} {prev:>10} "
              f"{closed:>11} {f0:>9} {'EXACT' if tight else str(round(closed/max(f0,1),1))+'x':>9}")
        out.append(dict(n=n, m=m, w=w, p=p, allowed=sorted(allowed), maxz_bound=prev,
                        dilation_closed=closed, fibre0=f0, tight=bool(tight)))
        sys.stdout.flush()
    print(f"\n  cells {len(out)}   dilation closure is EXACT on fibre(0) at {wins}")
    loose = [o for o in out if not o["tight"]]
    if loose:
        g = sorted(o["dilation_closed"] / max(o["fibre0"], 1) for o in loose)
        print(f"  where loose, slack factor: median {g[len(g)//2]:.1f}  max {g[-1]:.0f}")
        print(f"  loose cells sit at w = {sorted({o['w'] for o in loose})}")
    print("\n  working column n=32, m=8, p=1153:")
    for o in out:
        if o["n"] == 32 and o["m"] == 8:
            print(f"    w={o['w']}: max_z bound {o['maxz_bound']:>7}   dilation-closed "
                  f"{o['dilation_closed']:>8}   fibre(0) {o['fibre0']:>5}"
                  f"   {'EXACT' if o['tight'] else ''}")
    with open(os.path.join(HERE, "dilation_closure_bound.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote dilation_closure_bound.json")


if __name__ == "__main__":
    main()
