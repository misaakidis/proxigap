#!/usr/bin/env python3
"""NS1003 §55 — THE CARRY LAW, DECOMPOSED: the split pairs collapse by Lucas to one power-of-2 block, the law
lives in F_2[Z/h] as a half-arc identity, antipodally closed sets satisfy it, and fold-injective sets never do
(as far as tested).

For T̃ ⊂ [0,n) (n = 2h) and R = Σ_{i<j} F_iF_{2j−i} (F_i = ē_i(T̃) in A' = F_2[Z/n]):
 (A) (I,D) DECOMPOSITION: a split pair (S₁,S₂) is (I = S₁∩S₂, D = S₁ΔS₂) with |D| = 2e even; the number of
     splittings of D with |S₁| < |S₂| is Σ_{a<e} C(2e,a) ≡ C(2e−1,e−1) (mod 2), odd iff e is a power of 2.  Hence
        R = Σ_{a ≥ 0, 2^a ≤ j} Σ_{|I| = j−2^a} u^{2ΣI} · ē_{2^{a+1}}(T̃ ∖ I)     (exact in A').
 (B) HALF-ARC FORM: with w = F_j/ν = Σ_{S : ΣS mod n < h} u^{ΣS} and ρ = Fr^{-1}(R) = Σ_{(S₁,S₂): ΣS₁+ΣS₂ even} u^{(ΣS₁+ΣS₂)/2},
        4 | e_j(T)  ⟺  [deep]  and  w ≡ u^{h/2} ρ  in F_2[Z/h].
 (C) ANTIPODALLY CLOSED sets T̃ = P ∪ (P+h) satisfy the law for every odd j (their odd records vanish);
     fold-injective sets never do (n = 16 exhaustive, 32 sampled) — the law is a nontrivial identity whose
     failure is exactly what "no antipodal pair" must buy.
"""
import itertools, random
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
def mod(x, m): return [c % m for c in x]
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
def amul(a, b, n):
    r = [0] * n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[(i + j) % n] ^= 1
    return r
def aadd(a, b): return [x ^ y for x, y in zip(a, b)]
def shadow(T, i, n):
    F = [0] * n
    for S in itertools.combinations(T, i): F[sum(S) % n] ^= 1
    return F

def check_lucas():
    for e in range(1, 40):
        lhs = sum(comb(2 * e, a) for a in range(e)) % 2
        assert lhs == comb(2 * e - 1, e - 1) % 2 == (1 if e & (e - 1) == 0 else 0)
    print("(A) Σ_{a<e} C(2e,a) ≡ C(2e−1,e−1) ≡ [e is a power of 2] (mod 2), e ≤ 39")
    return 0

def check_decomposition(rng):
    bad = tot = 0
    for n in (16, 32):
        h = n // 2
        for _ in range(150):
            k = rng.randint(2, min(h, 9)); T = sorted(rng.sample(range(n), k))
            F = [shadow(T, i, n) for i in range(k + 1)] + [[0] * n] * (2 * k + 1)
            for j in range(1, k):
                R = [0] * n
                for i in range(j): R = aadd(R, amul(F[i], F[2 * j - i], n))
                D = [0] * n; a = 0
                while 2 ** a <= j:
                    e2 = 2 ** (a + 1)
                    for I in itertools.combinations(T, j - 2 ** a):
                        rest = [t for t in T if t not in I]
                        if len(rest) < e2: continue
                        term = amul([1 if m == (2 * sum(I)) % n else 0 for m in range(n)], shadow(rest, e2, n), n)
                        D = aadd(D, term)
                    a += 1
                tot += 1
                if R != D: bad += 1
    print(f"(A) R = Σ_a Σ_{{|I|=j−2^a}} u^{{2ΣI}} ē_{{2^{{a+1}}}}(T̃∖I): {tot} tests, {bad} failures")
    assert bad == 0
    return 0

def half_arc_law(T, j, n):
    """returns (deep, law) for the integer set T ⊂ [0,n): deep = F_j antipodally balanced; law = w ≡ u^{h/2} ρ in F_2[Z/h]"""
    h = n // 2; k = len(T)
    F = [shadow(T, i, n) for i in range(k + 1)] + [[0] * n] * (2 * k + 1)
    deep = all(F[j][m] == F[j][(m + h) % n] for m in range(h))
    if not deep: return False, False
    w = [0] * h
    for S in itertools.combinations(T, j):
        s = sum(S) % n
        if s < h: w[s] ^= 1
    rho = [0] * h
    for a in range(0, j + 1):
        for b in range(a + 1, 2 * j - a + 1):
            if a + b != 2 * j: continue
            for S1 in itertools.combinations(T, a):
                for S2 in itertools.combinations(T, b):
                    s = (sum(S1) + sum(S2)) % n
                    if s % 2 == 0: rho[(s // 2) % h] ^= 1
    rhs = [rho[(m - h // 2) % h] for m in range(h)]
    return True, w == rhs

def check_half_arc(rng):
    for n, src in ((16, None), (32, 800)):
        h = n // 2; deep = law = tot = dis = 0
        if src is None:
            gen = ([a + h * x for a, x in enumerate(e) if x is not None] for e in itertools.product((None, 0, 1), repeat=h))
        else:
            gen = ([c + h * rng.randint(0, 1) for c in rng.sample(range(h), rng.randint(2, 9))] for _ in range(src))
        for T in gen:
            if len(T) < 2: continue
            E = erec(T, h)
            for j in range(1, len(T)):
                tot += 1; v = val(E[j], h)
                d, l = half_arc_law(sorted(T), j, n)
                deep += d; law += l
                if (v >= 2 * h) != l or (v >= h) != d: dis += 1
        print(f"(B) n={n}: {tot} fold-injective pairs; deep {deep}; half-arc law holds {law}; disagreements with exact 4|e_j: {dis}")
        assert dis == 0 and law == 0
    # (C) antipodally closed sets satisfy the law at odd j
    n, h = 16, 8; sat = tot = 0
    for kk in range(1, 5):
        for P in itertools.combinations(range(h), kk):
            T = sorted(list(P) + [p + h for p in P])
            for j in range(1, len(T), 2):
                tot += 1; d, l = half_arc_law(T, j, n); sat += (d and l)
    print(f"(C) n=16: antipodally closed T̃ = P ∪ (P+h), odd j: {sat}/{tot} satisfy the law (their odd records vanish)")
    assert sat == tot
    return 0

def main():
    rng = random.Random(55)
    bad = check_lucas() + check_decomposition(rng) + check_half_arc(rng)
    assert bad == 0
    print("\nPASS — NS1003 §55.  The split pairs collapse by Lucas to one power-of-2 block of singles; the carry law is\n"
          "the half-arc identity w ≡ u^{h/2}ρ in F_2[Z/h]; antipodally closed sets satisfy it, fold-injective sets\n"
          "never do in any test.  The identity that separates them is not proved.  The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
