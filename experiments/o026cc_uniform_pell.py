"""O026 §92 — the Pell step, uniform in the mass and in the prime power.

THEOREM (uniform Pell). Let M be a prime power with 3 a unit mod M, y = ζ_M, A ⊆ ℤ/M fold-injective (flat) with |A| = k,
a = e₁(A), and suppose |a_c|·|a_{3c}| = 1 at every embedding c ∈ (ℤ/M)^×. Put N = a·ā. Then N·σ₃(N) = 1, N is fixed by
⟨9, −1⟩, Tr N = 2k·[K:ℚ]/2 over the fixed field K, and:
  (2) M = 2^m ≥ 8:   K = ℚ(√2), N = k + v√2 with k² − 2v² = 1 — k is a PELL NUMBER: 1, 3, 17, 99, 577, …
  (p ≡ 3 mod 4, 3 a primitive root):  K ∩ ℝ = ℚ, so N = 1, |a_c| ≡ 1, a is a root of unity, k = 1.
  (p ≡ 1 mod 4, 3 a primitive root):  K = ℚ(√p), k² − p v² = 1 — k ∈ {1, 9, 161, …} at p = 5, {1, 649, …} at 13, {1, 33, …} at 17.
Consequence at rung 3: the (k,k) splits whose pair equations collapse to a·b̄ = root of unity are k = 3 and k = 5 (duality
pairs e₀↔e₃, e₁↔e₂ at k = 3 and e₂↔e₃ at k = 5), the transport of §79 gives |a_c||a_{3c}| = 1, so k must be a Pell number:
5 is not (dead, §79), 3 is (the silver triangles), and the parity of §91 kills it. Uniform in m, and no case is left to a census.
"""
import cmath, math, itertools
def res(S, M, c): return sum(cmath.exp(2j * math.pi * ((s * c) % M) / M) for s in S)
def units(M): return [c for c in range(1, M) if math.gcd(c, M) == 1]
def pell(D, xmax):
    return [x for x in range(1, xmax + 1) if (x * x - 1) % D == 0 and math.isqrt((x * x - 1) // D) ** 2 == (x * x - 1) // D]
assert pell(2, 700) == [1, 3, 17, 99, 577] and pell(5, 200) == [1, 9, 161] and pell(13, 700) == [1, 649] and pell(17, 100) == [1, 33]
# (i) 2-power: every set with |a_c||a_3c| = 1 has Pell mass and |a|^2 = k ± v√2
for h in (16, 32):
    odd = list(range(1, h, 2)); masses = {}
    for k in range(1, 7):
        for A in itertools.combinations(range(h), k):
            if any((x + h // 2) % h in A for x in A): continue
            if all(abs(abs(res(A, h, c)) * abs(res(A, h, (3 * c) % h)) - 1) < 1e-9 for c in odd):
                masses[k] = masses.get(k, 0) + 1
                v2 = (k * k - 1) / 2; assert abs(v2 - round(v2)) < 1e-9 and math.isqrt(round(v2)) ** 2 == round(v2)
                N = abs(res(A, h, 1)) ** 2; assert min(abs(N - (k + math.sqrt(v2) * math.sqrt(2))), abs(N - (k - math.sqrt(v2) * math.sqrt(2)))) < 1e-9
    assert set(masses) <= {1, 3}, masses
    print(f"(i) h={h}: masses with |a_c||a_3c| = 1: {masses} — Pell numbers only; |a|² = k ± v√2 verified")
# (ii) the index of <9,-1> is 2 for every 2^m >= 8 (so the fixed field is Q(√2)), and the trace identity N + N' = 2k
for m in range(3, 12):
    h = 2 ** m; H = {(pow(9, i, h) * s) % h for i in range(h) for s in (1, -1)}
    assert len(H) == h // 4
# mean identity: sum over odd c of |a_c|^2 = k h/2 for pair-free A (the trace of N over Q is k h/2, each conjugate h/4 times)
import random; random.seed(92)
for h in (16, 64):
    for _ in range(50):
        k = random.randint(1, h // 2); S = random.sample(range(h // 2), k); A = [s + (h // 2) * random.randint(0, 1) for s in S]
        assert abs(sum(abs(res(A, h, c)) ** 2 for c in range(1, h, 2)) - k * h / 2) < 1e-7
print("(ii) [(ℤ/2^m)^× : ⟨9,−1⟩] = 2 for m = 3..11; Σ_c|a_c|² = k·h/2 on pair-free sets (the trace identity N + N' = 2k)")
# (iii) odd prime powers with 3 a primitive root
def order(g, M):
    o, x = 1, g % M
    while x != 1: x = x * g % M; o += 1
    return o
for M, p, kmax in ((25, 5, 6), (49, 7, 5), (125, 5, 4)):
    U = units(M); assert order(3, M) == len(U)
    H = {(pow(9, i, M) * s) % M for i in range(len(U)) for s in (1, -1)}; d = len(U) // len(H)
    assert d == (2 if p % 4 == 1 else 1)
    found = {}
    for k in range(1, kmax + 1):
        for A in itertools.combinations(range(M), k):
            if len({a % (M // p) for a in A}) < k: continue
            if all(abs(abs(res(A, M, c)) * abs(res(A, M, (3 * c) % M)) - 1) < 1e-9 for c in U): found[k] = found.get(k, 0) + 1
    assert set(found) == {1}, found
    print(f"(iii) M={M} (p={p} ≡ {p % 4} mod 4): index {d}; fold-injective sets with |a_c||a_3c| = 1 exist only at k = 1 " + ("(Pell x²−5y²=1 next has x = 9)" if p == 5 else "(fixed field real part is ℚ)"))
print("OK")
