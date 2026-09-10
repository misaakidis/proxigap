#!/usr/bin/env python3
"""NS1003 §54 — THE FROBENIUS TOWER: the 2-adic layers of e_j(T) at conductor n are the shadows of the SAME
integer set at conductors 2n, 4n, …; the shallow valuation is a Lucas-digit count; (K1⁺) is a statement over F_2.

T ⊂ Z/n fold-injective, n = 2h; T̃ ⊂ [0,n) its integer lift, viewed in Z/2n.  With E_S^{(N)}(X) = ∏(1+ζ_N^sX):
 (A) EXACT:  e_j^{(n)}(T) = e_j^{(2n)}(T̃)² + 2(−1)^j Σ_{i<j} (−1)^i e_i^{(2n)}(T̃) e_{2j−i}^{(2n)}(T̃)
     (from E^{(2n)}(X)E^{(2n)}(−X) = E^{(n)}(−X²)).  Mod 4: e_j(T) ≡ Sq(ē_j(T̃)) + 2 Σ_{i<j} ē_i ē_{2j−i}, ē in
     A' = F_2[Z/n] = F_2[z]/(z^n), u = ζ_{2n} mod 2 = 1+z, Sq = lift-and-square.  Corollary: ē_j^{(n)}(T) = ē_j(T̃)².
 (B) ε := (1−ζ_{2n})^n/2 mod 2 = u^h  (n = 4..64), so with ν := z^h = 1 + u^h:
     2 | e_j(T) ⟺ ē_j(T̃) ∈ νA';  4 | e_j(T) ⟺ ē_j(T̃) = νw and u^h w² = Σ_{i<j} ē_i(T̃) ē_{2j−i}(T̃) in A'.
     Verified against exact valuations: 0 disagreements (n = 16 exhaustive, 32 sampled).
 (C) THE DIGIT FORMULA (Lucas):  ē_j(T̃) = Σ_m d_m z^m with d_m = #{S ⊂ T̃ : |S| = j, m ⊆_bits ΣS} mod 2, and
     THE SHALLOW VALUATION LAW:  v(e_j(T)) = m_0 := min{m : d_m = 1} whenever m_0 < h.  0 failures.
 (D) deep regime (m_0 ≥ h): v(e_j(T)) = min(m_0, h + ½ v_{2n}(y)), y = Σ_{i<j} ±e_i(T̃)e_{2j−i}(T̃), unless tie.
 (E) NEWTON FORM of the ν-ladder: the section enters only through its power sums,
     G_i(s) = Σ_{l=1}^{i} ē_{i−l}(V) p_l(s),  p_l(s) = Σ_{v∈s} u^{lv}.
 (F) LEMMA: with D = u d/du, D(R) = F_j^os · F_j^es (odd-/even-exponent parts of ē_j(T̃)); both factors lie in νA'
     when ē_j(T̃) does, so R is a Frobenius image throughout the deep regime and the carry law is ONE equation.
 (G) COUNTING FORM: 4 | e_j(T) ⟺ N_j(m) ≡ N_j(m+h) and N_j(m) ≡ R_{2m−h} (mod 2) for all m, with
     N_j(m) = #{S ⊂ T̃ : |S| = j, ΣS ≡ m (n)} and R_l = #{(S₁,S₂): |S₁|<|S₂|, |S₁|+|S₂| = 2j, ΣS₁+ΣS₂ ≡ l (n)}.
"""
import itertools, random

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
def embed(x, L):
    r = [0] * (2 * L)
    for i, c in enumerate(x): r[2 * i] += c
    return r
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
def to_z(a, n):
    c = [0] * n
    for i in range(n):
        if a[i]:
            for t in range(n):
                if (t & ~i) == 0: c[t] ^= 1
    return c
def from_z(c, n):
    a = [0] * n
    for t in range(n):
        if c[t]:
            for i in range(t + 1):
                if (i & ~t) == 0: a[i] ^= 1
    return a
def Sq(a, n):
    x = [int(c) for c in a]; return mod(mul(x, x, n), 4)
def eps(n):
    x = [1] + [0] * (n - 1); om = [1, -1] + [0] * (n - 2)
    for _ in range(n): x = mul(x, om, n)
    assert all(c % 2 == 0 for c in x)
    return [(c // 2) % 2 for c in x]
def digits(T, j, n):
    d = [0] * n
    for S in itertools.combinations(T, j):
        s = sum(S)
        for m in range(n):
            if (m & ~s) == 0: d[m] ^= 1
    return d
def foldinj(n):
    h = n // 2
    for e in itertools.product((None, 0, 1), repeat=h):
        T = [a + h * x for a, x in enumerate(e) if x is not None]
        if len(T) >= 2: yield T
def sample_T(n, rng, kmax):
    h = n // 2; k = rng.randint(2, min(h, kmax))
    return [c + h * rng.randint(0, 1) for c in rng.sample(range(h), k)]

def check_A(rng):
    bad = bad4 = tot = 0
    for n in (8, 16, 32):
        h = n // 2
        for _ in range(40):
            T = sample_T(n, rng, 9); k = len(T); E = erec(T, h); Et = erec(T, n)
            for j in range(1, k + 1):
                rhs = mul(Et[j], Et[j], n)
                for i in range(j):
                    term = mul(Et[i], Et[2 * j - i] if 2 * j - i <= k else [0] * n, n)
                    rhs = add(rhs, [2 * ((-1) ** (j + i)) * c for c in term])
                tot += 1
                if embed(E[j], h) != rhs: bad += 1
                eb = [mod(Et[i], 2) for i in range(k + 1)] + [[0] * n] * (2 * k)
                m4 = Sq(eb[j], n)
                for i in range(j): m4 = add(m4, [2 * c for c in amul(eb[i], eb[2 * j - i], n)])
                if mod(embed(E[j], h), 4) != mod(m4, 4): bad4 += 1
    print(f"(A) exact Frobenius identity: {tot} records, {bad} failures; mod-4 shadow form: {bad4} failures")
    assert bad == 0 and bad4 == 0
    return 0

def check_B_C_D(rng):
    for n in (4, 8, 16, 32, 64):
        assert eps(n) == [1 if i == n // 2 else 0 for i in range(n)], n
    print("(B) ε = (1−ζ_{2n})^n/2 mod 2 = u^h for n = 4, 8, 16, 32, 64")
    res = {}
    for n, src in ((16, list(foldinj(16))), (32, [sample_T(32, rng, 12) for _ in range(1500)])):
        h = n // 2; ep = eps(n); tot = dis = 0; shallow = deep = 0; badv = 0; tie = 0; badD = 0; d2 = d4 = 0
        for T in src:
            k = len(T); E = erec(T, h); Et = erec(T, n)
            eb = [mod(Et[i], 2) for i in range(k + 1)] + [[0] * n] * (2 * k + 1)
            for j in range(1, k):
                tot += 1; v = val(E[j], h)
                d = digits(T, j, n)
                assert to_z(eb[j], n) == d                       # (C) digit formula
                zj = d
                div2 = all(c == 0 for c in zj[:h]); div4 = False
                if div2:
                    w = from_z(zj[h:] + [0] * h, n)
                    lhs = amul(ep, amul(w, w, n), n); rhs = [0] * n
                    for i in range(j): rhs = aadd(rhs, amul(eb[i], eb[2 * j - i], n))
                    div4 = (lhs == rhs)
                if div2 != (v >= h) or div4 != (v >= 2 * h): dis += 1
                d2 += div2; d4 += div4
                m0 = next((m for m in range(n) if d[m]), None)
                if m0 is not None and m0 < h:
                    shallow += 1
                    if v != m0: badv += 1
                else:
                    deep += 1
                    # (D): v = min(m0, h + v_{2n}(y)/2) unless tie
                    y = [0] * n
                    for i in range(j):
                        term = mul(Et[i], Et[2 * j - i] if 2 * j - i <= k else [0] * n, n)
                        y = add(y, [((-1) ** (j + i)) * c for c in term])
                    vy = val(y, n); m0v = val(Et[j], n)
                    a, b = m0v, h + vy / 2
                    if a == b: tie += 1
                    elif v != min(a, b): badD += 1
        res[n] = (tot, dis, shallow, badv, deep, tie, badD, d2, d4)
        print(f"(B,C,D) n={n}: {tot} pairs; char-2 criterion vs exact valuation: {dis} disagreements (2|e_j: {d2}, 4|e_j: {d4}); "
              f"shallow law v = m_0: {shallow} pairs, {badv} failures; deep: {deep}, formula v = min(m_0, h+v(y)/2): {badD} failures, {tie} ties")
    assert all(r[1] == 0 and r[3] == 0 and r[6] == 0 and r[8] == 0 for r in res.values())
    assert res[16][0] == 28432 and res[16][4] == 256 and res[16][7] == 256
    return 0

def check_E(rng):
    bad = tests = 0
    for n in (16, 32):
        h = n // 2
        for _ in range(40):
            k = rng.randint(2, min(h, 9)); V = sorted(rng.sample(range(h), k)); s = [v for v in V if rng.randint(0, 1)]
            EV = erec(V, n); g = [mod(EV[i], 2) for i in range(k + 1)] + [[0] * n] * (2 * k)
            for i in range(1, k + 1):
                G = [0] * n
                for v in s:
                    Em = erec([u for u in V if u != v], n)
                    G = aadd(G, amul(mod(mono(v, n), 2), mod(Em[i - 1], 2), n))
                N = [0] * n
                for l in range(1, i + 1):
                    p = [0] * n
                    for v in s: p[(l * v) % n] ^= 1
                    N = aadd(N, amul(g[i - l], p, n))
                tests += 1
                if G != N: bad += 1
    print(f"(E) Newton form G_i(s) = Σ_l ē_{{i−l}}(V) p_l(s): {tests} tests, {bad} failures")
    assert bad == 0
    return 0

def check_F_G(rng):
    """(F) D(R) = F_j^os · F_j^es exactly, D = u d/du; (G) the counting carry law ⟺ 4 | e_j(T)."""
    for n, src in ((16, list(foldinj(16))), (32, [sample_T(32, rng, 12) for _ in range(1200)])):
        h = n // 2; badF = badG = tot = 0; deep = 0; frob_deep = 0
        for T in src:
            k = len(T); Et = erec(T, n); E = erec(T, h)
            F = [mod(Et[i], 2) for i in range(k + 1)] + [[0] * n] * (2 * k + 1)
            for j in range(1, k):
                tot += 1
                R = [0] * n
                for i in range(j): R = aadd(R, amul(F[i], F[2 * j - i], n))
                DR = [c if m % 2 else 0 for m, c in enumerate(R)]
                os_ = [c if m % 2 else 0 for m, c in enumerate(F[j])]; es_ = [c if m % 2 == 0 else 0 for m, c in enumerate(F[j])]
                if DR != amul(os_, es_, n): badF += 1
                v = val(E[j], h); Nj = F[j]
                if v >= h:
                    deep += 1
                    if not any(DR): frob_deep += 1
                law = all(Nj[m] == Nj[(m + h) % n] for m in range(n)) and all(Nj[m] == R[(2 * m - h) % n] for m in range(n))
                if law != (v >= 2 * h): badG += 1
        print(f"(F,G) n={n}: {tot} pairs; D(R) = F_j^os·F_j^es: {badF} failures; deep pairs {deep}, R a Frobenius image in {frob_deep} of them; "
              f"counting carry law vs exact 4|e_j: {badG} disagreements")
        assert badF == 0 and badG == 0 and frob_deep == deep
    return 0

def main():
    rng = random.Random(54)
    bad = check_A(rng) + check_B_C_D(rng) + check_E(rng) + check_F_G(rng)
    assert bad == 0
    print("\nPASS — NS1003 §54.  The 2-adic layers of e_j(T) at conductor n are the shadows of the same integer set\n"
          "one conductor up (Frobenius identity); the shallow valuation is the Lucas-digit count\n"
          "v(e_j(T)) = min{m : #{S : m ⊆ ΣS} odd}; (K1⁺) is a statement over F_2 in the digits d_m; the section\n"
          "enters only through its power sums; D(R) = F_j^os·F_j^es makes the carry law one equation, in counts\n"
          "N_j(m) ≡ N_j(m+h) ≡ R_{2m−h}.  (R1) remains open.  The prize is not proved.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
