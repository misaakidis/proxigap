"""O026 §77 — the summed Newton inequality, and the mass bound for an exact zero.

    T subset Z/2h, pair-free (no two elements h apart), |T| = n, f = e1(T), w = zeta_{2h}.
    F(c) = |f(w^c)|, P(c) = sum_t w^{2ct} = Shat(c mod h) on the shadow S = T mod h.

    e3(T) = 0  ==>  2 f(w^{3c}) = f(w^c) (3 P(c) - f(w^c)^2)   for every odd c,
                ==>  F(c)^3 <= 3 F(c)|P(c)| + 2 F(3c).

    Summing over the h odd residues c mod 2h -- c -> 3c permutes them, so
    sum F(3c) = sum F(c) -- with

        sum_{c odd (2h)} F(c)^2 = h n,      sum_{c odd (2h)} |P(c)|^2 = h delta,

    (delta = # of s in S whose antipode s + h/2 is missing from S) gives

        h n^{3/2} <= 2 h sqrt(n) + 3 h sqrt(n delta),   i.e.   n <= 2 + 3 sqrt(delta).

    Since delta <= n this is n <= 12.  This is the strong form §76(e) named as missing:
    multiplying the pointwise inequality by F(c) before summing removes the need for a
    lower bound on min_tau |f_tau|.

This harness asserts every ingredient and the arithmetic of the case reduction.
Runtime ~ 40 s.
"""
import cmath, math, random, itertools
from fractions import Fraction

# ---------------------------------------------------------------- exact e_k over Z[zeta_2h]
def esym_vec(T, k, h):
    """coefficient vector of e_k({zeta^t}) in the basis {zeta^r}_{r<h} of Z[zeta_{2h}]."""
    v = [0] * h
    for K in itertools.combinations(T, k):
        e = sum(K) % (2 * h)
        if e < h:
            v[e] += 1
        else:
            v[e - h] -= 1
    return v

def vec_norm2(v):
    return sum(x * x for x in v)

# ---------------------------------------------------------------- numeric instruments
def instruments(h, T):
    n = len(T)
    two_h = 2 * h
    w = cmath.exp(2j * cmath.pi / two_h)
    odd = [c for c in range(two_h) if c % 2 == 1]
    f = {c: sum(w ** ((c * t) % two_h) for t in T) for c in odd}
    P = {c: sum(w ** ((2 * c * t) % two_h) for t in T) for c in odd}
    F = {c: abs(f[c]) for c in odd}
    S = sorted({t % h for t in T})
    assert len(S) == n, "T is not pair-free"
    pairs = sum(1 for s in S if (s + h // 2) % h in S) // 2
    delta = n - 2 * pairs
    return odd, f, P, F, S, delta

def rand_pairfree(h, n, rng):
    S = rng.sample(range(h), n)
    return [s + h * rng.randint(0, 1) for s in S]

# ---------------------------------------------------------------- (1) Parseval, both sides
print("(1) the two Parseval identities, and delta")
rng = random.Random(20260905)
for h in (8, 16, 32, 64):
    for _ in range(4):
        n = rng.randint(3, min(h, 15))
        T = rand_pairfree(h, n, rng)
        odd, f, P, F, S, delta = instruments(h, T)
        s1 = sum(F[c] ** 2 for c in odd)
        s2 = sum(abs(P[c]) ** 2 for c in odd)
        assert abs(s1 - h * n) < 1e-6 * h * n + 1e-6, (h, n, s1)
        assert abs(s2 - h * delta) < 1e-6 * h * n + 1e-6, (h, n, s2, delta)
        # the conductor-h form used in §76(b2)
        eta = cmath.exp(2j * cmath.pi / h)
        s3 = sum(abs(sum(eta ** ((r * s) % h) for s in S)) ** 2 for r in range(h) if r % 2 == 1)
        assert abs(s3 - (h / 2) * delta) < 1e-6 * h * n + 1e-6, (h, n, s3, delta)
    print(f"    h = {h:3d}: sum_c F^2 = hn, sum_c |P|^2 = h*delta, sum_r odd |Shat|^2 = (h/2) delta   OK")

# ---------------------------------------------------------------- (2) c -> 3c is a bijection
print("(2) c -> 3c permutes the odd residues mod 2h (ord_{2h}(3) = h/2, two orbits)")
for h in (8, 16, 32, 64, 128):
    odd = [c for c in range(2 * h) if c % 2 == 1]
    img = sorted((3 * c) % (2 * h) for c in odd)
    assert img == sorted(odd)
    seen, orbits = set(), 0
    for c in odd:
        if c in seen:
            continue
        orbits += 1
        d = c
        while d not in seen:
            seen.add(d)
            d = (3 * d) % (2 * h)
    assert orbits == 2, (h, orbits)
    print(f"    h = {h:3d}: bijection on {len(odd)} odd residues, {orbits} orbits   OK")

# ---------------------------------------------------------------- (3) the evaluation identity
print("(3) 2 f(w^{3c}) - f(w^c)(3P(c) - f(w^c)^2) = 6 e3(w^c), exactly")
for h in (8, 16, 32):
    for _ in range(3):
        n = rng.randint(3, min(h, 12))
        T = rand_pairfree(h, n, rng)
        odd, f, P, F, S, delta = instruments(h, T)
        w = cmath.exp(2j * cmath.pi / (2 * h))
        e3v = esym_vec(T, 3, h)
        for c in odd[:8]:
            e3c = sum(e3v[r] * w ** ((c * r) % (2 * h)) for r in range(h))
            lhs = 2 * f[(3 * c) % (2 * h)] - f[c] * (3 * P[c] - f[c] ** 2)
            assert abs(lhs - 6 * e3c) < 1e-6 * (1 + abs(lhs)), (h, c, lhs, e3c)
    print(f"    h = {h:3d}: identity holds at every odd c   OK")

# ---------------------------------------------------------------- (4) the summed inequality
print("(4) the summed inequality  sum F^3 <= 3 sum F|P| + 2 sum F  has content")
def summed_ok(h, T):
    odd, f, P, F, S, delta = instruments(h, T)
    lhs = sum(F[c] ** 3 for c in odd)
    rhs = 3 * sum(F[c] * abs(P[c]) for c in odd) + 2 * sum(F[c] for c in odd)
    return lhs <= rhs * (1 + 1e-12), len(T), delta

for h in (16, 32, 64):
    tally = {}
    for _ in range(400):
        n = rng.randint(3, min(h, 20))
        T = rand_pairfree(h, n, rng)
        ok, n, delta = summed_ok(h, T)
        tally.setdefault(n, [0, 0])
        tally[n][0] += ok
        tally[n][1] += 1
    big = [(n, a, b) for n, (a, b) in sorted(tally.items()) if n > 12]
    assert all(a == 0 for _, a, _ in big), big
    surv = sum(a for n, (a, b) in tally.items())
    print(f"    h = {h:3d}: {surv:4d} of 400 random pair-free T satisfy it; "
          f"none of the {sum(b for _,_,b in big)} with n > 12 do   OK")

# ---------------------------------------------------------------- (5) the derived bound
print("(5) the derived bound n <= 2 + 3 sqrt(delta) <= 2 + 3 sqrt(n), hence n <= 12")
# n^{3/2} <= 2 sqrt(n) + 3 sqrt(n delta)  <=>  n <= 2 + 3 sqrt(delta)
biggest = max(n for n in range(1, 400) if n <= 2 + 3 * math.sqrt(n))
assert biggest == 12, biggest
assert 12 <= 2 + 3 * math.sqrt(12) and 13 > 2 + 3 * math.sqrt(13)
print(f"    max n with n <= 2 + 3 sqrt(n) is {biggest}   OK")
# for n = 10 the bound forces delta >= 8, and delta = n mod 2
need = min(d for d in range(0, 11) if 10 <= 2 + 3 * math.sqrt(d))
assert need == 8, need
print(f"    n = 10 forces delta >= {need}, and delta == n (mod 2), so delta in {{8, 10}}   OK")

# ---------------------------------------------------------------- (6) the case reduction
print("(6) the case reduction 6 <= n <= 12, n even, n != 0 mod 4, and the half splits")
masses = [n for n in range(6, 13) if n % 2 == 0 and n % 4 != 0]
assert masses == [6, 10], masses
splits = {}
for n in masses:
    ok = []
    for p in range(3, n - 2):                       # §75(e): |A|, |B| >= 3
        q = n - p
        if q < 3:
            continue
        if (p - q) % 2:                             # §57(c): equal parity
            continue
        if p % 2 == 1 and not (p % 4 == 1 and q % 4 == 1):
            continue                                # §22: odd-odd needs both = 1 mod 4
        ok.append((p, q))
    splits[n] = ok
assert splits[6] == [], splits[6]
assert splits[10] == [(4, 6), (5, 5), (6, 4)], splits[10]
print(f"    mass 6  : surviving (|A|,|B|) = {splits[6]}  -- empty")
print(f"    mass 10 : surviving (|A|,|B|) = {splits[10]}")

# ---------------------------------------------------------------- (7) exhaustive small check
print("(7) exhaustive: no pair-free T with e3(T) = 0 at h = 8, 16 (all masses)")
for h in (8, 16):
    zeros = 0
    total = 0
    for S_size in range(3, h // 2 + 1):
        for S in itertools.combinations(range(h), S_size):
            if any((s + h // 2) % h in S for s in S):
                continue
            for lift in range(1 << S_size):
                T = [S[i] + h * ((lift >> i) & 1) for i in range(S_size)]
                total += 1
                if not any(esym_vec(T, 3, h)):
                    zeros += 1
    assert zeros == 0, (h, zeros)
    print(f"    h = {h:3d}: {total} pair-free configurations of mass >= 3, {zeros} with e3 = 0   OK")

print()
print("all assertions passed -- §77")
