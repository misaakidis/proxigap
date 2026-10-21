#!/usr/bin/env python3
"""
o026vv — the middle window e_{t/2}: the alternating arc-mass formula, the dihedral oddness behind every symmetric family, the
dominant-arc certificate of non-vanishing, and the divisor criterion (round note §212; ideas with lanes A and G).

Runtime: about 40 s.  numpy, sympy.

Setting.  N = 2^m, T ⊂ mu_N, |T| = t even, j = t/2, x = e^{i alpha_x}, F_T(y) = prod (1 + x y), zeta_{2N} = e^{i pi/N}.

Claims.
(1) [P] Arc masses.  zeta_{2N}^{-sum T} e_{t/2}(T) = (1/2 pi) int_0^{2 pi} prod_x 2 cos((psi + alpha_x)/2) dpsi.  The integrand is +-|F_T(e^{i psi})|
    with a sign change at each of the t roots, so the twisted middle coefficient is the alternating sum of the masses of |F_T| over the t
    arcs between consecutive roots.  Checked on random sets at N = 32.
(2) [P] Oddness.  If an isometry g of the circle maps the roots to themselves and the profile is odd (F∘g = -F), the mean vanishes: the
    half-turn with t/2 odd (antipodally closed sets), a reflection x -> kappa/x with both fixed points ±sqrt(kappa) in T (the reflection
    family {±sqrt kappa} ∪ (t-2)/2 pairs {x, kappa/x}, about (N/4) 2^{N/2} sets; lane A), rotations (coset unions).  Checked: 100 random
    reflection sets at N = 32 are zeros of e_7.
(3) [P]+[T] Dominant-arc certificate.  If some conjugate cT has an arc whose mass exceeds the sum of the others, e_{t/2}(T) != 0 (a nonzero
    conjugate forces a nonzero element).  At N = 16, t = 6 the sets with no dominant arc at any conjugate are exactly the 392 zeros of e_3
    (56 antipodally closed, 144 reflection sets not antipodally closed, 192 others).
(4) [P] Completion and divisor criterion.  For |T'| = 2j - 1, self-inversiveness gives e_j(T') = e_{2j-1}(T') conj(e_{j-1}(T')), so the unique
    completing point x = -e_j/e_{j-1} is unimodular at every embedding.  By Kronecker x is a root of unity iff it is an algebraic integer,
    and then x ∈ mu_N.  Hence T' ∪ {x} is a zero iff the ideal (e_{j-1}(T')) is fixed by complex conjugation.  Checked at N = 32 (j = 7):
    on 60 random 13-sets, "x in mu_N" agrees with exact integrality of e_7/e_6; for the 26 sporadic zeros of section 198 minus a point,
    e_7/e_6 is integral.
(5) [T] Torsion phases (lane G).  For the shape "antipodal bulk + 4 singles R", the window is Theta(Q) = Theta(R) in the norm-one torus,
    Theta(R) = e_4(R) conj(v)/v, v = e_1(R).  Over all antipodal-free 4-sets at N = 32, Theta(R) ∈ mu_N exactly when R is
    reflection-symmetric.

The prize is not proved.
"""
import itertools
import math

import numpy as np
import sympy

rng = np.random.default_rng(212)
LINE = [l for l in open(__file__.replace("o026vv_middle_window.py", "o026vl_A_counterexamples.py")).read().splitlines()
        if l.startswith("SPORADIC_32 =")][0]
SP32 = [T for (a, b, T, o) in eval(LINE.split("=", 1)[1]) if (a, b) == (0, 7)]


def ecoef(T, N, j):
    c = np.array([1.0 + 0j])
    for a in T:
        c = np.convolve(c, [1, np.exp(2j * np.pi * a / N)])
    return c[j] if j < len(c) else 0


def profile(T, N, M):
    psi = np.linspace(0, 2 * np.pi, M, endpoint=False) + np.pi / M
    al = 2 * np.pi * np.array(T) / N
    return np.prod(2 * np.cos((psi[:, None] + al[None, :]) / 2), axis=1)


def arc_masses(T, N, M):
    p = profile(T, N, M)
    s = np.sign(p)
    k = np.nonzero(s != np.roll(s, 1))[0]
    q = np.roll(p, -k[0])
    cut = np.nonzero(np.diff(np.sign(q)))[0] + 1
    return np.array([seg.sum() for seg in np.split(q, cut)]) * 2 * np.pi / M


def dominant_somewhere(T, N, M):
    for c in range(1, N // 2, 2):
        m = np.abs(arc_masses([(c * a) % N for a in T], N, M))
        if m.max() > m.sum() - m.max():
            return True
    return False


def mul(a, b, h):
    f = np.convolve(a, b)
    o = f[:h].copy()
    o[: len(f) - h] -= f[h:]
    return o


def elt(exps, N):
    h = N // 2
    v = np.zeros(h, dtype=object)
    for e in exps:
        e %= N
        if e < h:
            v[e] += 1
        else:
            v[e - h] -= 1
    return v


def esym(exps, N, jmax):
    h = N // 2
    E = [np.zeros(h, dtype=object) for _ in range(jmax + 1)]
    E[0][0] = 1
    for a in exps:
        x = elt([a], N)
        for j in range(jmax, 0, -1):
            E[j] = E[j] + mul(E[j - 1], x, h)
    return E


def integral_quotient(a, b, N):
    h = N // 2
    M = sympy.zeros(h, h)
    for j in range(h):
        col = np.zeros(h, dtype=object)
        col[j] = 1
        c = mul(b, col, h)
        for i in range(h):
            M[i, j] = int(c[i])
    q = M.LUsolve(sympy.Matrix([int(x) for x in a]))
    return all(qi.is_integer for qi in q)


def reflection_set(N):
    """{±sqrt kappa} ∪ (t-2)/2 pairs {x, kappa/x}, kappa = zeta^{2c}, t = N/2 - 2 (exponents)"""
    c = int(rng.integers(N // 2))
    fixed = [c, c + N // 2]
    others = [a for a in range(N) if a not in fixed and a < (2 * c - a) % N]
    pick = rng.choice(len(others), size=N // 4 - 2, replace=False)
    T = set(fixed)
    for i in pick:
        a = others[i]
        T |= {a, (2 * c - a) % N}
    return sorted(T)


def main():
    N = 32
    for _ in range(6):
        T = sorted(rng.choice(N, 14, replace=False).tolist())
        lhs = np.exp(-1j * np.pi * sum(T) / N) * ecoef(T, N, 7)
        assert abs(lhs.imag) < 1e-9 and abs(arc_masses(T, N, 20000).sum() / (2 * np.pi) - lhs.real) < 1e-6 * max(1, abs(lhs))
    print("(1) arc-mass formula checked on random 14-sets at N = 32")
    for _ in range(100):
        T = reflection_set(N)
        assert len(T) == 14 and abs(ecoef(T, N, 7)) < 1e-8
    print("(2) 100 random reflection sets at N = 32 are zeros of e_7")
    N, t = 16, 6
    zeros = nodom = anti = refl = 0
    for T in itertools.combinations(range(N), t):
        z = abs(ecoef(T, N, 3)) < 1e-8
        nd = not dominant_somewhere(T, N, 1600)
        assert z == nd, T
        if z:
            zeros += 1
            S = set(T)
            a = all((x + N // 2) % N in S for x in S)
            r = any(all((2 * c - x) % N in S for x in S) and c in S and (c + N // 2) % N in S for c in range(N // 2))
            anti += a
            refl += (r and not a)
    assert (zeros, anti, refl) == (392, 56, 144), (zeros, anti, refl)
    print("(3) N = 16, t = 6: no dominant arc at any conjugate  <=>  zero of e_3; 392 zeros = 56 antipodal + 144 reflection + %d others"
          % (zeros - anti - refl))
    N, j = 32, 7
    agree = 0
    for _ in range(60):
        Tp = sorted(rng.choice(N, 2 * j - 1, replace=False).tolist())
        E = esym(Tp, N, j)
        if not any(E[j - 1]):
            continue
        x = -ecoef(Tp, N, j) / ecoef(Tp, N, j - 1)
        assert abs(abs(x) - 1) < 1e-9
        k = np.angle(x) / (2 * np.pi / N)
        agree += (abs(k - round(k)) < 1e-7) == integral_quotient(E[j], E[j - 1], N)
    assert agree >= 55, agree
    for T in SP32:
        E = esym(list(T[1:]), N, j)
        assert integral_quotient(E[j], E[j - 1], N)
    print("(4) N = 32: completion in mu_N agrees with integrality of e_7/e_6 on %d random 13-sets; integral for all %d sporadic zeros"
          % (agree, len(SP32)))
    h = N // 2
    z = np.exp(2j * np.pi / N)
    ks = np.arange(1, N, 2)
    mism = 0
    for cls in itertools.combinations(range(h), 4):
        for sg in itertools.product((0, 1), repeat=4):
            R = [a + h * s for a, s in zip(cls, sg)]
            v = np.array([sum(z ** (k * a) for a in R) for k in ks])
            e4 = np.array([z ** (k * sum(R)) for k in ks])
            th = e4 * np.conj(v) / v
            tors = np.allclose(th ** N, 1, atol=1e-8)
            sym = any(all((c - a) % N in R for a in R) for c in range(N))
            mism += tors != sym
    assert mism == 0, mism
    print("(5) N = 32: Theta(R) in mu_N exactly for the reflection-symmetric antipodal-free 4-sets")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
