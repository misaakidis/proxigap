#!/usr/bin/env python3
"""S040 (Wave 1): derive L_j by Lucas.

(1) THE PROJECTION IDENTITY: fold^j is the ring surjection y -> y mod (y^H - 1)
    (H = h/2^j), so the folded column of slot u is the level-H leave-one-out
    column of the folded MULTISET:  c_t = y^t E2bar + y^{2t} Gbar + y^{3t},
    with Gbar = sum (m_t mod 2) y^t and E2bar = the folded pair polynomial.
    Hence L_j = span{ c_t : m_t >= 1 } — the collapse ladder is the image of
    the folded system. Assert on all 700 members, every level.

(2) H = 2 closed form (re-derivation of S003's bottom collapse): on the mass
    sieve both parity cases give c = 0. Assert.

(3) H = 4 closed form BY PROFILES: every generator datum (E2bar, Gbar,
    occupancy) is Lucas-determined by the profile (m_t mod 4, [m_t >= 1]).
    Enumerate all 5^4 profiles with sum = 2 mod 4, compute dim + generators,
    tabulate; then check every member's measured L at conductor 4 against the
    profile prediction. The table IS the closed form (finite case analysis,
    each case linear algebra over F2[y]/(y^4-1); Lucas supplies the parities).

(4) H = 8: same construction, prediction checked member-by-member (the table
    is computed on demand from profiles rather than pre-enumerated).
"""
import itertools
from collections import defaultdict

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def span_basis(vs):
    """Canonical RREF basis over GF(2) — safe for span-equality comparison."""
    basis = []
    for v in vs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    # Gauss-Jordan: reduce each vector by every other (canonicalize)
    changed = True
    while changed:
        changed = False
        for i in range(len(basis)):
            for j in range(len(basis)):
                if i != j and basis[i] ^ basis[j] < basis[i]:
                    basis[i] ^= basis[j]; changed = True
        basis.sort(reverse=True)
    return basis

def slot_cols(pos, h):
    cols = [0] * len(pos)
    for i, j, k in itertools.combinations(range(len(pos)), 3):
        bit = 1 << ((pos[i] + pos[j] + pos[k]) % h)
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    return cols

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

def profile_cols(mult, H):
    """Level-H columns from the multiplicity vector (exact integers)."""
    Gbar = sum((1 << t) for t in range(H) if mult[t] % 2)
    N = [0] * H
    for t in range(H):
        for t2 in range(t + 1, H):
            N[(t + t2) % H] += mult[t] * mult[t2]
        N[(2 * t) % H] += mult[t] * (mult[t] - 1) // 2
    E2 = sum((1 << w) for w in range(H) if N[w] % 2)
    cols = {}
    for t in range(H):
        if mult[t] >= 1:
            c = 0
            for s in range(H):
                if (E2 >> s) & 1:
                    c ^= 1 << ((s + t) % H)
            c ^= foldshift(Gbar, 2 * t, H) ^ (1 << ((3 * t) % H))
            cols[t] = c
    return cols

def foldshift(v, a, H):
    a %= H
    if a == 0:
        return v
    return ((v << a) | (v >> (H - a))) & ((1 << H) - 1)

mem = {8: censusN(8), 16: censusN(16), 32: load32()}
fails = defaultdict(int)

print("== (1) projection identity L_j = im A_H(fold multiset), all members, all levels ==")
for h in (8, 16, 32):
    for S in mem[h]:
        S = list(S)
        cols = slot_cols(S, h)
        cur = list(cols)
        lvl = h
        while lvl > 2:
            cur = [foldv(v, lvl) for v in cur]
            lvl //= 2
            mult = [0] * lvl
            for a in S:
                mult[a % lvl] += 1
            pc = profile_cols(mult, lvl)
            b1 = span_basis(cur)
            b2 = span_basis(list(pc.values()))
            if b1 != b2:
                fails[f"(1) h={h} H={lvl}"] += 1
print("   failures:", dict(fails) or "none")

print("== (2) H = 2: every profile column vanishes on the mass sieve ==")
bad2 = 0
for m0 in range(0, 20):
    for m1 in range(0, 20):
        if (m0 + m1) % 4 != 2 or m0 + m1 < 3:
            continue
        pc = profile_cols([m0, m1], 2)
        if any(v != 0 for v in pc.values()):
            bad2 += 1
print(f"   nonzero conductor-2 columns over sieve profiles: {bad2}")

print("== (3) H = 4: the profile table (the closed form) ==")
# profile per class: (mult mod 4, occupied); representative mults: 0,4 for the
# two 0-mod-4 states, 1,2,3 as themselves; verify representative-independence
# by also testing +4 on each occupied class.
table = {}
rep_dep = 0
states = [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1)]
for prof in itertools.product(states, repeat=4):
    msum = sum(p[0] for p in prof) % 4
    if msum != 2:
        continue
    if sum(1 for p in prof if p[1]) == 0:
        continue
    base = [p[0] if p[0] or not p[1] else 4 for p in prof]
    # base uses 4 for occupied-0; check invariance under adding 4 anywhere occupied
    pc = profile_cols(base, 4)
    b = span_basis(list(pc.values()))
    key = tuple(prof)
    table[key] = (len(b), tuple(b))
    for t in range(4):
        if prof[t][1]:
            alt = list(base); alt[t] += 4
            pc2 = profile_cols(alt, 4)
            if span_basis(list(pc2.values())) != b:
                rep_dep += 1
dims = defaultdict(int)
for k, (d, b) in table.items():
    dims[d] += 1
print(f"   profiles: {len(table)}; representative-dependence violations: {rep_dep}")
print(f"   dim distribution over profiles: {dict(sorted(dims.items()))}")
# 2-periodicity of generators at H=4: v_0=v_2, v_1=v_3
notper = sum(1 for k, (d, b) in table.items()
             for v in b if ((v >> 0) & 3) != ((v >> 2) & 3))
print(f"   non-2-periodic generators across all profiles: {notper}")

print("== (3b) member check at conductor 4 against the table ==")
mism = 0
memdist = defaultdict(int)
for h in (8, 16, 32):
    for S in mem[h]:
        S = list(S)
        mult = [0] * 4
        for a in S:
            mult[a % 4] += 1
        prof = tuple((mt % 4, 1 if mt else 0) for mt in mult)
        cols = slot_cols(S, h)
        cur = list(cols); lvl = h
        while lvl > 4:
            cur = [foldv(v, lvl) for v in cur]; lvl //= 2
        b = span_basis(cur)
        pred = table.get(prof)
        if pred is None or pred[1] != tuple(b):
            mism += 1
        memdist[(h, len(b))] += 1
print(f"   member mismatches: {mism}; member dim distribution: {dict(sorted(memdist.items()))}")

print("== (4) H = 8: profile prediction member-by-member ==")
mism8 = 0
for h in (16, 32):
    for S in mem[h]:
        S = list(S)
        mult = [0] * 8
        for a in S:
            mult[a % 8] += 1
        pc = profile_cols(mult, 8)
        cols = slot_cols(S, h)
        cur = list(cols); lvl = h
        while lvl > 8:
            cur = [foldv(v, lvl) for v in cur]; lvl //= 2
        if span_basis(cur) != span_basis(list(pc.values())):
            mism8 += 1
print(f"   H=8 mismatches: {mism8}")

print()
print("FAILURES:", dict(fails) or "none",
      "| bad2:", bad2, "| repdep:", rep_dep, "| mism4:", mism, "| mism8:", mism8)
