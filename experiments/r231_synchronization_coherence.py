#!/usr/bin/env python3
"""
R231 -- SYNCHRONIZATION: the coherence-curve measurable C(k).

The brief's one prize-adjacent object: split a configuration into two
halves and compute their MUTUAL INFORMATION under successive folds --
does it decay, at what rate, and is the rate the banked ln 2?

Definition (stated before any number).  Ensemble = uniform over t-subsets
of Z/n.  The fold combines antipodal points: fold(c)(y) = c(y) + c(y+m/2)
on Z/m.  At level k the object is fold^k(c) on Z/(n/2^k); split that
domain into its two ANTIPODAL halves L_k = [0, n/2^{k+1}) and
R_k = [n/2^{k+1}, n/2^k) -- the two halves the NEXT fold will combine.

  C(k) := I(L_k ; R_k) = H(L_k) + H(R_k) - H(L_k, R_k)   [bits]

computed from the exact joint distribution over all C(n,t) subsets.

CONSULT-BACKWARDS FIRST (the decisive check): R142 banks that the fold's
decoherence "moves the coherence wholly into the erased register" of size
B bits (B = broken antipodal pairs), and R144 prices recovery at 2^{-B}.
So the quantity the fold DESTROYS per step is already banked as B.  The
question this script answers is whether the two-halves MI C(k) is a NEW
spatial object or DEFLATES to that banked B / the R157 ledger.

Pre-registered dichotomy: decays-at-ln2 / decays-otherwise / does-not-decay.
"""

from itertools import combinations
from math import log2, comb
from collections import Counter, defaultdict


def rule(s):
    print()
    print("=" * 78)
    print(s)
    print("=" * 78)


def fold_vec(vec):
    m = len(vec)
    h = m // 2
    return tuple(vec[y] + vec[y + h] for y in range(h))


def entropy(counter, total):
    h = 0.0
    for v in counter.values():
        p = v / total
        h -= p * log2(p)
    return h


def coherence_curve(n, t):
    """C(k) = I(L_k; R_k) at each fold level, over uniform t-subsets."""
    subsets = list(combinations(range(n), t))
    total = len(subsets)
    # precompute the fold tower for each subset
    levels_L = defaultdict(Counter)   # k -> Counter over left-half tuple
    levels_R = defaultdict(Counter)
    levels_LR = defaultdict(Counter)
    Bbar = 0.0
    for s in subsets:
        vec = tuple(1 if i in set(s) else 0 for i in range(n))
        # B for the top-level fold (broken antipodal pairs)
        h0 = n // 2
        Bbar += sum(1 for x in range(h0) if vec[x] != vec[x + h0])
        m = n
        k = 0
        cur = vec
        while m >= 2:
            half = m // 2
            L = cur[:half]
            R = cur[half:]
            levels_L[k][L] += 1
            levels_R[k][R] += 1
            levels_LR[k][(L, R)] += 1
            cur = fold_vec(cur)
            m = half
            k += 1
    Bbar /= total
    out = []
    kmax = max(levels_L)
    for k in range(kmax + 1):
        HL = entropy(levels_L[k], total)
        HR = entropy(levels_R[k], total)
        HLR = entropy(levels_LR[k], total)
        out.append((k, HL + HR - HLR, HL, HR, HLR))
    return out, Bbar, total


def ledger_curve(n, t):
    """R157: ACCESSIBLE(k) = log2(#distinct level-k objects); ledger =
    log2 C(n,t) - ACCESSIBLE(k).  Increments = per-step erasure."""
    subsets = list(combinations(range(n), t))
    tot = log2(len(subsets))
    curL = [tuple(1 if i in set(s) else 0 for i in range(n)) for s in subsets]
    acc = []
    m = n
    while True:
        acc.append(log2(len(set(curL))))
        if m == 1:
            break
        curL = [fold_vec(v) for v in curL]
        m //= 2
    ledg = [tot - a for a in acc]
    incs = [ledg[i + 1] - ledg[i] for i in range(len(ledg) - 1)]
    return ledg, incs, tot


rule("THE COHERENCE CURVE C(k) = I(left half ; right half) UNDER FOLDING")

for (n, t) in ((8, 4), (16, 8), (16, 6), (12, 6)):
    curve, Bbar, tot = coherence_curve(n, t)
    print(f"\n  cell (n={n}, t={t}), {tot} subsets, mean B (top fold) = {Bbar:.4f}")
    print(f"    k  domain  C(k)=I(L;R)   H(L)    H(R)    H(L,R)")
    for (k, C, HL, HR, HLR) in curve:
        dom = n // (2 ** k)
        print(f"    {k}   {dom:4d}    {C:8.4f}   {HL:6.3f}  {HR:6.3f}  {HLR:6.3f}")
    dC = [curve[i][1] - curve[i + 1][1] for i in range(len(curve) - 1)]
    print(f"    per-step DROP in C: {[round(x,4) for x in dC]}")
    print(f"    ln2 = {log2(2):.4f} (i.e. 1.0 bit); mean B = {Bbar:.4f}")

rule("COMPARISON TO THE R157 LEDGER (is C(k) the ledger in disguise?)")

for (n, t) in ((8, 4), (16, 8)):
    curve, Bbar, tot = coherence_curve(n, t)
    ledg, incs, _ = ledger_curve(n, t)
    Cvals = [c[1] for c in curve]
    print(f"\n  cell (n={n},t={t}):")
    print(f"    C(k)            = {[round(c,3) for c in Cvals]}")
    print(f"    LEDGER(k)       = {[round(l,3) for l in ledg]}")
    print(f"    ledger incs     = {[round(i,3) for i in incs]}")
    print(f"    C(k) drops      = {[round(Cvals[i]-Cvals[i+1],3) for i in range(len(Cvals)-1)]}")
    print(f"    -> C(k) is the MI between spatial halves; LEDGER(k) is the")
    print(f"       whole-config erased information.  Compare shapes above.")

rule("VERDICT INPUTS: does C(k) decay, and does it match ln2 / B / ledger?")
print("  Read the tables: report whether C(k) is monotone, whether its")
print("  per-step drop is ln2 (1.0), the mean B, or the ledger increment,")
print("  and therefore whether it is a NEW object or DEFLATES.")
