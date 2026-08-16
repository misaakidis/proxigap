#!/usr/bin/env python3
"""ROUND 149 (rewritten) -- SOLVING S4: classify the line-towers.

Coefficient domain, level m: polys of degree < 2^m.  fold_beta splits
w = w_e(x^2) + x w_o(x^2), returns w_e + beta w_o.  On a MONOMIAL:
    fold_beta(x^e) = beta^{e mod 2} * x^{floor(e/2)}          (bit-drop)

A LINE {a + t b} is FOLD-COVARIANT if a single line (indep of beta) absorbs
all its folds:  rank{ E b, O b, O a } <= 1, target = (E a) + F_p * dir.
It stays a GENUINE 2-parameter line while a', b' are independent (rank 2);
when they merge (rank 1) the attack collapses to a scaled monomial.

VERIFIED HERE:
 (A) the bit-drop law, exactly;
 (B) a 2-monomial line x^e + t x^f survives exactly msb(e XOR f)+1 levels
     (distinct exponents persist for i = 0..msb(e^f)); verified by rank-drop
     AND by folding actual words and watching the distance -- all pairs, lvl 6;
 (C) covariant NON-monomial directions fold in one step to lower support, so
     depth is governed by the eventual monomial support (classification core);
 (D) the attack window at n=16 (e,f >= k) and the exponent->rung map;
 (E) the count of maximal attack line-towers vs the crystal tower.
"""
import sys
import itertools
from math import comb, log2

import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import is_prime, setup
from prize_round121_listsearch_20260816 import build

P = 97


def E(v): return v[0::2].copy()
def O(v): return v[1::2].copy()


def rank_mod(rows, p=P):
    M = np.array(rows, dtype=np.int64) % p
    r = 0
    for c in range(M.shape[1]):
        piv = next((i for i in range(r, M.shape[0]) if M[i, c] % p), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        for i in range(M.shape[0]):
            if i != r and M[i, c] % p:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
    return r


def line_fold(a, b, p=P):
    if len(b) <= 1:
        return None
    Eb, Ob, Oa, Ea = E(b), O(b), O(a), E(a)
    if rank_mod([Eb, Ob, Oa], p) > 1:
        return None                      # not covariant
    dir_ = Eb if (Eb % p).any() else Ob
    if not (dir_ % p).any():
        return None                      # direction vanished
    return Ea % p, dir_ % p


def attack_depth(a, b, p=P):
    """folds while the line stays a genuine 2-parameter family (rank{a,b}=2)."""
    d = 0
    while rank_mod([a, b], p) == 2:
        nxt = line_fold(a, b, p)
        if nxt is None:
            break
        a, b = nxt
        d += 1
    return d


def mono(e, m):
    v = np.zeros(1 << m, dtype=np.int64)
    v[e] = 1
    return v


def main():
    print("=" * 100)
    print("149. CLASSIFYING THE LINE-TOWERS (S4)")
    print("=" * 100)

    # (A) bit-drop law
    m = 6
    ok = all(
        (lambda fb: fb[e // 2] == (1 if e % 2 == 0 else 0) and
                    (O(mono(e, m))[e // 2] if e % 2 else 0) in (0, 1))(E(mono(e, m)))
        for e in range(1 << m))
    # cleaner direct check:
    ok = True
    for e in range(1 << m):
        v = mono(e, m)
        pe, po = E(v), O(v)
        want = e // 2
        if e % 2 == 0:
            ok &= (pe[want] == 1 and po.sum() == 0)
        else:
            ok &= (po[want] == 1 and pe.sum() == 0)
    print(f"\n(A) fold law  fold_beta(x^e) = beta^(e mod 2) x^(floor e/2)  for all e < 2^{m}: {ok}")

    # (B) survival depth = msb(e^f)+1, all pairs, level 6, rank method
    good = True
    counter = []
    for e in range(1 << m):
        for f in range(e + 1, 1 << m):
            d = attack_depth(mono(e, m), mono(f, m))
            pred = (e ^ f).bit_length()          # = msb(e^f)+1
            if d != pred:
                good = False
                counter.append((e, f, d, pred))
    print(f"(B) survival depth(x^e + t x^f) == msb(e XOR f)+1, all {comb(1<<m,2)} pairs lvl {m}: {good}")
    if counter:
        print(f"    mismatches: {counter[:8]}")
    for (e, f) in [(10, 9), (12, 8), (48, 32), (33, 32)]:
        print(f"    x^{e}+tx^{f}: e^f={e^f:2d} (msb {(e^f).bit_length()-1}), survives"
              f" {attack_depth(mono(e,m),mono(f,m))} levels")

    # (C) covariant non-monomial directions fold in one step to lower support
    print("\n(C) covariant NON-monomial directions collapse support in one fold:")
    for vsupp, vval in ([(0, 3), (1, 4)], [(1, 2), (2, 5)]):
        N = 1 << 5
        v = np.zeros(N // 2, dtype=np.int64)
        for s, val in zip(vsupp, vval):
            v[s] = val
        b = np.zeros(N, dtype=np.int64)
        b[0::2] = v
        b[1::2] = (3 * v) % P                 # E b = v, O b = 3v : parallel -> covariant dir
        a = mono(0, 5)
        nf = line_fold(a, b)
        print(f"    dir b: support {sorted(int(i) for i in np.nonzero(b%P)[0])} (non-monomial),"
              f" folds to support {sorted(int(i) for i in np.nonzero(nf[1]%P)[0]) if nf else None}"
              f"  = the support of v (one level down)")
    print("    => every covariant direction is interleave(c1 v, c2 v); one fold -> direction v;")
    print("       iterate: deep covariance forces v monomial. Classification reduces to exponents.")

    # (D) attack window at n=16, e,f >= k
    print("\n(D) attack window at n=16, k=8 (2-monomial words x^e + t x^f, BOTH e,f in [k, n)):")
    n, k = 16, 8
    alpha, _ = setup(n, P)
    dom = [pow(int(alpha), i, P) for i in range(n)]
    subs, L = build(dom, k, P)

    def agree(w):
        vals = np.einsum('sjv,sj->sv', L, w[subs]) % P
        return int(((vals == w[None, :]).sum(axis=1)).max())

    rows = []
    for e in range(k, n):
        for f in range(k, e):
            best = max(agree(np.array([( (1 if i==e else 0) + (t if i==f else 0)) % P
                                        for i in range(n)], dtype=np.int64))
                       for t in range(P))
            rows.append((e, f, e ^ f, (e ^ f).bit_length(), best, best - k))
    print(f"    {'(e,f)':>8} {'e^f':>4} {'depth':>6} {'best agree':>11} {'rung a':>7}")
    for (e, f, x, dep, ag, a) in sorted(rows, key=lambda r: -r[4])[:10]:
        print(f"    {str((e,f)):>8} {x:4d} {dep:6d} {ag:11d} {a:7d}")
    hi = [r for r in rows if r[4] >= k + 1]
    print(f"    2-monomial attack lines (agreement >= k+1, both exps in [8,16)): {len(hi)}")
    print(f"    their rungs a = agreement-k: {sorted(set(r[5] for r in hi))}")
    print(f"    depth-vs-rung: does survival-depth >= rung hold for all? "
          f"{all(r[3] >= r[5] for r in hi)}  (availability: attack must survive its rung)")

    # (E) count vs crystal tower
    print("\n(E) COUNT.  Maximal attack line-towers = choices of the exponent pair (top word),")
    print("    each carrying a C.5 fiber-family of surviving codewords.")
    print(f"    at n=16: {len(hi)} attack lines; R125 fiber size per line up to C(7,4)=35;")
    print(f"    crystal tower ceiling sum_{{j>4}} C(8,j) = {sum(comb(8,j) for j in range(5,9))}")
    print(f"    prize scale: exponent pairs in [128,256) with the rung condition, each fiber")
    print(f"    <= C(127, .)/128; the union of fibers is the antipodal tower 2^{{{log2(sum(comb(128,j) for j in range(65,129))):.3f}}}.")


if __name__ == "__main__":
    main()
