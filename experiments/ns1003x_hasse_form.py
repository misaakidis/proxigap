#!/usr/bin/env python3
"""NS1003 §56 — THE INTEGER HASSE FORM of (K1⁺), the filtration levels of the half-arc identity, and the first record.

 (A) In B = Z[ζ_n]/4 with z = ζ_n − 1: the Eisenstein relation z^h ≡ 2(1 + z^{h/2}) (mod 4) (h ≥ 4), z^{2h} ≡ 0.
     With the integer Hasse digits D_m := Σ_{|S|=j} C(ΣS, m) (ΣS the integer subset sum of the lift T̃ ⊂ [0,n)):
        e_j(T) ≡ Σ_{m<h} C_m z^m (mod 4),   C_m = D_m + 2 D_{h+m} + 2 [m ≥ h/2] D_{m+h/2}.
     So 2 | e_j(T) ⟺ D_m even for m < h, and 4 | e_j(T) ⟺ C_m ≡ 0 (mod 4) for all m < h — (K1⁺) in integers.
 (B) The half-arc identity (§55) reduced along the periodicity filtration F_2[Z/h] → F_2[Z/M], M | h: the first
     modulus at which it fails — M = 1 is the augmentation (a pure count parity).  n = 16: all 256 deep pairs fail
     already at M = 1; n = 32 (sampled): a spread {1, 4, 8, 16}, some need the full resolution.
 (C) The first record is always shallow: v(e_1(T)) = min{m < h : #{t ∈ T̃ : m ⊆_bits t} odd} — the Lucas law
     for e_1 (0 failures); hence the power sums p_l = e_1(lT), l odd, are all explicit units-up-to-valuation.
"""
import itertools, random, collections
from math import comb

def mul(a, b, L):
    r = [0] * L
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < L: r[k] += x * y
                    else:     r[k - L] -= x * y
    return r
def mono(e, L, c=1):
    e %= 2 * L; s = c
    if e >= L: e -= L; s = -s
    r = [0] * L; r[e] = s; return r
def add(a, b): return [x + y for x, y in zip(a, b)]
def erec(T, L):
    P = [[1] + [0] * (L - 1)]
    for t in T:
        z = mono(t, L); Q = [list(c) for c in P] + [[0] * L]
        for i, c in enumerate(P): Q[i + 1] = add(Q[i + 1], mul(c, z, L))
        P = Q
    return P
def divpi(x, L):
    if sum(x) % 2: return None
    y = [(x[0] - sum(x[1:])) // 2]
    for i in range(1, L): y.append(y[-1] + x[i])
    return y
def val(x, L, cap=10 ** 6):
    if not any(x): return cap
    v = 0
    while True:
        y = divpi(x, L)
        if y is None: return v
        x = y; v += 1
def foldinj(n):
    h = n // 2
    for e in itertools.product((None, 0, 1), repeat=h):
        T = [a + h * x for a, x in enumerate(e) if x is not None]
        if len(T) >= 2: yield T
def sample_T(n, rng, kmin, kmax):
    h = n // 2; k = rng.randint(kmin, min(h, kmax))
    return sorted(c + h * rng.randint(0, 1) for c in rng.sample(range(h), k))

def check_A(rng):
    # Eisenstein relation
    for n in (8, 16, 32, 64):
        h = n // 2; z = [-1, 1] + [0] * (h - 2)          # ζ − 1 in the power basis of Z[ζ_n] (length h)
        zh = [1] + [0] * (h - 1)
        for _ in range(h): zh = mul(zh, z, h)
        rhs = [0] * h; rhs[0] = 2; zq = [1] + [0] * (h - 1)
        for _ in range(h // 2): zq = mul(zq, z, h)
        rhs = add(rhs, [2 * c for c in zq])
        assert all((a - b) % 4 == 0 for a, b in zip(zh, rhs)), n
    print("(A) z^h ≡ 2(1 + z^{h/2}) (mod 4) in Z[ζ_n], n = 8, 16, 32, 64")
    bad = tot = 0; deep = four = 0
    for n, src in ((16, list(foldinj(16))), (32, [sample_T(32, rng, 2, 12) for _ in range(1200)])):
        h = n // 2
        for T in src:
            E = erec(T, h)
            for j in range(1, len(T)):
                v = val(E[j], h); D = [0] * (2 * h)
                for S in itertools.combinations(T, j):
                    s = sum(S)
                    for m in range(2 * h): D[m] += comb(s, m)
                C = [(D[m] + 2 * D[h + m] + (2 * D[m + h // 2] if m >= h // 2 else 0)) % 4 for m in range(h)]
                d2 = all(D[m] % 2 == 0 for m in range(h)); d4 = all(c == 0 for c in C)
                tot += 1; deep += d2; four += d4
                if d2 != (v >= h) or d4 != (v >= 2 * h): bad += 1
    print(f"(A) integer Hasse form vs exact valuation: {tot} pairs, {bad} disagreements; deep {deep}, 4|e_j {four}")
    assert bad == 0 and four == 0
    return 0

def shadow(T, i, n):
    F = [0] * n
    for S in itertools.combinations(T, i): F[sum(S) % n] ^= 1
    return F
def sides(T, j, n):
    h = n // 2; k = len(T); Fj = shadow(T, j, n)
    if any(Fj[m] != Fj[(m + h) % n] for m in range(h)): return None
    w = [0] * h
    for S in itertools.combinations(T, j):
        s = sum(S) % n
        if s < h: w[s] ^= 1
    rho = [0] * h
    for a in range(0, j):
        b = 2 * j - a
        if b > k: continue
        for S1 in itertools.combinations(T, a):
            s1 = sum(S1)
            for S2 in itertools.combinations(T, b):
                s = (s1 + sum(S2)) % n
                if s % 2 == 0: rho[(s // 2) % h] ^= 1
    return w, [rho[(m - h // 2) % h] for m in range(h)]
def first_level(w, rhs, h):
    M = 1
    while M <= h:
        wr = [0] * M; rr = [0] * M
        for m in range(h): wr[m % M] ^= w[m]; rr[m % M] ^= rhs[m]
        if wr != rr: return M
        M *= 2
    return None

def check_B(rng):
    out = {}
    for n, src in ((16, list(foldinj(16))), (32, [sample_T(32, rng, 4, 11) for _ in range(6000)])):
        h = n // 2; hist = collections.Counter()
        for T in src:
            for j in range(1, len(T)):
                r = sides(T, j, n)
                if r is None: continue
                hist[first_level(r[0], r[1], h)] += 1
        out[n] = dict(hist)
        print(f"(B) n={n}: deep pairs {sum(hist.values())}; first modulus M at which the half-arc identity fails: {dict(sorted(hist.items(), key=lambda t: (t[0] is None, t[0] or 0)))}")
    assert out[16] == {1: 256} and None not in out[32]
    return 0

def check_C(rng):
    bad = tot = 0
    for n, src in ((16, list(foldinj(16))), (32, [sample_T(32, rng, 2, 14) for _ in range(3000)])):
        h = n // 2
        for T in src:
            v = val(erec(T, h)[1], h)
            m0 = next((m for m in range(h) if sum(1 for t in T if (m & ~t) == 0) % 2), None)
            tot += 1
            if m0 is None or v != m0: bad += 1
    print(f"(C) v(e_1(T)) = min{{m < h : #{{t : m ⊆ t}} odd}}: {tot} sets, {bad} failures")
    assert bad == 0
    return 0

def main():
    rng = random.Random(56)
    bad = check_A(rng) + check_B(rng) + check_C(rng)
    assert bad == 0
    print("\nPASS — NS1003 §56.  (K1⁺) in integers: with D_m = Σ_{|S|=j} C(ΣS,m), 4 | e_j(T) iff D_m is even below h and\n"
          "D_m/2 + D_{m+h} + [m ≥ h/2] D_{m+h/2} is even below h — never, for fold-injective T, in any test.  The half-arc\n"
          "identity fails at the augmentation for every deep pair at n = 16, but needs full resolution for some at\n"
          "n = 32.  The first record is always shallow.  (R1) is not proved.  The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
