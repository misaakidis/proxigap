"""o026sw -- the two cycles together: the free-layer partition function of the polygon is a cyclotomic unit of the odd subfield of Q(zeta_p),
its conjugates are the cosine products over the cosets, their product is +-1, the exact orphan count of the full sheet cube at layer 1 is
(2^N + N Tr(u))/p, and the excess over the random count 2^N/p is carried by the resonant coset (the one concentrated near 0, which contains
the small radix-type elements); and the two-frequency pencil's only lists beyond noise are the zero codeword on the coset where the pencil
vanishes, with agreement gcd(a-b, N), while the 'cusp' values of gamma give nothing.

Setting.  p = 1 mod N, N = 2h, H = mu_N in F_p^x, m = (p-1)/N odd; zeta = zeta_p; for a coset cH the cosine product
P_c = prod_(x in cH) (zeta^x + zeta^-x) in Z[zeta_p] (a real cyclotomic integer); u = prod_(x in H)(1 + zeta^x)/(zeta^(x/2)) ...; exactly:
P_c = N_(Q(zeta_p)/K_m)-type product whose m conjugates are the P_c, product +-1.

Claims.
  (1) [P]/[T] prod over the m cosets of P_c = +-1 exactly in Z[zeta_p] (p = 97: m = 3, N = 32; p = 193: m = 3, N = 64), and T := sum_c P_c is a
          rational integer; the layer-1 orphan count of the full sheet cube {+-x : x in H} is exactly (2^N + N T)/p, an integer
          (44278048 at p = 97 against 2^32/97 = 44278013.4; 95578984837942144 at p = 193 against 95578984837873328).
  (2) [T] the resonant coset: at p = 97 the coset containing 2 has P = 104.2 (the others 0.81, 0.012) and 8 of its 32 elements within p/8
          of 0; at p = 193 the polygon itself (containing 8 = 2^3) has P = 207478 (2^17.7) with 20 of 64 elements within p/8 of 0: the excess
          of orphans over random, 35 and 68816, is N P_max / p to within 1%.
  (3) [P]/[T] the free-layer Fourier identity for a configuration V: #{s : e_1(T_s) = 0} = (1/p) sum_lam prod_(v in V) (zeta^(lam v) + zeta^(-lam v)),
          exact in Z[zeta_p] against the brute-force count (rigid fold at h = 16, p = 97: 176).
  (4) [T] the pencil x^11 + gamma x^3 on mu_32 over F_97 with k = 3: the maximum agreement with a codeword over all gamma is 8 = gcd(8, 32),
          attained exactly at the 4 zero-set values gamma in -mu_32^8 (the zero codeword on the coset where the pencil vanishes); the 4 cusp
          values gamma in -(11/3) mu_32^8 have agreement 5, and every other gamma at most 5 (the noise level k + 2).  For x^7 + gamma x^3
          (gcd 4) the zero-set agreement 6 is matched by generic noise, so only gcd >= 8 is visible at this size.
Runtime: about 2 min.
"""
import itertools
import math
import time
from math import gcd


def primroot(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fac))


class Cp:
    """Z[zeta_p] as Z[x]/(Phi_p), elements = int lists of length p - 1"""
    def __init__(self, p):
        self.p = p

    def mono(self, e):
        p = self.p
        e %= p
        v = [0] * (p - 1)
        if e < p - 1:
            v[e] = 1
        else:
            v = [-1] * (p - 1)
        return v

    def add(self, a, b):
        return [x + y for x, y in zip(a, b)]

    def mul(self, a, b):
        p = self.p
        r = [0] * (2 * p - 2)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        r[i + j] += x * y
        # reduce mod x^p - 1
        s = [0] * p
        for i, x in enumerate(r):
            s[i % p] += x
        # x^(p-1) = -(1 + ... + x^(p-2))
        c = s[p - 1]
        return [s[i] - c for i in range(p - 1)]

    def is_int(self, a):
        return all(x == a[0] for x in a[1:]) and all(x == 0 for x in a[1:]) or all(x == 0 for x in a[1:])

    def as_int(self, a):
        assert all(x == 0 for x in a[1:]), "not rational"
        return a[0]

    def real_value(self, a):
        p = self.p
        return sum(x * math.cos(2 * math.pi * i / p) for i, x in enumerate(a))


def run():
    t0 = time.time()
    results = {}
    for p, N in ((97, 32), (193, 64)):
        m = (p - 1) // N
        C = Cp(p)
        g = primroot(p)
        om = pow(g, (p - 1) // N, p)
        H = [pow(om, i, p) for i in range(N)]
        Ps, Pvals, conc = [], [], []
        for c in range(m):
            rep = pow(g, c, p)
            P = C.mono(0)
            small = 0
            for x in H:
                y = rep * x % p
                P = C.mul(P, C.add(C.mono(y), C.mono(-y)))
                small += min(y, p - y) < p / 8
            Ps.append(P)
            Pvals.append(C.real_value(P))
            conc.append(small)
        prod = C.mono(0)
        for P in Ps:
            prod = C.mul(prod, P)
        assert C.as_int(prod) in (1, -1), prod[:4]  # (1) unit
        T = Ps[0]
        for P in Ps[1:]:
            T = C.add(T, P)
        Tint = C.as_int(T)
        assert (2 ** N + N * Tint) % p == 0  # (1) integrality
        orph = (2 ** N + N * Tint) // p
        imax = max(range(m), key=lambda i: abs(Pvals[i]))
        excess = orph - 2 ** N / p
        assert abs(excess - N * Pvals[imax] / p) < 0.02 * abs(excess) + 1, (p, excess, N * Pvals[imax] / p)  # (2)
        results[p] = (orph, Tint, [round(v, 4) for v in Pvals], conc, imax)
        print(f"(1)/(2) p={p} N={N} m={m}: conjugates {[round(v, 4) for v in Pvals]}, product +-1 exact, trace {Tint}, orphans of the full cube {orph} "
              f"(random {2**N/p:.1f}, excess {excess:.1f} = N P_max/p = {N*Pvals[imax]/p:.1f}); concentration near 0 by coset {conc}; resonant coset index {imax} [t {time.time()-t0:.0f}s]", flush=True)
    assert results[97][0] == 44278048 and results[193][0] == 95578984837942144, results
    # (3) exact Fourier identity for the rigid fold's free layer at h = 16, p = 97
    p, N = 97, 32
    C = Cp(p)
    g = primroot(p)
    om = pow(g, (p - 1) // N, p)
    V = [pow(om, v, p) for v in range(16) if v not in (0, 8)]
    tot = [0] * (p - 1)
    for lam in range(p):
        P = C.mono(0)
        for x in V:
            P = C.mul(P, C.add(C.mono(lam * x), C.mono(-lam * x)))
        tot = C.add(tot, P)
    cnt = C.as_int(tot)
    assert cnt % p == 0
    brute = 0
    for pat in range(2 ** len(V)):
        s = sum((p - x if (pat >> i) & 1 else x) for i, x in enumerate(V)) % p
        brute += (s == 0)
    assert cnt // p == brute == 176, (cnt // p, brute)  # (3)
    print(f"(3) free-layer Fourier identity exact: orphans {brute} = (1/p) sum_lam prod (zeta^(lam v) + zeta^(-lam v)) [t {time.time()-t0:.0f}s]")
    # (4) the pencil sweep, k = 3
    k = 3
    D = [pow(om, i, p) for i in range(N)]

    def interp_eval(xs, ys):
        out = []
        for x in D:
            val = 0
            for i in range(k):
                num = den = 1
                for j in range(k):
                    if j != i:
                        num = num * (x - xs[j]) % p
                        den = den * (xs[i] - xs[j]) % p
                val = (val + ys[i] * num * pow(den, p - 2, p)) % p
            out.append(val)
        return tuple(out)

    for (a, b), expect in (((11, 3), 8), ((7, 3), 6)):
        zero_vals = {(-pow(x, a - b, p)) % p for x in D}
        cusp_vals = {(-(a * pow(b, p - 2, p)) * pow(x, a - b, p)) % p for x in D}
        maxag = {}
        for gam in range(p):
            w = [(pow(x, a, p) + gam * pow(x, b, p)) % p for x in D]
            best = k
            for sub in itertools.combinations(range(N), k):
                c = interp_eval([D[i] for i in sub], [w[i] for i in sub])
                best = max(best, sum(1 for i in range(N) if c[i] == w[i]))
            maxag[gam] = best
        if (a, b) == (11, 3):
            assert len(zero_vals) == 4 and all(maxag[g0] == 8 for g0 in zero_vals) and all(maxag[g0] == 5 for g0 in cusp_vals)
            assert all(maxag[g0] <= 5 for g0 in range(p) if g0 not in zero_vals), max(maxag.values())  # (4)
        else:
            assert all(maxag[g0] == 6 for g0 in zero_vals) and max(maxag.values()) == 6
        print(f"(4) pencil x^{a} + g x^{b}: max agreement {max(maxag.values())} = gcd {gcd(a-b, N)} at the zero-set gammas; cusp gammas {sorted({maxag[g0] for g0 in cusp_vals})}; "
              f"others <= {max(maxag[g0] for g0 in range(p) if g0 not in zero_vals)} [t {time.time()-t0:.0f}s]", flush=True)
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")


if __name__ == "__main__":
    run()
