r"""Phases at infinity and at the singularity.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 120.
  F1  points: at infinity a point is a pure phase, the bit string read from the TOP (angle = 2 pi * 0.v_{m-1}...v_0); at the singularity (the prime 2) it has no phase
      (x = 1 mod pi) and only a depth, the bit string read from the BOTTOM (v(x - 1) = 2^{v_2(v)}).  The antipode is farthest at infinity and nearest at 2, and for a chord
      depth = log-size at infinity summed over the windings:  sum_{g odd} log2 |1 - zeta^{g v}| = 2^{v_2(v)}
  F2  records: f_j(xi) = sum_{|S|=j} xi^{sigma(S)} is one integer polynomial; f_j(1) = C(t,j) (all terms in phase), f_j(zeta) = e_j(T) = lead * prod (zeta - rho):
      modulus and phase at infinity are Re and Im of sum_rho log(zeta - rho).  Along the arc from the singularity to the horizon point the phase winds at the rate of the
      mean subset sum; the detrended phase stays inside (-pi/2, pi/2) for clusters and makes excursions (near-zeros) for generic sets
  F3  the phase of the fold itself: Gauss sum = (1+i) sqrt(n); Landsberg-Schaar reciprocity with the Fresnel phase e^{i pi/4} (the phase at infinity of x^2)
"""
import cmath, math, random, itertools
import numpy as np
def F1():
    for m in range(2, 9):
        n = 1 << m
        for v in range(1, n):
            s = sum(math.log2(abs(1 - cmath.exp(2j * math.pi * g * v / n))) for g in range(1, n, 2))
            assert abs(s - (v & -v)) < 1e-6 * n, (n, v, s)
        far = max(range(1, n), key=lambda v: abs(1 - cmath.exp(2j * math.pi * v / n))); assert far == n // 2          # the antipode: farthest at infinity, depth n/2 = deepest at 2
    print("PASS F1  sum over windings of log2|1 - zeta^(g v)| = 2^(v_2(v)) = the depth of the chord, n = 4..256; the antipode is farthest at infinity and nearest at 2")
def fpoly(V, j):
    deg = sum(sorted(V)[-j:]); c = [0] * (deg + 1)
    for S in itertools.combinations(V, j): c[sum(S)] += 1
    return c
def F2():
    rng = random.Random(8); n = 64; h = 32; z = cmath.exp(2j * math.pi / n); steps = 400
    out = {}
    for kind in ("cluster", "generic"):
        exc = tot = 0; worst = 0.0
        for _ in range(60):
            t = 5
            if kind == "cluster": V = sorted(rng.sample(range(6), t))                   # inside an arc of 6 steps: j w < n/2 for j <= 2
            else: V = sorted(a + h * rng.randrange(2) for a in rng.sample(range(h), t))
            for j in (1, 2):
                c = fpoly(V, j); lead = c[-1]; roots = np.roots(c[::-1])
                val = sum(ck * z ** k for k, ck in enumerate(c))
                assert abs(val - lead * np.prod(z - roots)) < 1e-6 * max(1, abs(val)) + 1e-6
                rate = j * sum(V) / t; ph = 0.0; prev = 1.0 + 0j; mx = 0.0
                for s in range(1, steps + 1):
                    th = 2 * math.pi / n * s / steps
                    cur = sum(ck * cmath.exp(1j * th * k) for k, ck in enumerate(c)) * cmath.exp(-1j * th * rate)
                    ph += cmath.phase(cur / prev); prev = cur; mx = max(mx, abs(ph))
                tot += 1; exc += mx > math.pi / 2; worst = max(worst, mx)
        out[kind] = (exc, tot, worst)
    assert out["cluster"][0] == 0
    print(f"PASS F2  e_j = lead * prod(zeta - rho); detrended phase from the singularity to the horizon point: clusters {out['cluster'][0]}/{out['cluster'][1]} leave (-pi/2, pi/2) "
          f"(max {out['cluster'][2]:.2f}), generic sets {out['generic'][0]}/{out['generic'][1]} (max {out['generic'][2]:.2f})")
def F3():
    for m in range(2, 9):
        p = 1 << m
        for q in (1, 3, 5, 7, 9):
            L = sum(cmath.exp(1j * math.pi * x * x * q / p) for x in range(p)) / math.sqrt(p)
            R = cmath.exp(1j * math.pi / 4) / math.sqrt(q) * sum(cmath.exp(-1j * math.pi * y * y * p / q) for y in range(q))
            assert abs(L - R) < 1e-8
    print("PASS F3  Landsberg-Schaar for p = 2^m, q odd: the Gauss sum of the polygon carries the Fresnel phase e^(i pi/4) of x^2 at infinity")
if __name__ == "__main__":
    F1(); F2(); F3()
