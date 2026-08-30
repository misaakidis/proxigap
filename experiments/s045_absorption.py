#!/usr/bin/env python3
"""S045: the absorption step, part 2 — the decomposition made explicit, and
fiber constancy of the folded kill class.

(1) THE EXPLICIT DECOMPOSITION. Split each member position a = abar + H*beta.
    Per triple: q' = floor((abar_i+abar_j+abar_k)/H) in {0,1,2} (shadow wrap),
    B = beta_i+beta_j+beta_k (top-bit count). Then per shadow class sigma:
        fold(Q)_sigma = sum_tau bit1(q' + B)
    and by the digit sum rule bit1(q'+B) = [q'=2] + [B>=2] + [q'=1][B odd]:
        fold(Q) = Q2' + T2(beta) + T3(beta)
    with Q2' = the q'=2 band, T2 = sum e2(beta|tau) (pair incidence),
    T3 = R.beta (middle-band incidence). Assert all of it, member by member.

(2) PHASE SOLVES THE FIRST LAYER: A'.beta = Q' on every member (banked; belt).

(3) FIBER CONSTANCY: group members by their shadow multiset; within each fiber
    check whether [fold F] (equivalently [fold Q]) is constant in coker A'(Z)
    — i.e., pairwise differences in im A'. If constant, the carry law is a
    canonical class W(Z) != 0 per state, with no beta-quantification.

(4) THE GAMMA-LEMMA AS FLATTENABILITY: gamma'(Z) in im A'(Z) re-checked, and
    per-fiber: is the absorber the same across the fiber (Z-only object)?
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
    return cols, Q, gamma, c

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

mem = {8: censusN(8), 16: censusN(16), 32: load32()}
fails = defaultdict(int)

print("== (1) the explicit decomposition fold(Q) = Q2' + T2(beta) + T3(beta) ==")
for h in (8, 16, 32):
    H = h // 2
    for S in mem[h]:
        S = list(S)
        cols, Q, gamma, c = slot_system(S, h)
        abar = [a % H for a in S]
        beta = [a // H for a in S]
        Q2 = T2 = T3 = FQ = 0
        for i, j, k in itertools.combinations(range(len(S)), 3):
            sig = abar[i] + abar[j] + abar[k]
            sigma = sig % H
            qp = sig // H
            B = beta[i] + beta[j] + beta[k]
            bit = 1 << sigma
            if ((qp + B) >> 1) & 1:
                FQ ^= bit
            if qp == 2:
                Q2 ^= bit
            if B >= 2:
                T2 ^= bit
            if qp == 1 and B % 2 == 1:
                T3 ^= bit
        if foldv(Q, h) != FQ:
            fails["(1) fold(Q) = sum bit1(q'+B)"] += 1
        if FQ != Q2 ^ T2 ^ T3:
            fails["(1) three-term split"] += 1
        # (2) phase solves the first layer: A'.beta = Q'
        colsP, QP, gammaP, cP = slot_system(abar, H)
        Ab = 0
        for i, b in enumerate(beta):
            if b:
                Ab ^= colsP[i]
        if Ab != QP:
            fails["(2) A'beta = Q'"] += 1
print("   failures:", dict(fails) or "none")

print("== (3) fiber constancy of [fold F] and [fold Q] in coker A'(Z) ==")
for h in (16, 32):
    H = h // 2
    fibers = defaultdict(list)
    for S in mem[h]:
        S = list(S)
        key = tuple(sorted(a % H for a in S))
        fibers[key].append(S)
    sizes = defaultdict(int)
    ncc = ncq = 0
    npairs = 0
    for key, group in fibers.items():
        sizes[len(group)] += 1
        if len(group) < 2:
            continue
        Z = list(key)
        colsP, QP, gammaP, cP = slot_system(Z, H)
        bP = span_basis(colsP)
        vals = []
        for S in group:
            cols, Q, gamma, c = slot_system(S, h)
            vals.append((foldv(gamma ^ Q, h), foldv(Q, h)))
        for (f1, q1), (f2, q2) in itertools.combinations(vals, 2):
            npairs += 1
            if not in_span(bP, f1 ^ f2):
                ncc += 1
            if not in_span(bP, q1 ^ q2):
                ncq += 1
    print(f" h={h}: fiber sizes {dict(sorted(sizes.items()))}; "
          f"non-constant [foldF] pairs: {ncc}/{npairs}; [foldQ]: {ncq}/{npairs}")

print("== (4) gamma-lemma / W(Z) != 0 per fiber ==")
for h in (16, 32):
    H = h // 2
    fibers = defaultdict(list)
    for S in mem[h]:
        S = list(S)
        fibers[tuple(sorted(a % H for a in S))].append(S)
    badg = badW = 0
    for key, group in fibers.items():
        Z = list(key)
        colsP, QP, gammaP, cP = slot_system(Z, H)
        bP = span_basis(colsP)
        if not in_span(bP, gammaP):
            badg += 1
        for S in group:
            cols, Q, gamma, c = slot_system(S, h)
            if in_span(bP, foldv(Q, h)):
                badW += 1
    print(f" h={h}: gamma'(Z) not absorbable: {badg} fibers; "
          f"W = [fold Q] = 0 members: {badW}")

# ---------------------------------------------------------------------------
# (5)-(7) fiber-structure measurements (run inline during S045, consolidated):
# (5) class values per multi-fiber: always <= 2; 2-value fibers split EXACTLY
#     by top-bit parity (44/44 at h=16+32); 0 never among the values;
#     split <=> gamma' = 0 (108/108 multi-fibers) — the exchange law.
# (6) localization: on fiber moves the pair layer always absorbs
#     (red(Delta T2) = 0, 176/176 odd pairs); the variation is entirely
#     middle-band: w_Z = red(Delta T3) = [R.k], a parity functional on
#     ker A'/swaps.
# (7) the slotwise congruence guess ([R_u] all equal) is FALSE (up to 12
#     classes per member) — the parity law holds on the kernel only. Owned.
# Reproduce by re-running the inline blocks in the S045 transcript; the
# summary numbers are recorded in notes/PRIZE_PROOF_S045_20260830.md.
