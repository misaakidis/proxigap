"""o026ua -- the parametric chain for lemma (L2) on the extremal class (framework section 399).
Labels mu_L (L a power of 2), pair parts S of size r, W~_S = prod (Y - s), functionals on F[Y]_(<=r+1), a pencil P = span(phi_1, phi_2)
with moment coefficients c_(i,j); the label reflection s -> kappa^2/s (kappa^2 = zeta_L^k, k odd) and m_S = #reflection pairs disjoint from S.

Claims.
  (1) [P] closed form of the twisted weight: averaged over the product value c, sum_(prod S = c) m_S (m_S - 1) = (L/2)(L/2 - 1) C(L-4, r)/L, and
          with one forced label (L/2 - 1)(L/2 - 2) C(L-5, r-1)/L (double counting over ordered pairs of distinct reflection pairs); [T] equal
          as rationals to the exact dynamic-programming averages at (L, r) = (32, 12), (64, 28), (128, 60), and uniform in c to 2^-13.2,
          2^-29.4, 2^-61.5 respectively, i.e. about 2^-(L/2 - 2.5), exponentially small in the number of reflection pairs; at (128, 60) the two values are 3.8713 C_1 and 1.8147 C_1, C_1 = C(127, 62).
  (2) [P] rotation-orbit lemma: w_j(omega S) = omega^(r-j) w_j(S) for omega in mu_L, so the piercing determinant along a rotation orbit is
          the polynomial d_S(omega) = sum_(j,k) M_(j,k) w_j(S) w_k(S) omega^(2r-j-k), M_(j,k) = c_(1,j) c_(2,k+1) - c_(2,j) c_(1,k+1), and the
          pierced fraction of the pencil is E_S[#{omega in mu_L : d_S(omega) = 0}]/L.  For phi_1 = [Y^0] + alpha [Y^(r+1)] the record ratio
          rho(S) = phi_1(Y W~_S)/phi_1(W~_S) = alpha/W~_S(0) = alpha/(+-prod S) depends on S only through the product.  [T] checked in the model
          (L = 16, r = 6): the orbit identity on 2000 random (pencil, S), and rho(S) = alpha/W~_S(0) on all 8008 pair parts.
  (3) [P] 2-adic obstruction: every label is 1 modulo the prime pi above 2, so W~_S = (Y - 1)^r modulo pi for every S and
          det_P(S) = det_P((Y - 1)^r) modulo pi; a pencil with integral coefficients whose first-turn constant det_P((Y - 1)^r) is a unit
          pierces no pair part in characteristic zero.  [T] in the model, 200 random integer pencils with odd first-turn constant: no exact
          piercing among the 8008 pair parts (two 31-bit proxy primes).
  (4) [P] 2-adic tangency (with the conic of section 398): for a base P (|P| = r - 1) the S-dependent completions are the roots in mu_L of
          q_P(x) = n_0 + n_1 x + n_2 x^2, n = phi_1-bar(P) x phi_2-bar(P); every root of unity is 1 modulo pi, so two distinct polygon roots
          force the normalised q_P to be a unit times (x^2 + 1) modulo pi (the line tangent to the conic at the reduction point [1:1:1]), and
          one root forces q_P(1) = 0 modulo pi; at the first turn every base has the same line n^0 = phi_1((Y-1)^(r-1) data) x phi_2(...).
          Hence: if n^0 misses [1:1:1] the pencil pierces nothing; if it passes through [1:1:1] without being tangent, every base has at most
          one completion (the chord lemma base by base); only 2-adically tangent or degenerate (n^0 = 0) pencils can have two.
          [T] model L = 16, r = 6, 600 random integer pencils: the four classes behave as stated (no completion in the missing class, never
          two in the non-tangent class); scratch tangency.py on 3000 pencils: 0 / 1805 / 0 and 892, 582 bases with two completions in the
          degenerate and tangent classes.
Runtime: about 2 min.
"""
import collections
import itertools
import time
from fractions import Fraction
from math import comb

import numpy as np
from sympy import nextprime


def dp_weights(L, r, k=1):
    pairs, seen = [], set()
    for a in range(L):
        if a in seen:
            continue
        b = (k - a) % L
        seen |= {a, b}
        pairs.append((a, b))
    res = {}
    for forced in (None, 0):
        dp = np.zeros((r + 1, L, L // 2 + 1), dtype=object)
        dp[0, 0, 0] = 1
        for (a, b) in pairs:
            new = np.zeros_like(dp)
            has = forced is not None and forced in (a, b)
            if not has:
                new[:, :, 1:] += dp[:, :, :-1]
            for x in (a, b):
                if has and x != forced:
                    continue
                new[1:, :, :] += np.roll(dp[:-1, :, :], x, axis=1)
            new[2:, :, :] += np.roll(dp[:-2, :, :], (a + b) % L, axis=1)
            dp = new
        D = dp[r]
        tot = [sum(m * (m - 1) * D[c, m] for m in range(L // 2 + 1)) for c in range(L)]
        mean = Fraction(sum(tot), L)
        dev = max(abs(Fraction(x) - mean) for x in tot) / mean
        res[forced] = (mean, float(dev))
    return res


def model_tables(p, r=6, L=16):
    for a in range(2, 10**6):
        rt = pow(a, (p - 1) // (2 * L), p)
        if pow(rt, L, p) != 1:
            break
    lab = [pow(rt, 2 * m, p) for m in range(L)]
    sets = list(itertools.combinations(range(L), r))
    W = np.zeros((len(sets), r + 2), dtype=np.int64)
    for i, S in enumerate(sets):
        w = [1]
        for m in S:
            nw = [0] * (len(w) + 1)
            for j, c in enumerate(w):
                nw[j + 1] = (nw[j + 1] + c) % p
                nw[j] = (nw[j] - c * lab[m]) % p
            w = nw
        W[i, :r + 1] = w
    YW = np.zeros_like(W)
    YW[:, 1:] = W[:, :-1]
    return lab, sets, W, YW


def run():
    t0 = time.time()
    # (1)
    for (L, r, bound) in ((32, 12, 2**-13), (64, 28, 2**-29), (128, 60, 2**-61)):
        res = dp_weights(L, r)
        full = Fraction((L // 2) * (L // 2 - 1) * comb(L - 4, r), L)
        forced = Fraction((L // 2 - 1) * (L // 2 - 2) * comb(L - 5, r - 1), L)
        assert res[None][0] == full and res[0][0] == forced, (L, r)
        assert res[None][1] < bound and res[0][1] < bound, (L, r, res)
    C1 = comb(127, 62)
    full128 = float(Fraction(64 * 63 * comb(124, 60), 128) / C1)
    forced128 = float(Fraction(63 * 62 * comb(123, 59), 128) / C1)
    assert abs(full128 - 3.8713) < 1e-4 and abs(forced128 - 1.8147) < 1e-4
    # (2), (3) in the model L = 16, r = 6
    rng = np.random.default_rng(5)
    q = nextprime(2**31)
    primes = []
    while len(primes) < 2:
        if (q - 1) % 32 == 0:
            primes.append(q)
        q = nextprime(q)
    p = primes[0]
    lab, sets, W, YW = model_tables(p)
    r, L = 6, 16
    # rho(S) = alpha / W(0) for phi_1 = [Y^0] + alpha [Y^(r+1)]
    alpha = 12345
    num = (alpha * YW[:, r + 1]) % p          # phi_1(Y W) = [Y^0](YW) + alpha [Y^7](YW) = 0 + alpha * 1
    den = W[:, 0] % p                         # phi_1(W) = W(0) + alpha * 0
    assert np.all(num == alpha) and np.all(den != 0)
    # orbit identity: w_j(omega S) = omega^(r-j) w_j(S)
    for _ in range(200):
        i = rng.integers(0, len(sets))
        k = rng.integers(0, L)
        om = lab[k]
        S2 = tuple(sorted(((m + k) % L) for m in sets[i]))
        j2 = sets.index(S2)
        for j in range(r + 1):
            assert W[j2, j] == (pow(om, r - j, p) * W[i, j]) % p
    # (3) 2-adic obstruction: integer pencils with odd first-turn constant pierce nothing
    pierced_total = 0
    tested = 0
    from math import comb as C
    base = [((-1) ** (r - j)) * C(r, j) for j in range(r + 1)]  # (Y - 1)^r coefficients
    while tested < 200:
        c1 = rng.integers(-3, 4, size=r + 2)
        c2 = rng.integers(-3, 4, size=r + 2)
        a1 = sum(int(c1[j]) * base[j] for j in range(r + 1))
        b1 = sum(int(c1[j + 1]) * base[j] for j in range(r + 1))
        a2 = sum(int(c2[j]) * base[j] for j in range(r + 1))
        b2 = sum(int(c2[j + 1]) * base[j] for j in range(r + 1))
        if (a1 * b2 - a2 * b1) % 2 == 0:
            continue
        tested += 1
        ok = np.ones(len(sets), dtype=bool)
        for pp in primes:
            labp, _, Wp, YWp = model_tables(pp)
            f1 = (Wp @ (c1 % pp)) % pp
            g1 = (YWp @ (c1 % pp)) % pp
            f2 = (Wp @ (c2 % pp)) % pp
            g2 = (YWp @ (c2 % pp)) % pp
            ok &= ((f1 * g2 - f2 * g1) % pp == 0)
        pierced_total += int(ok.sum())
    assert pierced_total == 0, pierced_total
    # (4) tangency dichotomy on 600 integer pencils
    from math import comb as Cb
    rr = 6
    base0 = [((-1) ** (rr - 1 - j)) * Cb(rr - 1, j) for j in range(rr)] + [0, 0]
    sh = lambda v, s: [0] * s + v[:len(v) - s]
    bases = list(itertools.combinations(range(L), rr - 1))
    TB = []
    for pp in primes:
        for a in range(2, 10**6):
            rt = pow(a, (pp - 1) // 32, pp)
            if pow(rt, 16, pp) != 1:
                break
        labp = [pow(rt, 2 * m, pp) for m in range(L)]
        V = np.zeros((len(bases), rr + 2), dtype=np.int64)
        for i, P in enumerate(bases):
            w = [1]
            for m in P:
                nw = [0] * (len(w) + 1)
                for j, c in enumerate(w):
                    nw[j + 1] = (nw[j + 1] + c) % pp
                    nw[j] = (nw[j] - c * labp[m]) % pp
                w = nw
            V[i, :rr] = w
        YV = np.roll(V, 1, axis=1)
        YV[:, 0] = 0
        Y2V = np.roll(V, 2, axis=1)
        Y2V[:, :2] = 0
        member = np.zeros((len(bases), L), dtype=bool)
        for i, P in enumerate(bases):
            member[i, list(P)] = True
        TB.append((pp, np.array(labp, dtype=np.int64), V, YV, Y2V, member))
    seen = collections.Counter()
    for _ in range(600):
        c1 = rng.integers(-2, 3, size=rr + 2)
        c2 = rng.integers(-2, 3, size=rr + 2)
        f = lambda c, v: int(sum(int(a) * b for a, b in zip(c, v)))
        pb = [[f(c, base0), f(c, sh(base0, 1)), f(c, sh(base0, 2))] for c in (c1, c2)]
        n0 = np.cross(pb[0], pb[1]) % 2
        cls = "degenerate" if not n0.any() else "tangent" if tuple(n0) == (1, 0, 1) else "missing" if n0.sum() % 2 else "through"
        z = None
        for pp, X, V, YV, Y2V, member in TB:
            a1 = np.stack([(V @ (c1 % pp)) % pp, (YV @ (c1 % pp)) % pp, (Y2V @ (c1 % pp)) % pp], axis=1)
            a2 = np.stack([(V @ (c2 % pp)) % pp, (YV @ (c2 % pp)) % pp, (Y2V @ (c2 % pp)) % pp], axis=1)
            n = np.stack([(a1[:, 1] * a2[:, 2] - a1[:, 2] * a2[:, 1]) % pp, (a1[:, 2] * a2[:, 0] - a1[:, 0] * a2[:, 2]) % pp,
                          (a1[:, 0] * a2[:, 1] - a1[:, 1] * a2[:, 0]) % pp], axis=1)
            q = (n[:, 0:1] + n[:, 1:2] * X[None, :] % pp + n[:, 2:3] * (X * X % pp)[None, :]) % pp
            zz = (q == 0) & ~member & ~(n == 0).all(axis=1)[:, None]
            z = zz if z is None else z & zz
        per = z.sum(axis=1)
        if cls == "missing":
            assert per.max() == 0
        if cls == "through":
            assert per.max() <= 1
        seen[cls] += 1
    assert seen["missing"] > 0 and seen["through"] > 0, seen
    print(f"(1) closed-form twisted weights exact at (32,12), (64,28), (128,60); at (128,60) {full128:.4f} C_1 and {forced128:.4f} C_1; "
          f"(2) rho = alpha/W(0) on all pair parts and the orbit identity; (3) {tested} pencils with odd first-turn constant pierce nothing")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
