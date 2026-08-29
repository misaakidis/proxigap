#!/usr/bin/env python3
"""S002 Part 1+2: THE TWO-DIGIT AFFINE SYSTEM — derivation assert + mechanism census.

Elementary derivation (S002): for a support S ⊆ ℤ/h and sign word b ∈ F₂^S (sign = top
address bit), the address of a triple's sum is  c_T + h·(q_T ⊕ ℓ_T(b))  with c_T the
coarse class, q_T the integer carry band (q ∈ {0,1,2}, only q=1 flips), ℓ_T(b) the
bit-sum. Hence with c_s (class counts), A[s,u] = #{T ∈ class s : u ∈ T} mod 2,
Q_s = #{T ∈ class s : q_T = 1} mod 2, γ_s = (c_s/2) mod 2:

  e₃(U) ≡ 0 (mod 2)  ⟺  all c_s even                       (support only — the phase)
  e₃(U) ≡ 0 (mod 4)  ⟺  phase  ∧  A·b = γ + Q              (affine in the sign word)

and the injective phase-descent system of S001 is the SAME system with target Q:
  S has an injective member lift to conductor 2h  ⟺  S is a collision  ∧  Q ∈ im(A).

So: safety(3) at S ⟺ γ+Q ∉ im(A);  no-injective-descent at S ⟺ Q ∉ im(A).
If γ ∈ im(A) on all members, the two laws are equivalent — one law, two digits.

Part 1 asserts the equivalences exhaustively at h=8 (all 3^8 signed configurations)
and on random samples at h=16, 32. Part 2 runs the mechanism census on the phase
censuses at h = 8, 16 (h = 32 in s002_kill_mechanism.py after the sweep).
"""

import itertools, random
from collections import defaultdict

# ---------- the system ----------

def build_system(S, h):
    """Return (cols, Q, gamma, c, phase): cols[i] = h-bit incidence column of cell S[i];
    Q, gamma as h-bit ints; c = integer class counts; phase = all c even."""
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

def apply_cols(cols, b):
    t = 0
    for i, col in enumerate(cols):
        if (b >> i) & 1:
            t ^= col
    return t

def span_solve(cols, t):
    """Is t in the F2-span of cols? Return (solvable, rank)."""
    basis = []
    for v in cols:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    for bv in basis:
        t = min(t, t ^ bv)
    return t == 0, len(basis)

# ---------- ground truth from counts ----------

def M_counts(S, b, h):
    M = [0] * (2 * h)
    m = len(S)
    pts = [S[i] + h * ((b >> i) & 1) for i in range(m)]
    for x, y, z in itertools.combinations(pts, 3):
        M[(x + y + z) % (2 * h)] += 1
    return M

def flat(M, h, mod):
    return all((M[s] - M[s + h]) % mod == 0 for s in range(h))

# ---------- Part 1: the assert ----------

def check(S, b, h):
    cols, Q, gamma, c, phase = build_system(S, h)
    M = M_counts(S, b, h)
    ok2 = flat(M, h, 2) == phase
    pred4 = phase and (apply_cols(cols, b) == (gamma ^ Q))
    ok4 = flat(M, h, 4) == pred4
    return ok2 and ok4

print("== Part 1: the two-digit system identity ==")
fails = tested = 0
h = 8
for bits in range(1 << h):
    S = [s for s in range(h) if (bits >> s) & 1]
    if len(S) < 3:
        continue
    for b in range(1 << len(S)):
        tested += 1
        if not check(S, b, h):
            fails += 1
print(f"h=8 exhaustive: {tested} signed configurations, failures: {fails}")

rng = random.Random(2)
for h in (16, 32):
    tested = fails = 0
    for _ in range(1500):
        m = rng.choice([6, 8, 10, 12, 14])
        S = sorted(rng.sample(range(h), m))
        b = rng.getrandbits(m)
        tested += 1
        if not check(S, b, h):
            fails += 1
    print(f"h={h} random: {tested} signed configurations, failures: {fails}")

# also: the injective-descent system = S001's lift test (spot assert at h=8)
print("\ninjective-descent system vs direct lift enumeration (h=8, all supports):")
mismatch = 0
h = 8
for bits in range(1 << h):
    S = [s for s in range(h) if (bits >> s) & 1]
    if len(S) < 3:
        continue
    cols, Q, gamma, c, phase = build_system(S, h)
    pred = phase and span_solve(cols, Q)[0]
    # direct: does any d give a conductor-16 phase member (all fine counts even)?
    found = False
    for d in range(1 << len(S)):
        M = M_counts(S, d, h)
        if all(v % 2 == 0 for v in M):
            found = True
            break
    if found != pred:
        mismatch += 1
print(f"mismatches: {mismatch}")

# ---------- Part 2: the mechanism census at h = 8, 16 ----------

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

def pays_in_subspace(cols, t, lams):
    """Is there λ in span(lams) with λ ⊥ all cols and λᵀt = 1?
    Row-reduce the augmented rows (⟨λ,col_i⟩ bits | ⟨λ,t⟩)."""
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
    return 1 in basis  # a row with zero col-part and aug 1

def census(h):
    out = []
    for bits in range(1 << h):
        S = [s for s in range(h) if (bits >> s) & 1]
        if len(S) < 3:
            continue
        _, _, _, c, phase = build_system(S, h)
        if phase:
            out.append(S)
    return out

print("\n== Part 2: mechanism census ==")
for h in (8, 16):
    mem = census(h)
    print(f"\n-- h={h}: {len(mem)} members --")
    tab = defaultdict(int)
    eps_ker = eps_paysQ = eps_paysK = 0
    orb = orbits(h)
    orb_paysK = orb_paysQ = 0
    w1_paysK = 0
    ranks = defaultdict(int)
    for S in mem:
        cols, Q, gamma, c, phase = build_system(S, h)
        sQ, rank = span_solve(cols, Q)
        sG, _ = span_solve(cols, gamma)
        sK, _ = span_solve(cols, gamma ^ Q)
        tab[(sQ, sG, sK)] += 1
        ranks[rank] += 1
        ones = (1 << h) - 1
        if all(bin(colv).count("1") % 2 == 0 for colv in cols):
            eps_ker += 1
            if bin(Q).count("1") & 1:
                eps_paysQ += 1
            if bin(gamma ^ Q).count("1") & 1:
                eps_paysK += 1
        if pays_in_subspace(cols, gamma ^ Q, orb):
            orb_paysK += 1
        if pays_in_subspace(cols, Q, orb):
            orb_paysQ += 1
        # weight-1 certificates: single class s with row ⊥ all cols and bit set in target
        singles = [1 << s for s in range(h)]
        if pays_in_subspace(cols, gamma ^ Q, singles):
            w1_paysK += 1
    print(f"(Q∈imA, γ∈imA, γ+Q∈imA) table: {dict(tab)}")
    print(f"  [safety(3) at every member needs the third entry False everywhere]")
    print(f"rank(A) histogram (m colspace): {dict(sorted(ranks.items()))}")
    print(f"ε in left kernel: {eps_ker}/{len(mem)}; ε pays Q: {eps_paysQ}; ε pays γ+Q: {eps_paysK}")
    print(f"orbit-invariant λ pays γ+Q (kill): {orb_paysK}/{len(mem)}; pays Q (descent): {orb_paysQ}/{len(mem)}")
    print(f"single-class λ pays γ+Q: {w1_paysK}/{len(mem)}")
