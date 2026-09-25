#!/usr/bin/env python3
r"""O026ek -- THE ENDS POINTS: on the deep-hole fibre the locator of S is proportional to the ends polynomial L = P_low + zeta^j P_top,
whose M-1 roots are the ENDS POINTS of S; at M = 2 the single ends point is z0 = (1 + zeta^j conj(omega(S)))/conj(p1(S)), the
certificate is P(u)/P(-u) = (u - z0)/(-u - z0), the extra row puts z0 on the deep-hole axis (z0 = lambda u, lambda real), and the
ratio is the Cayley transform (lambda - 1)/(lambda + 1) with lambda = ±2cos(Delta/2)/|p1|; every stratum is a value of lambda.  Also
the dense criterion at rung 2: X(R) = (omega(R)/2)[F(u) conj(p1 + u) + F(-u) conj(p1 - u)] and R admissible iff arg X in (2 pi/64) Z;
size-3 cores have a unique completion   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 78.  Runtime ~2 min (engine runs: (32,16,3) rung 3; the level-4 line
at rung 5, j = 6; rung 2 of the level-2 line for the dense part).

 (a) [P]+[T] M = 2, rung 3, (32,16,3): with omega = prod S, p1 = sum S, conj taken as s -> s^{-1}, and u^2 = x: on every certificate
     with p1 != 0 (50305), P(u)(-u - z0) = P(-u)(u - z0) with z0 = (1 + zeta^j conj(omega))/conj(p1); the 5005 with p1 = 0 are the free
     stratum (z0 at infinity, P(u) = P(-u)).  Over C, z0/u is real on all 50305 (the extra row).  z0 = 0 (omega = -zeta^j, lambda = 0,
     P(u) = -P(-u)) on 7981 sets = the 6520 dihedral ones + 1461 pinned ones whose two-point defect is itself a mirror pair about -x
     (k1 k2 = -x): the pole of section 70 (7981 there too).  On the pinned stratum the ends points are the defect: P(u)/P(-u) = K(u)/K(-u)
     for the two-point defect K on all 43785.
 (b) [P]+[T] M = 4, rung 5, the level-4 line at j = 6: with L = sum_{q<4} (P_q + zeta^j P_{12+q}) z^q and the four deep holes u_t
     (u_t^4 = x), P(u_t)/L(u_t) is constant over t on all 82871 certificates; on 3000 random 14-sets containing the holes the
     fibre-proportionality holds exactly on the 4 that are certificates: the extra row is implied at M = 4 on this sample.
 (c) [P]+[T] the dense criterion (rung 2 of the level-2 line): for S = A u R, X(R) = (omega(R)/2)[F(u) conj(p1(R) + u) + F(-u) conj(p1(R) - u)]
     exactly (checked over C on 3000 residuals), and R is admissible (Y/X a root of unity) iff arg X(R) in (2 pi/64) Z (checked on a 15%
     sample of the pair-free 5-residuals: 519 admissible all on the lattice, 20555 non-admissible all off it).
 (d) [T] size-1 cores are admissible with every set of mirror pairs about -x (20 cores, all pair-sets of size 2); of the 4032 pair-free
     3-cores without a -x pair, 3392 admit no single-pair completion, 608 exactly one and 32 exactly two (the cores that occur in
     certificates are rigid); the admissible 5-residuals outside the (-x pairs + point) family are Q u {sigma_{-x}(q)}, Q mirror about
     an even axis c and q in Q, admissible for 66 of 288 configurations at every even c.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, cmath, math, random, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q)
    r64 = next(pow(w, (q - 1) // 64, q) for w in range(2, q) if pow(w, (q - 1) // 64, q) != 1 and pow(pow(w, (q - 1) // 64, q), 32, q) == q - 1)
    u = next(pow(r64, k, q) for k in range(64) if pow(r64, 2 * k, q) == z(1)); assert u * u % q == z(1)
    wc = lambda k: cmath.exp(2j * math.pi * k / n); uc = cmath.exp(2j * math.pi / 64)
    # (a)
    gl, red = line(32, 16, 2, [0], 1, 7, q); (nb, nc), C = certs_at(32, 16, 3, q, red, gl); zj = z(7); assert nc == 55310
    ok = free = real = dih = pin = 0
    for T, gm in C.items():
        S = sorted(T) + [0]; om = 1; p1c = 0
        for s in S: om = om * z(s) % q; p1c = (p1c + z(-s)) % q
        Pu = 1; Pmu = 1
        for s in S: Pu = Pu * (u - z(s)) % q; Pmu = Pmu * ((q - u) - z(s)) % q
        if p1c == 0: free += 1; assert Pu == Pmu; continue
        z0 = (1 + zj * inv(om)) % q * inv(p1c) % q
        assert (Pu * ((q - u - z0) % q) - Pmu * ((u - z0) % q)) % q == 0; ok += 1
        omC = 1; p1C = 0
        for s in S: omC *= wc(s); p1C += wc(s)
        z0C = (1 + wc(7) * omC.conjugate()) / p1C.conjugate(); real += abs((z0C / uc).imag) < 1e-7
        if om == (q - zj) % q: dih += 1; assert z0 == 0 and (Pu + Pmu) % q == 0
        Sc = Counter(S); Rm = Counter({s: k - min(k, Sc[(s + h) % n]) for s, k in Sc.items() if k - min(k, Sc[(s + h) % n])}); K = list(Rm.elements())
        if len(K) == 2:
            pin += 1; Ku = (u - z(K[0])) * (u - z(K[1])) % q; Kmu = ((q - u) - z(K[0])) * ((q - u) - z(K[1])) % q
            assert (Pu * Kmu - Pmu * Ku) % q == 0
    assert (ok, free, real, dih, pin) == (50305, 5005, 50305, 7981, 43785), (ok, free, real, dih, pin)
    print(f"(a) M = 2: ends-point identity on {ok} certificates, {free} free with p1 = 0; z0 on the deep-hole axis on all; z0 = 0 (omega = -zeta^j) on {dih} = 6520 dihedral + 1461 pinned whose defect is a -x pair; pinned (ends points = defect) {pin}  [{time.time()-t0:.0f}s]")
    # (b)
    v = next(pow(r64, k, q) for k in range(64) if pow(r64, 4 * k, q) == z(2)); i4 = pow(r64, 16, q); holes = [v * pow(i4, t, q) % q for t in range(4)]
    gl4, red4 = line(32, 16, 4, [0, 1, 2], 1, 6, q); (nb4, nc4), C4 = certs_at(32, 16, 5, q, red4, gl4); zj6 = z(6); assert nc4 == 82871
    def fibre_prop(S):
        P = poly_from_roots(S, g, q); P = P + [0] * (16 - len(P)); L = [(P[qq] + zj6 * P[12 + qq]) % q for qq in range(4)]; ratios = set()
        for ut in holes:
            Pu = 1
            for s in S: Pu = Pu * (ut - z(s)) % q
            Lu = sum(c * pow(ut, i, q) for i, c in enumerate(L)) % q; ratios.add(Pu * inv(Lu) % q if Lu else 'inf')
        return len(ratios) == 1
    assert all(fibre_prop(sorted(T) + [0, 1, 2]) for T in C4)
    rng = random.Random(1); cnt = Counter()
    for _ in range(3000):
        T = frozenset(rng.sample(range(3, n), 11)); cnt[(fibre_prop(sorted(T) + [0, 1, 2]), T in C4)] += 1
    assert dict(cnt) == {(False, False): 2996, (True, True): 4}, dict(cnt)
    print(f"(b) M = 4: P(u_t)/L(u_t) constant on the fibre on all {nc4} certificates; on 3000 random sets exactly the 4 certificates  [{time.time()-t0:.0f}s]")
    # (c)
    x = z(1); ev = lambda c, y: sum(vv * pow(y, i, q) for i, vv in enumerate(c)) % q; dl = {z(k): k for k in range(n)}
    def XY(R):
        F = poly_from_roots(sorted(R), g, q); Fe, Fo = F[0::2], F[1::2]; d = len(R) // 2
        Fe = Fe + [0] * (d + 1 - len(Fe)); Fo = Fo + [0] * (d + 1 - len(Fo))
        return (ev(Fe, x) * Fo[0] - ev(Fo, x) * Fe[0]) % q, (ev(Fo, x) * Fe[d] - ev(Fe, x) * Fo[d]) % q
    def adm(R):
        X, Y = XY(R)
        if X == 0 or Y == 0: return None
        return dl.get(Y * inv(X) % q)
    def Xc(R):
        F = [1 + 0j]
        for s in R: r_ = wc(s); F = [((F[k - 1] if k else 0) - r_ * (F[k] if k < len(F) else 0)) for k in range(len(F) + 1)]
        Fe, Fo = F[0::2], F[1::2]; e = lambda c, y: sum(vv * y ** i for i, vv in enumerate(c)); return e(Fe, uc * uc) * Fo[0] - e(Fo, uc * uc) * Fe[0]
    def Bc(R):
        Fu = 1; Fmu = 1; om = 1; p1 = 0
        for s in R: Fu *= (uc - wc(s)); Fmu *= (-uc - wc(s)); om *= wc(s); p1 += wc(s)
        return (om / 2) * (Fu * (p1.conjugate() + 1 / uc) + Fmu * (p1.conjugate() - 1 / uc))
    lat = lambda a: abs(a / (2 * math.pi / 64) - round(a / (2 * math.pi / 64))) < 1e-7
    rng = random.Random(5); tab = Counter(); form = 0; tot = 0
    for R in itertools.combinations(range(n), 5):
        if any((s + h) % n in R for s in R) or rng.random() > 0.15: continue
        tot += 1; form += abs(Xc(R) - Bc(R)) < 1e-6; tab[(adm(R) is not None, lat(cmath.phase(Xc(R))))] += 1
    assert form == tot and dict(tab) == {(False, False): 20555, (True, True): 519}, (form, tot, dict(tab))
    print(f"(c) dense criterion: X = (omega/2)[F(u) conj(p1+u) + F(-u) conj(p1-u)] on {tot} residuals; admissible <=> arg X in (2pi/64)Z: {dict(tab)}  [{time.time()-t0:.0f}s]")
    # (d) rigidity of size-3 cores and the Q u sigma(q) family
    orbits = sorted({frozenset({s, (17 - s) % n}) for s in range(n)}, key=min)
    def completions(Cset, p):
        avail = [o for o in orbits if not (o & Cset) and not any((s + h) % n in Cset for s in o)]; ok = tot = 0
        for ch in itertools.combinations(avail, p):
            R = set().union(*ch)
            if any((s + h) % n in R for s in R): continue
            tot += 1; ok += adm(sorted(R | Cset)) is not None
        return ok, tot
    cores3 = [C for C in itertools.combinations(range(n), 3) if not any((s + h) % n in C or (17 - s) % n in C for s in C)]
    dist = Counter(completions(set(C), 1)[0] for C in cores3); rng = random.Random(11); r1 = [completions({s}, 2) for s in rng.sample(range(n), 20)]
    assert dict(dist) == {0: 3392, 1: 608, 2: 32} and all(ok == tot for ok, tot in r1), (dict(dist), r1[:5])
    byc = Counter()
    for c in range(0, n, 2):
        prs = [(a, (c - a) % n) for a in range(n) if a < (c - a) % n]
        for (a1, b1), (a2, b2) in itertools.combinations(prs, 2):
            Q = {a1, b1, a2, b2}
            if len(Q) < 4 or any((s + h) % n in Q for s in Q): continue
            for qq in Q:
                p = (17 - qq) % n
                if p in Q or (p + h) % n in Q: continue
                byc[(c, adm(sorted(Q | {p})) is not None)] += 1
    assert all(byc[(c, True)] == 66 and byc[(c, True)] + byc[(c, False)] == 288 for c in range(0, n, 2))
    print(f"(d) 3-cores by number of admissible single pairs {dict(dist)}; size-1 cores: all pair-sets (20); Q u sigma(q) family: 66/288 at every even axis  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
