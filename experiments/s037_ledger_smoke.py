#!/usr/bin/env python3
"""S037 smoke test: the discriminant-ledger valuation formulas, exact arithmetic.

Ring: Z[zeta_N], N = 2h a 2-power, as Z[x]/(x^h + 1). q = (1 - x), v(2) = h.
v(alpha) computed by exact w-adic digit extraction (all monomial valuations
i + h*v2(c_i) are distinct, so the first odd digit index is the valuation).
"""
import itertools, random

rng = random.Random(37)

def pmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k >= h:
                        out[k - h] -= ai * bj
                    else:
                        out[k] += ai * bj
    return out

def zeta(e, h):
    """zeta^e in Z[x]/(x^h+1), e mod 2h."""
    e %= 2 * h
    out = [0] * h
    if e < h:
        out[e] = 1
    else:
        out[e - h] = -1
    return out

def psub(a, b):
    return [x - y for x, y in zip(a, b)]

def val(a, h, cap=None):
    """q-adic valuation; None if 0 up to cap digits."""
    a = list(a)
    if cap is None:
        cap = 40 * h
    for i in range(cap):
        s = sum(a)
        if s % 2:
            return i
        # subtract digit 0 (it's 0 here) and divide by (1-x):
        # b_0 = a_0 - s/2 ; b_j = b_{j-1} + a_j
        b = [0] * h
        b[0] = a[0] - s // 2
        for j in range(1, h):
            b[j] = b[j - 1] + a[j]
        a = b
    return None

def v2(x):
    if x == 0:
        return None
    r = 0
    while x % 2 == 0:
        x //= 2; r += 1
    return r

for h in (8, 16):
    N = 2 * h
    for trial in range(20):
        H = h  # pairs {t, t+h} in Z/N
        ps = rng.sample(range(H), rng.randrange(3, 7))
        T = sorted((p + H * rng.getrandbits(1)) % N for p in ps)
        m = len(T)
        # ruler masses
        E = sum(2 ** v2((a - b) % N) for a in T for b in T if a != b)
        # disc(g) = prod_{i<j} (u_i - u_j)^2
        disc = [0] * h; disc[0] = 1
        for a, b in itertools.combinations(T, 2):
            d = psub(zeta(a, h), zeta(b, h))
            disc = pmul(disc, pmul(d, d, h), h)
        assert val(disc, h) == E, (h, T, val(disc, h), E)
        # per-point: g'(u_i) has valuation E_i = sum_j 2^{v2(d_ij)}
        for a in T:
            gp = [0] * h; gp[0] = 1
            for b in T:
                if b != a:
                    gp = pmul(gp, psub(zeta(a, h), zeta(b, h)), h)
            Ei = sum(2 ** v2((a - b) % N) for b in T if b != a)
            assert val(gp, h) == Ei, (h, T, a, val(gp, h), Ei)
        # disc(gbar) = prod_{i<j} (u_i^2 - u_j^2)^2 : valuation 2E (pair-free)
        discb = [0] * h; discb[0] = 1
        for a, b in itertools.combinations(T, 2):
            d = psub(zeta(2 * a, h), zeta(2 * b, h))
            discb = pmul(discb, pmul(d, d, h), h)
        assert val(discb, h) == 2 * E, (h, T, val(discb, h), 2 * E)
        # Res(g(z), g(-z)) = +- prod_{i,j}(u_i+u_j): valuation mh + E
        res = [0] * h; res[0] = 1
        for a in T:
            for b in T:
                s = [x + y for x, y in zip(zeta(a, h), zeta(b, h))]
                res = pmul(res, s, h)
        assert val(res, h) == m * h + E, (h, T, val(res, h), m * h + E)
        # non-pair-free control: disc(gbar) = 0
        if trial == 0:
            Tb = T + [(T[0] + h) % N]
            discc = [0] * h; discc[0] = 1
            for a, b in itertools.combinations(Tb, 2):
                d = psub(zeta(2 * a, h), zeta(2 * b, h))
                discc = pmul(discc, pmul(d, d, h), h)
            assert all(c == 0 for c in discc), "control failed"
        # factorization z^N - 1 = +- g(z) g(-z) E(z^2) at the level of root
        # multisets: mu_N = T u (-T) u pullback(shadow complement)
        shadow = sorted((2 * a) % N for a in T)
        assert len(set(shadow)) == m
        comp = sorted(set(range(0, N, 2)) - set(shadow))  # mu_h inside mu_N as even exps
        roots = sorted(T + [(a + h) % N for a in T]
                       + [e // 2 for e in comp] + [e // 2 + h for e in comp])
        assert roots == list(range(N)), (T, roots)
print("S037 smoke: all valuation-ledger formulas verified (disc g = E, "
      "g'(u_i) = E_i, disc gbar = 2E, Res = mh + E, factorization).")
