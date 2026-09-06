"""O026 §83 — the theorem in the group ring: the p-group statement, the ℤ/20 counterexample, the quadratic coefficient
bound, and the non-cyclic 2-group results (mass bound, reduction lemma, ℤ/2^k × (ℤ/2)^r).

Vocabulary. G finite abelian, T ⊆ G, M_j(u) = #{X ⊆ T, |X| = j, ΣX = u}. "T is fold-injective at p" = x ↦ px injective on T.
"M periodic under H" ⟺ e_j(T) ∈ (norm of H)·ℤ[G]; for G = ℤ/p^a and |H| = p this is e_j(T) = 0 in ℤ[ζ_{p^a}].

(A) ℤ/20: T = {2,5,7,8,9,16} is pair-free (no 5-gon either), M_3 is 10-periodic, so e_3(T) = 0 in ℤ[ζ_20].
    Its halves are (3,3) and |a_c||a_{3c}| = 1 with a a^* = φ^{±4} ∈ ℤ[(1+√5)/2]: §79's Pell relation, realised in ℚ(√5).
    Exhaustive at N = 20: the gon-free zeros of e_3 are exactly the (3,3) splits at mass 6 and the (4,4) splits at mass 8.
(B) Coefficient bound: M_u ≤ n(n−1)/6 for every u (three-fold count by the smallest element; pairs are 2-cycles of an
    involution); the interval {0..n−1} with 3n < h attains C(n/2, 2) = n(n−2)/8. Asserted exhaustively at h = 8 and on the
    intervals.
(C) Non-cyclic 2-groups, fold-injective T, η of order 2, Ĝ' = {χ : χ(η) = −1}:
    Σ_{Ĝ'}|f|² = N'n, Σ_{Ĝ'}|p_2|² = N'δ, δ = n − #{2(s−t) = η}; Newton 2p_3 = f(3p_2 − f²) + 6 ê_3(χ) at every χ  (Theorem A).
    Reduction (Lemma B): a χ ∈ Ĝ' with χ(d) ≠ 1 on D = (T−T∖0) ∪ (T−T−η) maps T to a pair-free set in μ_{2^k} with e_3 = 0.
    Theorem C: in ℤ/2^k × (ℤ/2)^r every χ with odd first coordinate and χ(η) = −1 resolves — asserted on samples.
    Exhaustive periodicity search over fold-injective sets in (ℤ/4)², ℤ/8×ℤ/2, (ℤ/4)²×ℤ/2: none.
(D) Records are one transform: e_3 = (p_1∗p_1∗p_1 − 3 p_1∗p_2 + 2 p_3)/6 in ℤ[G] with p_ℓ the indicator of the dilate ℓT.
"""
import cmath, itertools, math, random
import numpy as np
random.seed(83)

# ---------- (A) ----------
N, h = 20, 10
T20 = [2, 5, 7, 8, 9, 16]
M = [0] * N
for X in itertools.combinations(T20, 3): M[sum(X) % N] += 1
assert all(M[u] == M[(u + h) % N] for u in range(N))
assert not any((t + h) % N in T20 for t in T20)
assert not any(all((t + k * 4) % N in T20 for k in range(5)) for t in range(4))
A = [t // 2 for t in T20 if t % 2 == 0]; B = [(t - 1) // 2 for t in T20 if t % 2 == 1]
assert (len(A), len(B)) == (3, 3)
ev = lambda S, n, c: sum(cmath.exp(2j * math.pi * ((t * c) % n) / n) for t in S)
for c in (1, 3, 7, 9):
    a, a3 = ev(A, 10, c), ev(A, 10, 3 * c % 10)
    assert abs(abs(a) * abs(a3) - 1) < 1e-9
    phi4 = ((1 + 5 ** 0.5) / 2) ** 4
    assert min(abs(abs(a) ** 2 - phi4), abs(abs(a) ** 2 - 1 / phi4)) < 1e-9
# exhaustive at N = 20: gon-free zeros by (mass, |even|, |odd|)
gons = [frozenset((t + k * 4) % N for k in range(5)) for t in range(4)] + [frozenset((t, t + h)) for t in range(h)]
splits, periodic = {}, {}
units20 = [c for c in range(1, N) if math.gcd(c, N) == 1]
for n in range(3, 11):
    for S in itertools.combinations(range(h), n):
        for b in itertools.product((0, 1), repeat=n):
            T = [s + h * x for s, x in zip(S, b)]
            if any(g <= frozenset(T) for g in gons): continue
            Mv = [0] * N
            for X in itertools.combinations(T, 3): Mv[sum(X) % N] += 1
            if all(abs(sum(Mv[u] * cmath.exp(2j * math.pi * u * c / N) for u in range(N))) < 1e-7 for c in units20):
                e = sum(1 for t in T if t % 2 == 0); key = (n, e, n - e)
                splits[key] = splits.get(key, 0) + 1
                if all(Mv[u] == Mv[(u + h) % N] for u in range(N)): periodic[key] = periodic.get(key, 0) + 1
assert splits == {(6, 3, 3): 40, (8, 4, 4): 20} and periodic == {(6, 3, 3): 40}, (splits, periodic)
print("(A) ℤ/20, gon-free pair-free T with e_3 = 0 in ℤ[ζ_20]: exactly the (3,3) and (4,4) splits", splits, "; 10-periodic:", periodic)

# ---------- (B) ----------
def rows(S, hh):
    n = len(S); W = 1 << n
    bits = np.array([[(w >> i) & 1 for i in range(n)] for w in range(W)], dtype=np.int64)
    R = np.zeros((W, hh), dtype=np.int64); idx = {s: i for i, s in enumerate(S)}
    for a, b, c in itertools.combinations(S, 3):
        base = a + b + c; carry = (base // hh) & 1
        par = bits[:, idx[a]] ^ bits[:, idx[b]] ^ bits[:, idx[c]] ^ carry
        R[:, base % hh] += 1 - 2 * par
    return R
hh = 8
for m in range(1 << hh):
    S = [i for i in range(hh) if m >> i & 1]
    if len(S) < 3: continue
    n = len(S); assert np.abs(rows(S, hh)).max() <= n * (n - 1) // 6
for n in (8, 12, 16, 24, 32):
    cnt = {}
    for X in itertools.combinations(range(n), 3): cnt[sum(X)] = cnt.get(sum(X), 0) + 1
    assert max(cnt.values()) == math.comb(n // 2, 2) <= n * (n - 1) // 6
print("(B) M_u ≤ n(n−1)/6 exhaustive at h = 8; the interval attains C(n/2,2) = n(n−2)/8 (n = 8..32): quadratic, tight to 4/3")

# ---------- (C) ----------
def grp(mods):
    els = list(itertools.product(*[range(m) for m in mods]))
    add = lambda x, y: tuple((a + b) % m for a, b, m in zip(x, y, mods))
    neg = lambda x: tuple((-a) % m for a, m in zip(x, mods))
    chi = lambda c, x: cmath.exp(2j * math.pi * sum(a * b / m for a, b, m in zip(c, x, mods)))
    return els, add, neg, chi
def fold_inj(mods, k, dens, els, add):
    cos = {}
    for x in els: cos.setdefault(add(x, x), []).append(x)
    C = list(cos.values()); out = []
    for _ in range(k):
        T = [c[random.randrange(len(c))] for c in C if random.random() < dens]
        if len(T) >= 3: out.append(T)
    return out
for mods in ((8, 2), (4, 4), (8, 4), (4, 4, 2), (16, 2), (8, 2, 2)):
    els, add, neg, chi = grp(mods); z = tuple(0 for _ in mods)
    etas = [e for e in els if add(e, e) == z and e != z]
    for T in fold_inj(mods, 12, random.choice((0.5, 0.8, 1.0)), els, add):
        n = len(T)
        for eta in etas:
            Gp = [c for c in els if abs(chi(c, eta) + 1) < 1e-9]; Np = len(Gp)
            f = {c: sum(chi(c, t) for t in T) for c in Gp}
            p2 = {c: sum(chi(c, add(t, t)) for t in T) for c in Gp}
            delta = n - sum(1 for s in T for t in T if add(add(s, s), neg(add(t, t))) == eta)
            assert abs(sum(abs(f[c]) ** 2 for c in Gp) - Np * n) < 1e-6
            assert abs(sum(abs(p2[c]) ** 2 for c in Gp) - Np * delta) < 1e-6
            for c in Gp[:6]:
                p3 = sum(chi(c, add(add(t, t), t)) for t in T)
                e3 = sum(chi(c, add(add(X[0], X[1]), X[2])) for X in itertools.combinations(T, 3))
                assert abs(2 * p3 - f[c] * (3 * p2[c] - f[c] ** 2) - 6 * e3) < 1e-6
            if mods[1:] == (2,) * (len(mods) - 1):          # Theorem C: ℤ/2^k × (ℤ/2)^r
                D = set()
                for s in T:
                    for t in T:
                        if s != t: D.add(add(s, neg(t))); D.add(add(add(s, neg(t)), neg(eta)))
                for c in Gp:
                    if c[0] % 2 == 1:
                        assert all(abs(chi(c, d) - 1) > 1e-9 for d in D)
print("(C) Parseval N'n, N'δ and Newton at every χ ∈ Ĝ' hold in six non-cyclic 2-groups; Theorem C's resolving characters verified")
for mods in ((4, 4), (8, 2), (4, 4, 2)):
    els, add, neg, chi = grp(mods); z = tuple(0 for _ in mods)
    etas = [e for e in els if add(e, e) == z and e != z]
    cos = {}
    for x in els: cos.setdefault(add(x, x), []).append(x)
    C = list(cos.values()); d = len(C[0]); total = 0
    for ch in itertools.product(range(d + 1), repeat=len(C)):
        T = [C[i][k - 1] for i, k in enumerate(ch) if k > 0]
        if len(T) < 3: continue
        total += 1
        Mv = {}
        for X in itertools.combinations(T, 3):
            s = add(add(X[0], X[1]), X[2]); Mv[s] = Mv.get(s, 0) + 1
        for eta in etas:
            assert not all(Mv.get(add(u, eta), 0) == Mv[u] for u in Mv), (mods, T, eta)
    print(f"    exhaustive: G = ℤ/{'x'.join(map(str, mods))}, {total} fold-injective sets, no periodic triple count")

# ---------- (D) ----------
def conv(a, b): return np.rint(np.fft.ifft(np.fft.fft(a) * np.fft.fft(b)).real).astype(np.int64)
for NN in (16, 64):
    hh = NN // 2; T = [s + hh * random.randint(0, 1) for s in random.sample(range(hh), hh // 2)]
    v = np.zeros(NN, dtype=np.int64); v[T] = 1
    dil = lambda l: np.bincount([(l * t) % NN for t in T], minlength=NN)
    e3 = (conv(conv(v, v), v) - 3 * conv(v, dil(2)) + 2 * dil(3)) // 6
    Mv = np.zeros(NN, dtype=np.int64)
    for X in itertools.combinations(T, 3): Mv[sum(X) % NN] += 1
    assert np.array_equal(Mv, e3)
print("(D) e_3 = (p_1*p_1*p_1 − 3 p_1*p_2 + 2 p_3)/6 in ℤ[G] (convolutions of the dilates' indicators): verified")
print("OK")
