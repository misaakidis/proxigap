#!/usr/bin/env python3
"""S003: asserts for the symbolic derivation of the folded carry law's skeleton.

1. RING FORM:      A·b = Ψ(d) = σ₃(d) + f·d² + E₂·d          (arbitrary supports)
2. DIGIT LEMMA:    (A·b^{(j)})_s = c_s·bit_j(s) + K^{(j)}_s   (arbitrary supports);
                   on phase members A·b^{(j)} = K^{(j)}, and K^{(κ)} = Q.
3. DOUBLED FORM:   upper half of Ẽ₃ = Q; on members Ẽ₃ = (1+z^h)·Q;
                   Ẽ₃ = σ₃(f̃) + f̃³ + f̃·Ẽ₂ at conductor 2h.
4. BOTTOM COLUMNS: every fully-folded (conductor-2) column vanishes when m ≡ 2 (4).
5. BOTTOM TARGET:  π₂(Q) = (even-, odd-class wrap parities) = basis change of
                   (digit_h, digit_{h+1}) of Ẽ₃ (co-ANF containment counts).
6. SPINE REDUCTION (members S = D ∪ (D+H), H = h/2):
     fold(col_u) = (σ₃ + f_D²)(x^{π(u)}) for every u;  Ψ'(f_D) = 0;
     fold(Q) = R,  R[t] = #{(d,e) ∈ D², d≠e : 2d+e ≡ t (H), ⌊(2d+e)/H⌋ = 1}₂;
     and the law instance R ∉ (σ₃+f²)(W) for every spine member.
7. PROBES (γ-fold lemma): fold(γ) vs span{fold K^{(j)}}; fold(γ) = fold(K^{(κ−1)})?
"""

import itertools, random
from collections import defaultdict

def rot(v, a, n):
    a %= n
    if a == 0:
        return v
    return ((v << a) | (v >> (n - a))) & ((1 << n) - 1)

def cmul(u, v, n):
    r = 0
    for s in range(n):
        if (u >> s) & 1:
            r ^= rot(v, s, n)
    return r

def sigma(mask, j, n):
    r = 0
    for s in range(n):
        if (mask >> s) & 1:
            r ^= 1 << ((j * s) % n)
    return r

def e123(S, n):
    E1 = E2 = E3 = 0
    for a in S:
        E3 ^= rot(E2, a, n); E2 ^= rot(E1, a, n); E1 ^= 1 << (a % n)
    return E1, E2, E3

def triples_data(S, h):
    """cols, Q, gamma, c, and carry vectors K[j] (j = 0..kappa), kappa = log2 h."""
    kap = h.bit_length() - 1
    m = len(S)
    cols = [0] * m
    Q = 0
    c = [0] * h
    K = [0] * (kap + 1)
    for i, j, k in itertools.combinations(range(m), 3):
        a, b, cc = S[i], S[j], S[k]
        sig = a + b + cc
        s = sig % h
        c[s] += 1
        if sig // h == 1:
            Q ^= 1 << s
        bit = 1 << s
        cols[i] ^= bit; cols[j] ^= bit; cols[k] ^= bit
        carry = 0
        for d in range(kap + 1):
            if carry & 1:
                K[d] ^= 1 << s
            tot = ((a >> d) & 1) + ((b >> d) & 1) + ((cc >> d) & 1) + carry
            carry = tot >> 1
        assert carry == 0 or sig >= 2 * h  # top carry beyond kappa only for q=2...
    gamma = 0
    for s in range(h):
        if (c[s] // 2) & 1:
            gamma |= 1 << s
    return cols, Q, gamma, c, K

def apply_cols(cols, b):
    t = 0
    for i, col in enumerate(cols):
        if (b >> i) & 1:
            t ^= col
    return t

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

def foldv(v, h):
    out = 0
    for s in range(h // 2):
        if ((v >> s) ^ (v >> (s + h // 2))) & 1:
            out |= 1 << s
    return out

def fold_to(v, h, target):
    while h > target:
        v = foldv(v, h); h //= 2
    return v

rng = random.Random(11)

# ---------- 1 + 2: ring form and digit lemma ----------
print("== 1+2: ring form and digit lemma ==")
bad1 = bad2 = bad2m = tested = 0
cases = []
for h in (8, 16, 32):
    for _ in range(400):
        m = rng.choice([m for m in (4, 5, 6, 8, 10, 12) if m <= h])
        cases.append((h, tuple(sorted(rng.sample(range(h), m)))))
for h, S in cases:
    kap = h.bit_length() - 1
    m = len(S)
    cols, Q, gamma, c, K = triples_data(S, h)
    E1, E2, _ = e123(S, h)
    # 1: A.b = sigma3(d) + f d^2 + E2 d for random b
    for _ in range(4):
        b = rng.getrandbits(m)
        d = 0
        for i in range(m):
            if (b >> i) & 1:
                d ^= 1 << S[i]
        pred = sigma(d, 3, h) ^ cmul(E1, sigma(d, 2, h), h) ^ cmul(E2, d, h)
        if apply_cols(cols, b) != pred:
            bad1 += 1
    # 2: digit identity on arbitrary supports
    for j in range(kap):
        b = 0
        for i in range(m):
            if (S[i] >> j) & 1:
                b |= 1 << i
        base = 0
        for s in range(h):
            if (c[s] & 1) and ((s >> j) & 1):
                base ^= 1 << s
        if apply_cols(cols, b) != (base ^ K[j]):
            bad2 += 1
    if K[kap] != Q:
        bad2 += 1
    tested += 1
print(f"tested {tested} random supports: ring-form failures {bad1}, digit-lemma failures {bad2}")

# members: A.b^{(j)} = K^{(j)} exactly (base term dies)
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
        cnt = [0] * h
        for i, j, k in itertools.combinations(S, 3):
            cnt[(i + j + k) % h] += 1
        if all(v % 2 == 0 for v in cnt):
            out.append(tuple(S))
    return out

mem16, mem32 = censusN(16), load32()
for h, mems in ((16, mem16), (32, mem32)):
    kap = h.bit_length() - 1
    bad = 0
    for S in mems:
        cols, Q, gamma, c, K = triples_data(list(S), h)
        for j in range(kap):
            b = 0
            for i in range(len(S)):
                if (S[i] >> j) & 1:
                    b |= 1 << i
            if apply_cols(cols, b) != K[j]:
                bad += 1
    print(f"h={h}: members digit-lemma (A·b^(j) = K^(j)) failures: {bad}")

# ---------- 3: doubled-conductor formulas ----------
print("\n== 3: doubled form ==")
bad = 0
for h, S in cases:
    n2 = 2 * h
    _, Q, _, c, _ = triples_data(S, h)
    E1t, E2t, E3t = e123(S, n2)     # lifted support at doubled conductor
    upper = 0
    for s in range(h):
        if (E3t >> (s + h)) & 1:
            upper |= 1 << s
    if upper != Q:
        bad += 1
    pred = sigma(E1t, 3, n2) ^ cmul(cmul(E1t, E1t, n2), E1t, n2) ^ cmul(E1t, E2t, n2)
    if pred != E3t:
        bad += 1
    if all(v % 2 == 0 for v in c):  # member: E3t = (1+z^h) Q
        if E3t != (Q ^ rot(Q, h, n2)):
            bad += 1
print(f"doubled-form failures over all cases: {bad}")

# ---------- 4 + 5: bottom columns and bottom target ----------
print("\n== 4+5: the bottom ==")
bad4 = tested4 = bad5 = 0
for h in (8, 16, 32, 64):
    for _ in range(300):
        m = rng.choice([6, 10, 14, 18])
        if m > h:
            continue
        S = sorted(rng.sample(range(h), m))
        cols, Q, gamma, c, K = triples_data(S, h)
        tested4 += 1
        if any(fold_to(col, h, 2) for col in cols):
            bad4 += 1
        b2 = fold_to(Q, h, 2)
        even = odd = 0
        for s in range(h):
            if (Q >> s) & 1:
                if s & 1:
                    odd ^= 1
                else:
                    even ^= 1
        if b2 != (even | (odd << 1)):
            bad5 += 1
        # containment digits of E3~: digit_h = total, digit_{h+1} = odd part
        _, _, E3t = e123(S, 2 * h)
        dig_h = dig_h1 = 0
        for s in range(2 * h):
            if (E3t >> s) & 1:
                if (s & h):
                    dig_h ^= 1
                    if s & 1:
                        dig_h1 ^= 1
        if dig_h != (even ^ odd) or dig_h1 != odd:
            bad5 += 1
print(f"bottom-column failures (m ≡ 2 mod 4, any phase status): {bad4}/{tested4}")
print(f"bottom-target identity failures: {bad5}")

# ---------- 6: the spine reduction ----------
print("\n== 6: the spine reduction ==")
for h, mems in ((16, mem16), (32, mem32)):
    H = h // 2
    n_spine = bad_col = bad_R = bad_ker = n_law = 0
    epsR = defaultdict(int)
    for S in mems:
        D = sorted(s for s in S if s < H)
        if tuple(sorted(list(D) + [d + H for d in D])) != S:
            continue
        n_spine += 1
        f = sum(1 << d for d in D)
        f2 = sigma(f, 2, H)
        cols, Q, gamma, c, K = triples_data(list(S), h)
        # fold(col_u) = (sigma3 + f^2)(x^{pi u})
        for i, u in enumerate(S):
            d = u % H
            pred = sigma(1 << d, 3, H) ^ cmul(f2, 1 << d, H)
            if foldv(cols[i], h) != pred:
                bad_col += 1
        # Psi'(f) = 0
        if sigma(f, 3, H) ^ cmul(f2, f, H):
            bad_ker += 1
        # fold(Q) = R
        R = 0
        for d in D:
            for e in D:
                if d == e:
                    continue
                v = 2 * d + e
                if v // H == 1:
                    R ^= 1 << (v % H)
        if foldv(Q, h) != R:
            bad_R += 1
        # the law instance through the reduction
        gens = [sigma(1 << d, 3, H) ^ cmul(f2, 1 << d, H) for d in D]
        if not span_has(gens, R):
            n_law += 1
        epsR[bin(R).count("1") % 2] += 1
    print(f"h={h}: spine members {n_spine}; fold(col) mismatches {bad_col}; "
          f"Psi'(f)=0 failures {bad_ker}; fold(Q)=R mismatches {bad_R}")
    print(f"   law instances R ∉ (σ₃+f²)W: {n_law}/{n_spine}; ε(R) parity hist: {dict(epsR)}")

# ---------- 7: γ-fold probes ----------
print("\n== 7: γ-fold probes ==")
for h, mems in ((16, mem16), (32, mem32)):
    kap = h.bit_length() - 1
    in_span = eq_top = in_span_unfolded = 0
    for S in mems:
        cols, Q, gamma, c, K = triples_data(list(S), h)
        fk = [foldv(K[j], h) for j in range(1, kap)]
        if span_has(fk, foldv(gamma, h)):
            in_span += 1
        if foldv(gamma, h) == foldv(K[kap - 1], h):
            eq_top += 1
        if span_has(K[1:kap], gamma):
            in_span_unfolded += 1
    print(f"h={h}: fold(γ) ∈ span{{fold K^(j)}}: {in_span}/{len(mems)}; "
          f"fold(γ)=fold(K^(κ−1)): {eq_top}/{len(mems)}; γ ∈ span{{K^(j)}} unfolded: {in_span_unfolded}/{len(mems)}")
