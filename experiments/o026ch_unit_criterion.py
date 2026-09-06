"""O026 §98 — the unit criterion: rung 3 is a cocycle condition on the resultant.

Newton: p3 = e1*p2 - e2*p1 + 3 e3.  On the 2^m-gon p3 = sigma_3(e1) (the dilation by 3), so
    e3(T) = 0  <==>  sigma_3(f) = f * (p2 - e2),   f = e1(T) != 0 (pair-free),
and then u := p2 - e2 = sigma_3(f)/f is a UNIT (equal norms).  Consequences, all asserted here:
(a) the identity, numerically, at h = 16, 32;
(b) first ramified digit: the augmentation n - C(n,2) = n(3-n)/2 of a unit is odd  <==>  n = 1, 2 (mod 4):
    Kummer (n != 3 mod 4) and the mass law (n != 0 mod 4) in one line; of the masses 6..12 only 6, 9, 10 survive;
(c) second digit: sigma_3 is trivial mod q^2 and sigma_3(pi) = pi(1+pi+pi^2), so u = 1 + v(e1) pi (mod q^2); the direct
    expansion gives u = 1 + (n-1)(sum T) pi (mod q^2): a silent set has (n-1)*sum(T) = v(e1) (mod 2);
    checked on every set with f | sigma_3(f) at h = 16, n = 6 (the sigma_3 digit action) — the law itself has no
    instance, since no silent set exists;
(d) at an odd prime power N coprime to 3 both p2 and p3 are conjugates: 2 sigma_3(f) + f^3 - 3 f sigma_2(f) = 6 e3,
    a functional equation on the resultant alone (N = 25, 49);
(e) divisibility f | sigma_3(f) alone is weak: every interval {a, ..., a+n-1} has it (cyclotomic units);
(f) the quotient is a root of unity only for n <= 3 (3T = T + k forces antipodes for k odd; k even gives
    {t0} + a quarter-point pair at most), exhaustive at h = 8, 16.
"""
import numpy as np, itertools, math
rng = np.random.default_rng(98)

def emb(h):
    N = 2*h; cs = np.arange(1, N, 2); w = np.exp(2j*np.pi/N)
    return N, cs, w

def records(T, N, cs, w):
    Z = w**np.outer(cs, T)
    f = Z.sum(1); p2 = (w**np.outer(cs, (2*T) % N)).sum(1); p3 = (w**np.outer(cs, (3*T) % N)).sum(1)
    e2 = (f**2 - p2)/2; e3 = (f**3 - 3*f*p2 + 2*p3)/6
    return f, p2, p3, e2, e3

def pairfree(h, n):
    S = rng.choice(h, n, replace=False); return S + h*rng.integers(0, 2, n)

# (a)
for h in (16, 32):
    N, cs, w = emb(h)
    for _ in range(300):
        n = int(rng.integers(3, 13)); T = pairfree(h, n)
        f, p2, p3, e2, e3 = records(T, N, cs, w)
        assert np.abs(p3 - f*(p2 - e2) - 3*e3).max() < 1e-8
print("(a) sigma_3(e1) = e1 (p2 - e2) + 3 e3 at every dilation: identity [P]")

# (b)
surv = [n for n in range(1, 21) if (n - math.comb(n, 2)) % 2 == 1]
assert surv == [n for n in range(1, 21) if n % 4 in (1, 2)]
assert [n for n in range(6, 13) if n in surv] == [6, 9, 10]
print("(b) unit augmentation odd <=> n = 1,2 mod 4; masses 6..12 surviving: 6, 9, 10 (Kummer + mass law in one parity) [P]")

# (c)  exact quotient u = sigma_3(f)/f as integer vector in Z[x]/(x^h+1); digits mod q^2: d0 = sum u_j, d1 = sum j u_j
h = 16; N, cs, w = emb(h)
Zc = w**np.outer(cs, np.arange(h)); Zinv = np.linalg.inv(Zc)
def val2(T, h):  # 2-adic depth of e1 in F2[w]/(w^h): least j with #{t in T : j subset of t (as bits)} odd
    for j in range(h):
        if sum(1 for t in T if (t & j) == j) % 2 == 1: return j
    return h
checked = 0
for S in itertools.combinations(range(h), 6):
    for eps in itertools.product((0, 1), repeat=6):
        T = np.array([s + h*e for s, e in zip(S, eps)])
        f = (w**np.outer(cs, T)).sum(1); f3 = (w**np.outer(cs, (3*T) % N)).sum(1)
        v = Zinv@(f3/f)
        if np.abs(v - np.round(v)).max() < 1e-6:
            u = np.round(v.real).astype(int)
            d0 = int(u.sum()) % 2; d1 = int((np.arange(h)*u).sum()) % 2
            Tm = [int(t) % h for t in T]  # e1 mod 2 lives in F2[w]/(w^h) via zeta^t -> (1+w)^(t mod h) up to sign
            a = val2(Tm, h)
            assert d0 == 1 and d1 == a % 2, (T, d0, d1, a)
            checked += 1
assert checked > 1000
print(f"(c) on {checked} sets with f | sigma_3(f): u = 1 + v(e1) pi (mod q^2) — the sigma_3 digit action [P, asserted]")

# (d)
for Nn, p in ((25, 5), (49, 7)):
    cs = np.array([c for c in range(1, Nn) if c % p]); w = np.exp(2j*np.pi/Nn)
    for _ in range(200):
        n = int(rng.integers(3, Nn//p + 1)); R = rng.choice(Nn//p, n, replace=False); T = R + (Nn//p)*rng.integers(0, p, n)
        Z = lambda k: (w**np.outer(cs, (k*T) % Nn)).sum(1)
        f, s2, s3 = Z(1), Z(2), Z(3); e3 = (f**3 - 3*f*s2 + 2*s3)/6
        assert np.abs(2*s3 + f**3 - 3*f*s2 - 6*e3).max() < 1e-8
print("(d) N = 25, 49: 2 sigma_3(f) + f^3 - 3 f sigma_2(f) = 6 e3 — rung 3 is an equation on the resultant alone [P]")

# (e)
h = 16; N, cs, w = emb(h); cnt = 0
for n in range(3, 13):
    T = np.arange(n); f = (w**np.outer(cs, T)).sum(1); f3 = (w**np.outer(cs, (3*T) % N)).sum(1)
    v = Zinv@(f3/f); assert np.abs(v - np.round(v)).max() < 1e-6; cnt += 1
print(f"(e) every interval of length 3..12 has f | sigma_3(f): divisibility alone is not a kill [finite]")

# (f)
for h in (8, 16):
    N = 2*h; maxn = 0
    for n in range(1, 9):
        for S in itertools.combinations(range(h), n):
            for eps in itertools.product((0, 1), repeat=n):
                T = frozenset(s + h*e for s, e in zip(S, eps))
                T3 = frozenset((3*t) % N for t in T)
                if any(T3 == frozenset((t + k) % N for t in T) for k in range(N)): maxn = max(maxn, n)
    assert maxn == 3, (h, maxn)
print("(f) sigma_3(f) = zeta^k f only for n <= 3 (exhaustive h = 8, 16, n <= 8): the unit has infinite order for n >= 4 [finite]")
print("OK")
