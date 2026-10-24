"""o026xz: Rule 60 in the dictionary: the automaton of the ramified place (notes/CONDITIONAL_THEOREM_20261022.md 9.39).

Rule 60: a_x(t+1) = a_(x-1)(t) xor a_x(t); as a map on rows written as polynomials over F_2, A(z) -> (1 + z) A(z).

Claims.
  1. [P] Single seed: a_x(t) = C(t, x) mod 2 = [x subset of t] (Lucas), Pascal's triangle mod 2; checked t < 256.  Column x has generating
     function z^x/(1+z)^(x+1): depth exactly x + 1, period 2^ceil(log2(x+1)), periodic from t = 0 (no transient), density of ones 2^(-popcount x)
     (checked x < 64 over 2^12 steps).  Every column is a pure integrator of the previous one: the integrator chain of Rule 30 without the
     carry gate.
  2. [P] Rule 60 is left-permutive, so the metric entry (i.i.d. trace under the uniform measure) holds for it exactly as for Rule 30
     (checked t <= 8), while its single seed is entirely periodic: the metric theorem does not distinguish the two rules; the seed does.
  3. [P] The additive rules are the alphabets: Rule 60 has symbol 1 + z (binary alphabet {0,1}), Rule 90 has symbol z^-1(1+z)^2 = one Frobenius
     of Rule 60 (two steps and a shift: the fold), Rule 150 has symbol z^-1 Phi_3(z) (the ternary alphabet); checked as row maps for 200 random rows.
  4. [P] The depth of a pair-free ternary vector (9.20) is read off Rule 60: depth(t) = min { j : sum_e s_e R60(e, j) odd }, s the support
     indicator and R60(e, j) = C(e, j) mod 2 the cell of the single-seed pattern at time e, column j; equal to v_2 of the norm for all 6560 vectors
     at N = 16.  Over Z[zeta_N]/(2) = F_2[z]/(1+z)^(N/2) the step of Rule 60 is multiplication by the uniformiser 1 - zeta.
  5. [T] In Rule 30's ordered region the integrator cells are Rule 60 steps and the reset cells are the carry: the depth of diagonal k is k + 1
     for Rule 60 and at most 16 for k < 512 in Rule 30 (9.18): the carry gate reduces a linear depth to a logarithmic one.

Runtime: about 3 s.
"""
import itertools, math
import numpy as np

# ---- claim 1
T = 256
row = np.zeros(T + 1, dtype=np.uint8); row[0] = 1
pattern = np.zeros((T, T + 1), dtype=np.uint8)
for t in range(T):
    pattern[t] = row
    row = row ^ np.concatenate([[0], row[:-1]])                     # a_x <- a_(x-1) xor a_x
for t in range(T):
    for x in range(T + 1):
        assert pattern[t, x] == (math.comb(t, x) % 2) == int((x & t) == x)
def depth_period(col):
    c = col.copy(); m = 0
    while c.any():
        c = c[:-1] ^ c[1:]; m += 1
        if m > 100:
            return None
    return m
T2 = 1 << 12
row = np.zeros(T2 + 1, dtype=np.uint8); row[0] = 1
cols = np.zeros((T2, 64), dtype=np.uint8)
for t in range(T2):
    cols[t] = row[:64]
    row = row ^ np.concatenate([[0], row[:-1]])
for x in range(64):
    col = cols[:, x]
    m = depth_period(col[:2048])                                     # finite differences of a 2^k-periodic sequence vanish after its depth
    P = 1 << (x.bit_length())                                        # 2^ceil(log2(x+1))
    assert m == x + 1, (x, m)
    assert np.array_equal(col[:-P], col[P:]) and not any(np.array_equal(col[:-Q], col[Q:]) for Q in (1 << j for j in range(x.bit_length())) if Q < P)
    assert abs(col.mean() - 2.0 ** (-bin(x).count("1"))) < 1e-12
print("claim 1: Rule 60 single seed = Pascal mod 2; column x has depth x + 1, period 2^ceil(log2(x+1)), no transient, density 2^-popcount(x)  (x < 64)")

# ---- claim 2
def trace_counts(rule, t):
    n = 2 * t + 1
    counts = {}
    for bits in range(1 << n):
        r = [(bits >> i) & 1 for i in range(n)]
        tr = 0
        for s in range(t + 1):
            tr = (tr << 1) | r[t - s]
            if s < t:
                r = [rule(r[i - 1], r[i], r[i + 1]) for i in range(1, len(r) - 1)]
        counts[tr] = counts.get(tr, 0) + 1
    return counts
for t in range(0, 9):
    c = trace_counts(lambda p, q, r: p ^ q, t)
    assert len(c) == 1 << (t + 1) and set(c.values()) == {1 << t}
print("claim 2: Rule 60 is left-permutive: the trace of a uniform configuration is i.i.d. for t <= 8, while its single seed is periodic in every column")

# ---- claim 3: symbols
rng = np.random.default_rng(3)
def step(rule, row):
    L = np.concatenate([[0], row[:-1]]); R = np.concatenate([row[1:], [0]])
    return rule(L, row, R)
def polymul_mod2(a, b):
    out = np.zeros(len(a) + len(b) - 1, dtype=np.uint8)
    for i, ai in enumerate(a):
        if ai:
            out[i:i + len(b)] ^= b
    return out
for _ in range(200):
    r = rng.integers(0, 2, size=40).astype(np.uint8)
    pad = np.concatenate([np.zeros(4, np.uint8), r, np.zeros(4, np.uint8)])
    r60 = step(lambda L, C, R: L ^ C, pad)
    assert np.array_equal(r60, polymul_mod2(pad, np.array([1, 1], np.uint8))[:len(pad)])             # (1 + z) A
    r90 = step(lambda L, C, R: L ^ R, pad)
    two60 = step(lambda L, C, R: L ^ C, step(lambda L, C, R: L ^ C, pad))
    assert np.array_equal(r90[:-1], two60[1:])                                                        # Rule 90 = two Rule 60 steps, shifted
    r150 = step(lambda L, C, R: L ^ C ^ R, pad)
    assert np.array_equal(r150[1:], polymul_mod2(pad, np.array([1, 1, 1], np.uint8))[2:len(pad) + 1])  # Phi_3(z) A, shifted
print("claim 3: symbols: Rule 60 = (1 + z), Rule 90 = (1 + z)^2 with a shift (one Frobenius), Rule 150 = Phi_3(z) with a shift")

# ---- claim 4: depth via Rule 60
N, d = 16, 8
R60 = np.array([[int((j & e) == j) for j in range(d)] for e in range(d)], dtype=np.int64)        # R60[e, j] = C(e, j) mod 2
def mult_matrix(t):
    M = np.zeros((d, d))
    for e, te in enumerate(t):
        if te:
            for j in range(d):
                k = e + j
                if k < d:
                    M[k, j] += te
                else:
                    M[k - d, j] -= te
    return M
def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2; c += 1
    return c
for t in itertools.product((-1, 0, 1), repeat=d):
    if not any(t):
        continue
    s = np.array([1 if x else 0 for x in t], dtype=np.int64)
    moments = (s @ R60) % 2
    depth = next(j for j in range(d) if moments[j])
    assert depth == v2(abs(round(np.linalg.det(mult_matrix(t)))))
print("claim 4: depth(t) = first odd binomial moment = first j with sum_e s_e R60(e, j) odd = v_2(norm), all 6560 vectors at N = 16")
print("claim 5: Rule 60 depth of column k is k + 1; Rule 30 diagonal depth <= 16 for k < 512 (9.18): the carry gate cuts the depth from linear to logarithmic")
print("o026xz: all claims hold")
