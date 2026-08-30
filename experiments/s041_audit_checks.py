#!/usr/bin/env python3
"""S041: the audit round's ordered checks.

(1) Exit-level classification of all members (reproduce {1:16, 2:64, 4:576}),
    then the (f) containment: is the spine inside the bottom-exiting stratum?
(2) The 4320 prediction: count solutions of sigma3(f) = f^3, i.e.
    f(x^3) = f(x) f(x^2) in F2[x]/(x^h - 1), h = 2..32, by brute force to 16
    (validating the affine lifter) and by affine lifting 16 -> 32.
    Predicted: 4, 24, 240, 4320 at h = 4, 8, 16, 32.
(3) GAP 2 membership: at h = 16, 32 compare member-by-member the sets
    (i) ruler-deep-everywhere, (ii) members satisfying sigma3(f) = f^3,
    (iii) members of doubled-shadow shape (a in S <=> a + h/2 in S).
(4) Psi(V_S) vs im(A): span{Psi(y^p) : p in S} vs span of columns.
"""
import itertools
from collections import defaultdict

def f2mul(u, v, h):
    out = 0
    a = 0
    while u >> a:
        if (u >> a) & 1:
            out ^= ((v << a) | (v >> (h - a))) & ((1 << h) - 1) if a else v
        a += 1
    return out

def sub_pow(f, k, h):
    """f(x^k) in F2[x]/(x^h-1)."""
    out = 0
    for s in range(h):
        if (f >> s) & 1:
            out ^= 1 << ((s * k) % h)
    return out

def is_spine_sol(f, h):
    return sub_pow(f, 3, h) == f2mul(f, sub_pow(f, 2, h), h)

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def span_basis(vs):
    basis = []
    for v in vs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    changed = True
    while changed:
        changed = False
        for i in range(len(basis)):
            for j in range(len(basis)):
                if i != j and basis[i] ^ basis[j] < basis[i]:
                    basis[i] ^= basis[j]; changed = True
        basis.sort(reverse=True)
    return basis

def in_span(basis, t):
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def slot_system(pos, h):
    N = len(pos)
    cols = [0] * N
    Q = 0
    c = [0] * h
    for i, j, k in itertools.combinations(range(N), 3):
        sig = pos[i] + pos[j] + pos[k]
        s = sig % h
        c[s] += 1
        if (sig // h) & 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
    gamma = sum(1 << s for s in range(h) if (c[s] // 2) & 1)
    return cols, Q, gamma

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

def v2(x):
    r = 0
    while x % 2 == 0:
        x //= 2; r += 1
    return r

mem = {8: censusN(8), 16: censusN(16), 32: load32()}

print("== (1) exit levels + the (f) containment ==")
for h in (8, 16, 32):
    kap = h.bit_length() - 1
    exit_pat = defaultdict(int)
    sets = defaultdict(set)
    for S in mem[h]:
        S = list(S)
        cols, Q, gamma = slot_system(S, h)
        F = gamma ^ Q
        exits = []
        cur, curF, lvl = list(cols), F, h
        j = 0
        while lvl > 2:
            cur = [foldv(v, lvl) for v in cur]
            curF = foldv(curF, lvl)
            lvl //= 2
            j += 1
            if not in_span(span_basis(cur), curF):
                exits.append(lvl)
        exit_pat[tuple(exits)] += 1
        key = tuple(S)
        if exits and exits[-1] == 2:
            sets["bottom"].add(key)
        if exits:
            sets["first_" + str(exits[0])].add(key)
        # spine equation on the member
        f = sum(1 << a for a in S)
        if is_spine_sol(f, h):
            sets["spine_eq"].add(key)
        # doubled-shadow shape
        if all(((a + h // 2) % h) in set(S) for a in S):
            sets["doubled"].add(key)
        # ruler-deep everywhere (in Z/2h, canonical word)
        N2 = 2 * h
        if all(sum(2 ** v2((a - b) % N2) for b in S if b != a) >= h for a in S):
            sets["rulerdeep"].add(key)
    print(f" h={h}: exit patterns {dict(sorted(exit_pat.items()))}")
    for k in ("spine_eq", "doubled", "rulerdeep", "bottom"):
        print(f"   |{k}| = {len(sets[k])}", end="")
    print()
    print(f"   spine_eq == doubled: {sets['spine_eq'] == sets['doubled']}; "
          f"spine_eq == rulerdeep: {sets['spine_eq'] == sets['rulerdeep']}; "
          f"spine_eq <= bottom: {sets['spine_eq'] <= sets['bottom']}")
    for a, b in itertools.combinations(("spine_eq", "doubled", "rulerdeep"), 2):
        inter = len(sets[a] & sets[b])
        print(f"   |{a} ∩ {b}| = {inter}")

print("\n== (2) spine-equation solution counts: brute to h=16, affine lift to 32 ==")
def brute_count(h):
    return sum(1 for f in range(1 << h) if is_spine_sol(f, h))

def lift_solutions(sols, H):
    """All solutions at 2H lying over each solution g at H (affine system)."""
    H2 = 2 * H
    out = []
    for g in sols:
        ghat = g  # canonical lift: same bits in [0,H)
        # E(f) = f(x^3) + f f(x^2), f = ghat + eps*T, T in [0,H)
        # constant: C = ghat(x^3) + ghat*ghat(x^2)
        C = sub_pow(ghat, 3, H2) ^ f2mul(ghat, sub_pow(ghat, 2, H2), H2)
        # linear map of t_s: eps*( x^{3s} + x^s * ghat(x^2) )  [eps = 1 + x^H]
        eps = 1 | (1 << H)
        colsL = []
        for s in range(H):
            v = (1 << ((3 * s) % H2)) ^ f2mul(1 << s, sub_pow(ghat, 2, H2), H2)
            colsL.append(f2mul(eps, v, H2))
        # solve sum t_s colsL[s] = C over F2
        rows = list(colsL)
        aug = [(rows[s], 1 << s) for s in range(H)]
        basis = []
        for v, tag in aug:
            for bv, bt in basis:
                if v ^ bv < v:
                    v ^= bv; tag ^= bt
            if v:
                basis.append((v, tag)); basis.sort(reverse=True)
        t0 = 0
        r = C
        for bv, bt in basis:
            if r ^ bv < r:
                r ^= bv; t0 ^= bt
        if r != 0:
            continue  # inconsistent: no lifts
        # kernel of the map
        kern = []
        for s in range(H):
            v, tag = colsL[s], 1 << s
            for bv, bt in basis:
                if v ^ bv < v:
                    v ^= bv; tag ^= bt
            if v == 0 and tag:
                kern.append(tag)
        kb = span_basis(kern)
        for bits in range(1 << len(kb)):
            t = t0
            for i in range(len(kb)):
                if (bits >> i) & 1:
                    t ^= kb[i]
            T = t
            f = ghat
            for s in range(H):
                if (T >> s) & 1:
                    f ^= (1 << s) | (1 << (s + H))
            out.append(f)
    return out

for h in (2, 4, 8, 16):
    print(f"   brute h={h}: {brute_count(h)}")
sols = [f for f in range(1 << 4) if is_spine_sol(f, 4)]
for H in (4, 8, 16):
    sols = lift_solutions(sols, H)
    ok = all(is_spine_sol(f, 2 * H) for f in sols)
    print(f"   lifted to h={2*H}: {len(sols)} (all verify: {ok})")

print("\n== (4) Psi(V_S) vs im(A) on all members ==")
mismatch = 0
for h in (8, 16, 32):
    for S in mem[h]:
        S = list(S)
        cols, Q, gamma = slot_system(S, h)
        e1 = sum(1 << a for a in S) if False else 0
        # e_2(S \ p) shifted: Psi(y^p) computed via canonical form
        # e-polys of S:
        e = [1, 0, 0]
        E1 = 0
        for a in S:
            E1 ^= 1 << a
        E2 = 0
        for a, b in itertools.combinations(S, 2):
            E2 ^= 1 << ((a + b) % h)
        psis = []
        for p in S:
            d = 1 << p
            psi = sub_pow(d, 3, h) ^ f2mul(E1, f2mul(d, d, h), h) ^ f2mul(E2, d, h)
            psis.append(psi)
        if span_basis(psis) != span_basis(list(cols)):
            mismatch += 1
print(f"   Psi(V_S) != im(A) count: {mismatch}  (0 => identified; S010's 'no Psi' = renaming)")
