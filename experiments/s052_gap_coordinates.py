#!/usr/bin/env python3
"""S052: the cascade invariant hunt in gap coordinates.

Class space = F2[w]/(w^H): graded pieces are 1-dim, so im Psi is determined by
its depth profile D(Z); coker Psi = the gap coordinates G(Z) = [0,H) \\ D(Z).
The engine: for odd k in ker Psi, the gap-coordinate vector of Rk is nonzero.

Measure per lemma-scope state:
 (a) the gap sequence G(Z) (patterns: initial segments? shell structure?);
 (b) the gap-coordinate matrix of {Rk : k in ker basis};
 (c) the representing gap-subsets T (parity = sum of gap coords over T):
     minimal T, whether T = {first gap}, uniform patterns across states;
 (d) which gaps the odd vectors light (the odd-signature gap set) and its
     relation to quarter-turn / shell depths.
"""
import itertools
from itertools import product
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

def bands(Z, H):
    n = len(Z)
    cols = [0] * n
    R = [0] * n
    Q1 = 0
    c = [0] * H
    for i, j, k in itertools.combinations(range(n), 3):
        sig = Z[i] + Z[j] + Z[k]
        s = sig % H
        c[s] += 1
        bit = 1 << s
        if sig // H == 1:
            Q1 ^= bit
            R[i] ^= bit; R[j] ^= bit; R[k] ^= bit
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    return cols, R, Q1, c

def digits(v, H):
    out = 0
    for k in range(H):
        c = 0
        for s in range(H):
            if (v >> s) & 1 and (s & k) == k:
                c ^= 1
        if c:
            out |= 1 << k
    return out

def echelon_by_depth(vs):
    basis = []
    for v in vs:
        changed = True
        while changed:
            changed = False
            for bv in basis:
                low = bv & -bv
                if v & low:
                    v ^= bv; changed = True
        if v:
            basis.append(v)
            basis.sort(key=lambda x: x & -x)
    return basis

def gap_reduce(v, basis):
    changed = True
    while changed:
        changed = False
        for bv in basis:
            low = bv & -bv
            if v & low:
                v ^= bv; changed = True
    return v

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

def state_iter():
    for H in (4, 8):
        for mult in product(range(3), repeat=H):
            m = sum(mult)
            if m % 4 != 2 or m < 3:
                continue
            Z = []
            for t in range(H):
                Z += [t] * mult[t]
            yield H, Z
    mem = {16: censusN(16), 32: load32()}
    seen = set()
    for h in (16, 32):
        H = h // 2
        for S in mem[h]:
            Z = sorted(a % H for a in list(S))
            if tuple(Z) in seen:
                continue
            seen.add(tuple(Z))
            yield H, Z

tally = defaultdict(int)
gap_patterns = defaultdict(int)
T_patterns = defaultdict(int)
firstgap_ok = firstgap_tot = 0
for H, Z in state_iter():
    cols, R, Q1, c = bands(Z, H)
    if any(x % 2 for x in c):
        continue
    bP = span_basis(cols)
    if not in_span(bP, Q1):
        continue
    n = len(Z)
    kbs = span_basis(kernel_basis(cols, n))
    if not any(bin(k).count("1") % 2 for k in kbs):
        continue
    tally[f"H={H} nontrivial states"] += 1
    dig_basis = echelon_by_depth([digits(cv, H) for cv in cols])
    D = set((bv & -bv).bit_length() - 1 for bv in dig_basis)
    G = tuple(sorted(set(range(H)) - D))
    gap_patterns[(H, G)] += 1
    # gap coordinates of Rk for kernel basis
    rows = []
    par = []
    for k in kbs:
        Rk = 0
        for i in range(n):
            if (k >> i) & 1:
                Rk ^= R[i]
        red = gap_reduce(digits(Rk, H), dig_basis)
        coords = tuple(1 if (red >> g) & 1 else 0 for g in G)
        rows.append(coords)
        par.append(bin(k).count("1") % 2)
    # representing gap subsets: solve sum_{g in T} coords_g = parity for all basis k
    ng = len(G)
    reps = []
    for bits in range(1 << ng):
        ok = all(sum(r[i] for i in range(ng) if (bits >> i) & 1) % 2 == p
                 for r, p in zip(rows, par))
        if ok:
            reps.append(bits)
    if not reps:
        tally[f"H={H} NO gap representer?!"] += 1
        continue
    minT = min(reps, key=lambda b: bin(b).count("1"))
    tally[f"H={H} min|T|=" + str(bin(minT).count("1"))] += 1
    # is T = {first gap} a representer?
    firstgap_tot += 1
    if 1 in reps:
        firstgap_ok += 1
    # record the minimal T as gap depths
    T_depths = tuple(G[i] for i in range(ng) if (minT >> i) & 1)
    T_patterns[(H, T_depths)] += 1
print(dict(tally))
print(f"T = {{first gap}} works: {firstgap_ok}/{firstgap_tot}")
print("gap sequences (top):", sorted(gap_patterns.items(), key=lambda kv: -kv[1])[:8])
print("minimal T depth-sets (top):", sorted(T_patterns.items(), key=lambda kv: -kv[1])[:10])
