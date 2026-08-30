#!/usr/bin/env python3
"""S046: the mechanism breakdown, verified.

(E1) The spine = Fix(conjugation) = the singleton fibers: check the 240
     singleton-fiber members at h = 32 (24 at 16) are exactly the doubled
     members B u (B+H).
(E2) The exchange law's mechanism: per shadow, does the parity functional
     |k| mod 2 vanish on ker A'?  Test the correlations:
     [odd kernel vector exists] vs [gamma' = 0] vs [fiber splits].
(E3) The snake map: with Ntilde = the INTEGER incidence matrix of the shadow
     (counts of triples through slot u in class sigma), for k in ker A':
     delta(k) = digit1(Ntilde k) — test [delta(k)] = [R k] in coker A'
     (and exact equality), on kernel vectors of every member's shadow.
(E4) w_Z = delta(odd kernel vector): canonical identification across fibers.
"""
import itertools
from collections import defaultdict

def span_basis(vs):
    basis = []
    for v in vs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    return basis

def in_span(basis, t):
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def kernel_basis(cols, n):
    """Basis of {x : sum x_i cols[i] = 0} over F2."""
    aug = [(cols[i], 1 << i) for i in range(n)]
    basis = []
    kern = []
    for v, tag in aug:
        for bv, bt in basis:
            if v ^ bv < v:
                v ^= bv; tag ^= bt
        if v:
            basis.append((v, tag)); basis.sort(reverse=True)
        else:
            kern.append(tag)
    return kern

def load32():
    out = []
    with open("experiments/s002_census32_members.txt") as f:
        for line in f:
            out.append(tuple(int(x) for x in line.split(",")))
    return out

def censusN(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        c = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            c[(i + j + k) % h] += 1
        if all(x % 2 == 0 for x in c):
            out.append(tuple(S))
    return out

def shadow_data(S, h):
    """Shadow slot list, F2 columns, integer incidence rows, R columns,
    gamma', Q' at level H = h/2."""
    H = h // 2
    Z = sorted(a % H for a in S)
    n = len(Z)
    cols = [0] * n
    Nint = [[0] * H for _ in range(n)]
    R = [0] * n
    Q = 0
    c = [0] * H
    for i, j, k in itertools.combinations(range(n), 3):
        sig = Z[i] + Z[j] + Z[k]
        s = sig % H
        c[s] += 1
        if (sig // H) & 1:
            Q ^= 1 << s
        bit = 1 << s
        for t in (i, j, k):
            cols[t] ^= bit
            Nint[t][s] += 1
        if sig // H == 1:
            R[i] ^= bit; R[j] ^= bit; R[k] ^= bit
    gamma = sum(1 << s for s in range(H) if (c[s] // 2) & 1)
    return Z, cols, Nint, R, gamma, Q, c

mem = {16: censusN(16), 32: load32()}
print("== (E1) spine = Fix(conjugation) = singleton fibers ==")
for h in (16, 32):
    H = h // 2
    fibers = defaultdict(list)
    for S in mem[h]:
        fibers[tuple(sorted(a % H for a in list(S)))].append(list(S))
    singles = [g[0] for g in fibers.values() if len(g) == 1]
    ok = sum(1 for S in singles
             if all(((a + H) % h) in set(S) for a in S))
    dbl_total = sum(1 for S in mem[h]
                    if all(((a + H) % h) in set(list(S)) for a in list(S)))
    print(f" h={h}: singleton fibers: {len(singles)}; of them doubled: {ok}; "
          f"doubled members total: {dbl_total}  "
          f"{'IDENTIFIED' if ok == len(singles) == dbl_total else 'MISMATCH'}")

print("\n== (E2) exchange mechanism: odd kernel vectors vs gamma' vs splitting ==")
for h in (16, 32):
    H = h // 2
    fibers = defaultdict(list)
    for S in mem[h]:
        fibers[tuple(sorted(a % H for a in list(S)))].append(list(S))
    tab = defaultdict(int)
    for key, group in fibers.items():
        S0 = group[0]
        Z, cols, Nint, R, gammaP, QP, cP = shadow_data(S0, h)
        kern = kernel_basis(cols, len(Z))
        kb = span_basis(kern)
        # does the parity functional vanish on ker?
        oddexists = any(bin(k).count("1") % 2 for k in kb)
        g0 = gammaP == 0
        fib = "multi" if len(group) > 1 else "single"
        tab[(fib, "odd" if oddexists else "even-only", "g'=0" if g0 else "g'!=0")] += 1
    print(f" h={h}: {dict(sorted(tab.items()))}")

print("\n== (E3) the snake map: delta(k) = digit1(Ntilde k) vs R k ==")
stats = defaultdict(int)
for h in (16, 32):
    H = h // 2
    seen = set()
    for S in mem[h]:
        Z, cols, Nint, R, gammaP, QP, cP = shadow_data(list(S), h)
        key = tuple(Z)
        if key in seen:
            continue
        seen.add(key)
        n = len(Z)
        kern = kernel_basis(cols, n)
        kb = span_basis(kern)
        bP = span_basis(cols)
        def red(v):
            for bv in bP:
                v = min(v, v ^ bv)
            return v
        for k in kb:
            marked = [i for i in range(n) if (k >> i) & 1]
            Nk = [sum(Nint[i][s] for i in marked) for s in range(H)]
            if any(x % 2 for x in Nk):
                stats["Ntilde k not even (?!)"] += 1
                continue
            delta = sum(1 << s for s in range(H) if (Nk[s] // 2) % 2)
            Rk = 0
            for i in marked:
                Rk ^= R[i]
            stats["kernel vecs"] += 1
            stats["delta == Rk exactly"] += delta == Rk
            stats["[delta] == [Rk]"] += red(delta ^ Rk) == 0
            stats["[delta] nonzero"] += red(delta) != 0
            stats["odd k with [delta]!=0"] += (bin(k).count("1") % 2 == 1
                                              and red(delta) != 0)
            stats["odd k"] += bin(k).count("1") % 2
print(f"   {dict(stats)}")
