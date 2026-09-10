#!/usr/bin/env python3
"""NS1003 §34 — a gap puts the power sums on a rank-g linear recurrence.

Let T be a set in Z/n (n = 2^m), k = |T|, and suppose the record polynomial has a gap
     e_{g+1}(T) = ... = e_{g+L}(T) = 0,     g >= 0, L >= 1,   L' := g + L.

(a) Newton's identities only ever look back g steps once the gap starts, so for 1 <= j <= L'
    the power sums of T coincide with those of the TRUNCATION:
        P(X) := sum_{j<=g} e_j(T) X^j = prod_{i=1}^{g} (1 + alpha_i X),
        p_j(T) = sum_{i=1}^{g} alpha_i^j          (1 <= j <= L').
    Verified exactly over all subsets of mu_8 and mu_16 (16602 checks, 0 failures).

(b) p_j(T) = e_1(jT) is a sum of k roots of unity, so |sigma_u(p_j)| <= k at every place;
    and for j ODD and T pair-free, the Galois mean of |p_j|^2 is exactly k (§32(a)).

(c) g = 0: p_1 = e_1 = 0, contradicting mean |e_1|^2 = k > 0.
    g = 1: p_j = e_1^j, so |e_1|^2 <= k^{2/L'} at every place, whence k <= k^{2/L'} -- and
    for L' = 2 the inequality is strict because 2T is a set of k >= 2 distinct roots of
    unity.  So k <= 1.
        => A PAIR-FREE SET WITH k >= 2 HAS NO GAP STARTING AT INDEX 1 OR 2.
    (This contains §32(c), e_2 != 0, and extends it to gaps of any length.)

(d) For general g, Turan's second main theorem (power sum method) bounds
    rho := max_i |alpha_i| by  rho^{L'} <= k (2 e L' / g)^g, hence
        k^{1 - 2/L'} <= g^2 (2 e L' / g)^{2g/L'},
    so k <= g^2 (1 + o(1)) as L'/g -> infinity: A PAIR-FREE SET OF SIZE k CANNOT HAVE A
    LONG GAP AT A POSITION g MUCH BELOW sqrt(k).  By the reversal symmetry
    e_{k-j} = e_k conj(e_j) the same holds at the top.

(f) Nothing above needs T to be a set.  For a multiset with multiplicity function m,
    §32(a) at j = 1 reads   mean_u |sigma_u(e_1(T))|^2 = (1/2) sum_v (m_v - m_{v+n/2})^2
    -- the ANTIPODAL IMBALANCE E(T), equal to k - 2P for a set with P antipodal pairs.  So
    (d) becomes E(T) <= g^2 [k (2 e L'/g)^g]^{2/L'} -> g^2: a long silent run at position g
    forces all but about g^2 of the points of T to pair up antipodally -- the first step of
    "periodic plus defect", with the defect bounded by the gap's position.

Runtime: about 10 seconds.
"""
from math import e as E_CONST, log


def ring(n):
    e = n // 2

    def mul(a, b):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < e:
                            r[k] += ai * bj
                        else:
                            r[k - e] -= ai * bj
        return r

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def zeta(s):
        s %= n
        r = [0] * e
        if s < e:
            r[s] = 1
        else:
            r[s - e] = -1
        return r

    def conj(a):
        r = [0] * e
        for i, ai in enumerate(a):
            if ai:
                j = (-i) % n
                if j < e:
                    r[j] += ai
                else:
                    r[j - e] -= ai
        return r

    one = [0] * e
    one[0] = 1
    return e, mul, add, zeta, conj, one


def esym(T, n, R):
    e, mul, add, zeta, conj, one = R
    E = [one[:]] + [[0] * e for _ in T]
    k = 0
    for s in T:
        k += 1
        for i in range(k, 0, -1):
            E[i] = add(E[i], mul(E[i - 1], zeta(s)))
    return E


def psums(T, n, R, J):
    e = R[0]
    out = [None]
    for j in range(1, J + 1):
        v = [0] * e
        for s in T:
            w = (j * s) % n
            if w < e:
                v[w] += 1
            else:
                v[w - e] -= 1
        out.append(v)
    return out


def newton(E, g, J, R):
    """power sums of the multiset whose elementary symmetric functions are e_1..e_g, rest 0"""
    e, mul, add, zeta, conj, one = R
    p = [None]
    for j in range(1, J + 1):
        acc = [0] * e
        for i in range(1, min(j - 1, g) + 1):
            t = mul(E[i], p[j - i])
            acc = add(acc, [-x for x in t]) if i % 2 == 0 else add(acc, t)
        if j <= g:
            t = [j * x for x in E[j]]
            acc = add(acc, [-x for x in t]) if j % 2 == 0 else add(acc, t)
        p.append(acc)
    return p


def main():
    checks = bad = badmean = 0
    gaps_seen = 0
    pf_gaps = 0
    for n in (8, 16):
        R = ring(n)
        e, mul, add, zeta, conj, one = R
        zero = [0] * e
        for mask in range(1, 1 << n):
            T = [i for i in range(n) if mask >> i & 1]
            k = len(T)
            EE = esym(T, n, R)
            pairfree = not any(((s + n // 2) % n) in T for s in T)
            for g in range(0, k):
                if g >= 1 and EE[g] == zero:
                    continue
                L = 0
                while g + 1 + L <= k and EE[g + 1 + L] == zero:
                    L += 1
                if L == 0:
                    continue
                gaps_seen += 1
                if pairfree and k >= 2:
                    pf_gaps += 1
                Lp = g + L
                P = psums(T, n, R, Lp)
                Q = newton(EE, g, Lp, R)
                for j in range(1, Lp + 1):
                    checks += 1
                    if P[j] != Q[j]:
                        bad += 1
            if pairfree and k >= 1:
                P = psums(T, n, R, 7)
                for j in range(1, 8, 2):
                    if mul(P[j], conj(P[j]))[0] != k:
                        badmean += 1
        print(f"n={n:2d}: gaps found {gaps_seen}, of which on pair-free sets with k>=2: "
              f"{pf_gaps}")
    print(f"(a) p_j = power sums of the truncation for j <= g+L: {checks} checks, "
          f"failures={bad}")
    print(f"(b) Galois mean of |p_j|^2 = k for odd j on pair-free sets: failures={badmean}")
    assert bad == 0 and badmean == 0
    assert pf_gaps == 0, pf_gaps          # §27(d): pair-free sets have no gaps at n=8,16

    # (d) the Turan threshold: largest k not excluded, as a function of (g, L')
    print("\n(d) largest |T| NOT excluded by  k^(1-2/L') <= g^2 (2 e L'/g)^(2g/L'):")
    hdr = "".join(("Lp=%d" % lp).rjust(12) for lp in (4, 8, 16, 32, 64))
    print(f"{'g':>3} " + hdr)
    for g in (1, 2, 3, 4, 8):
        row = f"{g:>3} "
        for lp in (4, 8, 16, 32, 64):
            if lp <= g:
                row += f"{'-':>12}"
                continue
            rhs = 2 * log(g) + (2 * g / lp) * log(2 * E_CONST * lp / g)
            kmax = rhs / (1 - 2 / lp)
            row += f"{int(pow(2.718281828, kmax)):>12}"
        print(row)
    # g = 1 is settled unconditionally, with no Turan at all
    for lp in (2, 3, 4, 8):
        # k <= k^{2/L'} forces k <= 1
        assert all(k > pow(k, 2.0 / lp) for k in (2, 3, 10, 1000)) or lp == 2
    print("\n   (g = 0 and g = 1 need no Turan at all: they force k <= 1 directly.)")

    # the prize instance: n = 2^20, k = 2^19, rung a = 8193, so L = 8192 and |T| = t
    n_, k_, a_ = 1 << 20, 1 << 19, 8193
    t_ = n_ - k_ - a_
    L_ = a_ - 1

    def excluded(g):
        lp = g + L_
        return log(t_) * (1 - 2.0 / lp) > 2 * log(g) + (2.0 * g / lp) * log(2 * E_CONST * lp / g)

    gmin = next(g for g in range(1, 20000) if not excluded(g))
    print(f"\n   at the prize (n = 2^20, k = 2^19, rung {a_}: |T| = {t_}, gap L = {L_}):")
    print(f"   a gap cannot begin before index {gmin} -- and by the reversal symmetry")
    print(f"   e_(|T|-j) = e_(|T|) conj(e_j), cannot end after index {t_ - gmin}.")
    assert 400 < gmin < 700, gmin

    # (f) the multiset form of the mean
    import random
    random.seed(9)
    badf = 0
    for n in (8, 16, 32):
        R = ring(n)
        e, mul, add, zeta, conj, one = R
        for _ in range(3000):
            T = [random.randrange(n) for _ in range(random.randint(1, 10))]
            m = [0] * n
            for s in T:
                m[s] += 1
            v = [0] * e
            for s in T:
                if s < e:
                    v[s] += 1
                else:
                    v[s - e] -= 1
            if mul(v, conj(v))[0] != sum((m[x] - m[(x + n // 2) % n]) ** 2
                                         for x in range(n)) // 2:
                badf += 1
    print(f"\n(f) mean|e_1|^2 = antipodal imbalance (1/2)sum_v (m_v - m_(v+n/2))^2 on "
          f"9000 random multisets: failures={badf}")
    assert badf == 0

    print("\nPASS — NS1003 §34 (a),(b),(c); (d) as cited.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
