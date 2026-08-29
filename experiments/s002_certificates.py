#!/usr/bin/env python3
"""S002 Part 5: THE CERTIFICATE SPACE, STRUCTURALLY.

For each census(32) member's kill system (A, target F = γ+Q):
  - family label from its 16→32 projection shape (spine / A-type / C-type)
  - γ ∈ im(A)? cross-tab by family
  - minimal weight of a paying λ (weight ≤ 4 search via XOR rows), by family
  - FOLDING: the certificate descends iff fold^j(F) ∉ im(fold^j A); deepest j per
    member — the elementary form of the pushdown; compare the banked depth
    spectrum {1:16, 2:64, 4:576}.
Same battery for target Q (the descent digit), and the h=16 members for contrast.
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
    gamma = 0
    for s in range(h):
        if (c[s] // 2) & 1:
            gamma |= 1 << s
    return cols, Q, gamma

def span_has(cols, t):
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v); basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0

def min_pay_weight(cols, t, h, maxw=4):
    """rows r_s = (bits <e_s,col_i> | <e_s,t>); weight-w λ pays iff XOR of w rows == 1."""
    rows = []
    for s in range(h):
        r = 0
        for i, col in enumerate(cols):
            if (col >> s) & 1:
                r |= 1 << (i + 1)
        if (t >> s) & 1:
            r |= 1
        rows.append(r)
    n = len(rows)
    for s in range(n):
        if rows[s] == 1:
            return 1
    for a in range(n):
        for b in range(a + 1, n):
            if rows[a] ^ rows[b] == 1:
                return 2
    if maxw >= 3:
        for a in range(n):
            for b in range(a + 1, n):
                ab = rows[a] ^ rows[b]
                for cc in range(b + 1, n):
                    if ab ^ rows[cc] == 1:
                        return 3
    if maxw >= 4:
        pairx = defaultdict(list)
        for a in range(n):
            for b in range(a + 1, n):
                pairx[rows[a] ^ rows[b]].append((a, b))
        for x, ps in pairx.items():
            y = x ^ 1
            if y in pairx:
                for (a, b) in ps:
                    for (cc, d) in pairx[y]:
                        if len({a, b, cc, d}) == 4:
                            return 4
    return None

def fold_vec(v, h):
    out = 0
    for s in range(h // 2):
        if (((v >> s) ^ (v >> (s + h // 2))) & 1):
            out |= 1 << s
    return out

def fold_depth(cols, t, h):
    """Largest j such that fold^j(t) not in span(fold^j cols); -1 if unpaid already at j=0."""
    depth = -1
    j = 0
    cur_cols, cur_t, cur_h = cols, t, h
    while cur_h >= 2:
        if not span_has(cur_cols, cur_t):
            depth = j
        else:
            break
        if cur_h == 2:
            break
        cur_cols = [fold_vec(cv, cur_h) for cv in cur_cols]
        cur_t = fold_vec(cur_t, cur_h)
        cur_h //= 2
        j += 1
    return depth

def family(S, h):
    mv = [0] * (h // 2)
    for s in S:
        mv[s % (h // 2)] += 1
    n2 = sum(1 for v in mv if v == 2)
    n1 = sum(1 for v in mv if v == 1)
    if n1 == 0:
        return "spine"
    if n1 == 2:
        return "Atype"
    return f"({n2},{n1})"

h = 32
members = []
with open("experiments/s002_census32_members.txt") as f:
    for line in f:
        members.append(tuple(int(x) for x in line.split(",")))

fam_tab = defaultdict(lambda: defaultdict(int))
fold_tab = defaultdict(lambda: defaultdict(int))
foldQ_tab = defaultdict(int)
for S in members:
    cols, Q, gamma, = build_system(S, h)
    F = gamma ^ Q
    fam = family(S, h)
    gin = span_has(cols, gamma)
    w = min_pay_weight(cols, F, h)
    fam_tab[fam][("γ∈imA", gin)] += 1
    fam_tab[fam][("minw", w)] += 1
    d = fold_depth(cols, F, h)
    fold_tab[fam][d] += 1
    foldQ_tab[fold_depth(cols, Q, h)] += 1

print(f"== h=32, {len(members)} members ==")
for fam in sorted(fam_tab):
    print(f"\nfamily {fam} (n={sum(v for k, v in fam_tab[fam].items() if k[0]=='minw')}):")
    print("   " + "; ".join(f"{k}={v}" for k, v in sorted(fam_tab[fam].items(), key=str)))
    print(f"   kill fold-depth spectrum: {dict(sorted(fold_tab[fam].items()))}")
tot = defaultdict(int)
for fam in fold_tab:
    for d, v in fold_tab[fam].items():
        tot[d] += v
print(f"\nkill certificate fold-depth spectrum, all members: {dict(sorted(tot.items()))}")
print(f"  (depth j = certificate still pays after j folds; banked pushdown spectrum was {{1:16, 2:64, 4:576}})")
print(f"descent-digit (target Q) fold-depth spectrum: {dict(sorted(foldQ_tab.items()))}")

print("\n== h=16 members for contrast ==")
mem16 = []
for bits in range(1 << 16):
    S = [s for s in range(16) if (bits >> s) & 1]
    if len(S) < 3:
        continue
    cols, Q, gamma = build_system(S, 16)
    c_ok = True
    # phase check: rebuild counts
    cnt = [0] * 16
    for i, j, k in itertools.combinations(S, 3):
        cnt[(i + j + k) % 16] += 1
    if all(v % 2 == 0 for v in cnt):
        mem16.append(tuple(S))
w16 = defaultdict(int)
fd16 = defaultdict(int)
g16 = defaultdict(int)
for S in mem16:
    cols, Q, gamma = build_system(S, 16)
    F = gamma ^ Q
    w16[min_pay_weight(cols, F, 16)] += 1
    fd16[fold_depth(cols, F, 16)] += 1
    g16[span_has(cols, gamma)] += 1
print(f"h=16: {len(mem16)} members; min pay weight hist: {dict(sorted(w16.items(), key=str))}")
print(f"h=16 kill fold-depth spectrum: {dict(sorted(fd16.items()))}; γ∈imA: {dict(g16)}")
