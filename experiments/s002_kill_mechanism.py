#!/usr/bin/env python3
"""S002 Part 4: THE KILL MECHANISM AT h=32 — the γ-question and the certificates.

Loads the 656 census(32) members reconstructed by the sweep. For each support S,
the two-digit system (S002, [T]): class-incidence matrix A, carry vector Q,
half-count vector γ. Questions:
  1. γ ∈ im(A)?  (yes everywhere ⟹ safety(3) ⟺ no-injective-descent at this scale)
  2. γ+Q ∉ im(A) everywhere (= safety at h=32, known — re-derived through the system)
  3. certificate structure: ε, orbit-invariant λ, single-class λ; which classes pay
  4. 32→64: injective-descent system for all 656 (sterility at the third merge)
"""

import itertools
from collections import defaultdict

def build_system(S, h):
    m = len(S)
    cols = [0] * m
    Q = 0
    c = [0] * h
    for i, j, k in itertools.combinations(range(m), 3):
        sig = S[i] + S[j] + S[k]
        s = sig % h
        c[s] += 1
        if sig // h == 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    phase = all(v % 2 == 0 for v in c)
    gamma = 0
    for s in range(h):
        if (c[s] // 2) & 1:
            gamma |= 1 << s
    return cols, Q, gamma, c, phase

def span_solve(cols, t):
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0, len(basis)

def pays_in_subspace(cols, t, lams):
    rows = []
    for lam in lams:
        r = 0
        for i, col in enumerate(cols):
            if bin(lam & col).count("1") & 1:
                r |= 1 << (i + 1)
        if bin(lam & t).count("1") & 1:
            r |= 1
        rows.append(r)
    basis = []
    for v in rows:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    return 1 in basis

def paying_singles(cols, t, h):
    out = []
    for s in range(h):
        lam = 1 << s
        if all(bin(lam & col).count("1") & 1 == 0 for col in cols) and (t >> s) & 1:
            out.append(s)
    return out

def orbits(h):
    seen, out = set(), []
    for s in range(h):
        if s in seen:
            continue
        O, x = [], s
        while x not in seen:
            seen.add(x); O.append(x)
            x = (3 * x) % h
        out.append(sum(1 << t for t in O))
    return out

h = 32
members = []
with open("experiments/s002_census32_members.txt") as f:
    for line in f:
        members.append(tuple(int(x) for x in line.split(",")))
print(f"loaded {len(members)} members at h={h}")

tab = defaultdict(int)
ranks = defaultdict(int)
eps_ker = eps_paysK = orb_paysK = w1_paysK = 0
paying_class_v2 = defaultdict(int)
paying_class_count = defaultdict(int)
orb = orbits(h)
no_single = []
for S in members:
    cols, Q, gamma, c, phase = build_system(S, h)
    assert phase
    sQ, rank = span_solve(cols, Q)
    sG, _ = span_solve(cols, gamma)
    sK, _ = span_solve(cols, gamma ^ Q)
    tab[(sQ, sG, sK)] += 1
    ranks[rank] += 1
    if all(bin(col).count("1") % 2 == 0 for col in cols):
        eps_ker += 1
        if bin(gamma ^ Q).count("1") & 1:
            eps_paysK += 1
    if pays_in_subspace(cols, gamma ^ Q, orb):
        orb_paysK += 1
    singles = paying_singles(cols, gamma ^ Q, h)
    if singles:
        w1_paysK += 1
        paying_class_count[len(singles)] += 1
        for s in singles:
            v2 = (s & -s).bit_length() - 1 if s else 99
            paying_class_v2[v2] += 1
    else:
        no_single.append(S)

print(f"\n(Q∈imA, γ∈imA, γ+Q∈imA) table: {dict(tab)}")
print(f"rank(A) histogram: {dict(sorted(ranks.items()))}")
print(f"ε in left kernel: {eps_ker}/656; ε pays γ+Q: {eps_paysK}")
print(f"orbit-invariant λ pays γ+Q: {orb_paysK}/656")
print(f"single-class λ pays γ+Q: {w1_paysK}/656; members with NO single-class cert: {len(no_single)}")
print(f"#paying classes per member (hist): {dict(sorted(paying_class_count.items()))}")
print(f"v2 of paying classes (hist): {dict(sorted(paying_class_v2.items()))}")
if no_single[:4]:
    print(f"examples without single-class cert: {no_single[:4]}")

print("\n== exhibits at h=8 (all four members): the single-class certificate ==")
for bits in range(1 << 8):
    S = [s for s in range(8) if (bits >> s) & 1]
    if len(S) < 3:
        continue
    cols, Q, gamma, c, phase = build_system(S, 8)
    if not phase:
        continue
    singles = paying_singles(cols, gamma ^ Q, 8)
    print(f"  S={tuple(S)}: c={c}, Q classes={[s for s in range(8) if (Q>>s)&1]}, "
          f"gamma classes={[s for s in range(8) if (gamma>>s)&1]}, paying classes={singles}")

print("\n== 32->64: injective-descent system for all 656 ==")
solv = 0
for S in members:
    cols, Q, gamma, c, phase = build_system(S, 64 // 2)  # conductor 32 -> fine 64
    ok, _ = span_solve(cols, Q)
    if ok:
        solv += 1
print(f"solvable injective states at the 32->64 merge: {solv}/656  (sterility predicts 0)")
