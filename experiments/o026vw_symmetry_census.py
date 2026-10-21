#!/usr/bin/env python3
"""
o026vw — symmetry census of the middle-window zeros with baselines, and the induction from the horizon (round note §214).

Runtime: about 2 min.  numpy, sympy.

Setting.  N = 32, t = 14, window e_7; the dominant sporadic shape of §198 ("5 antipodal pairs + 4 singles"): T = R ⊔ ±sqrt(Q), R an
antipodal-free 4-set (the singles), Q ⊂ Z/16 a 5-set (the squares of the pairs).  The window is e_2(Q) e_3(R) = e_3(Q) e_1(R) (Graeffe).

Claims.
(1) [T] Exhaustive census of the shape at N = 32: 46 208 zeros from non-degenerate bulks (§198 A6).  Every zero has singles in one of three
    symmetric classes, and the 21 504 antipodal-free 4-sets (74 %) outside them host no zero:
        R reflection-symmetric             3 136 sets, 40 832 zeros (13.0 per set)
        R in one parity class (the other   1 024 sets,  2 816 zeros (2.75 per set); T is then fixed by x -> ±x^{17}
          parity class of T is closed)
        R^2 reflection-symmetric at 16     3 456 sets,  2 560 zeros (0.74 per set)
        none of these                     21 504 sets,      0 zeros
(2) [T] Vacuity of the broad test: "an affine symmetry of T, of its singles, of their squares, or of its pair-squares at some tower level"
    holds for 1 793 of 2 000 random 14-subsets of Z/32 and for all 4 368 five-subsets of Z/16 (any 2-point part is reflection-
    symmetric), so it carries no information.
(3) [P]+[T] Induction step for the dominant class.  If R is reflection-symmetric, Theta(R) is a root of unity (§212(e)), and the zero
    reduces to one condition on the bulk one level down: the ideal (u), u = e_2(Q) ∈ Z[zeta_16], is fixed by complex conjugation (then the
    phase is one of the N roots of unity).  At the horizon (level 16, |Q| = 5), exhaustively: 1 824 of the 4 320 bulks with u != 0 satisfy
    it, and they are exactly the bulks with N(u) a power of 2.  The direction "2-power norm => fixed ideal" is [P] ((1 - zeta) is fixed);
    the converse is [T] here.  Only 320 of the 1 824 are reflection-symmetric sets.  Since h^+ = 1, each such u is a root of unity times
    a product of chord ratios (1 - zeta^a)/(1 - zeta) and a power of (1 - zeta) (van der Linden; Washington Thm 8.2).
(4) [M] One level above the horizon (level 32, |Q| = 13, u = e_6(Q)), 3 000 sampled bulks: 76 (2.5 %) satisfy the condition; 73 have 2-power
    norm, and every odd factor is p^2 with p = ±1 mod 32 (a prime fixed by the reflection, or a conjugate pair; 35 of 425 in a scratch
    sample of 20 000).

The prize is not proved.
"""
import itertools
import random
from collections import Counter, defaultdict

import numpy as np
import sympy

N, h = 32, 16
P = (998244353, 7340033)


def refl(S, n):
    S = set(x % n for x in S)
    return any(all((c - x) % n in S for x in S) for c in range(n))


def aff_stab(S, n):
    S = set(x % n for x in S)
    return [(s, k) for s in range(1, n, 2) for k in range(n) if (s, k) != (1, 0) and all((k + s * x) % n in S for x in S)]


def tower(T, n):
    out, cur = [], set(T)
    while n >= 4 and cur:
        hh = n // 2
        R = sorted(a for a in cur if (a + hh) % n not in cur)
        Q = sorted(a for a in cur if a < hh and (a + hh) % n in cur)
        out.append((n, R, Q))
        cur, n = set(Q), hh
    return out


def broad_symmetry(T, n):
    if aff_stab(T, n):
        return True
    for m, R, Q in tower(T, n):
        if len(R) >= 2 and (aff_stab(R, m) or aff_stab([x % (m // 2) for x in R], m // 2)):
            return True
        if len(Q) >= 2 and aff_stab(Q, m // 2):
            return True
    return False


def root(o, p):
    for g0 in range(2, p):
        g = pow(g0, (p - 1) // o, p)
        if pow(g, o // 2, p) == p - 1:
            return g


ZS = [root(N, p) for p in P]


def esym_mod(exps, k, i):
    e = [1] + [0] * k
    for a in exps:
        v = pow(ZS[i], a % N, P[i])
        for r in range(k, 0, -1):
            e[r] = (e[r] + e[r - 1] * v) % P[i]
    return e


def exact_e7_zero(T):
    E = [np.zeros(h, dtype=np.int64) for _ in range(8)]
    E[0][0] = 1
    for a in T:
        v = np.zeros(h, dtype=np.int64)
        v[a % h] = 1 if a < h else -1
        for r in range(7, 0, -1):
            f = np.convolve(E[r - 1], v)
            o = f[:h].copy()
            o[: len(f) - h] -= f[h:]
            E[r] = E[r] + o
    return not E[7].any()


def classify(R):
    if refl(R, N):
        return "R refl"
    if refl([x % h for x in R], h):
        return "R^2 refl"
    if len({x % 2 for x in R}) == 1:
        return "one parity class"
    return "other"


def shape_census():
    keys = defaultdict(list)
    base = Counter()
    for cls in itertools.combinations(range(h), 4):
        for sg in itertools.product((0, 1), repeat=4):
            R = tuple(a + h * s for a, s in zip(cls, sg))
            base[classify(R)] += 1
            key = []
            for i in range(2):
                e = esym_mod(R, 3, i)
                key.append(e[3] * pow(e[1], P[i] - 2, P[i]) % P[i])
            keys[tuple(key)].append((set(cls), R))
    zeros = Counter()
    for Q in itertools.combinations(range(h), 5):
        Qe = [2 * s for s in Q]
        key = []
        for i in range(2):
            e = esym_mod(Qe, 3, i)
            if e[2] == 0:
                key = None
                break
            key.append(e[3] * pow(e[2], P[i] - 2, P[i]) % P[i])
        if key is None:
            continue
        for c, R in keys.get(tuple(key), ()):
            if c & set(Q):
                continue
            T = sorted(set(R) | {a for s in Q for a in (s, s + h)})
            assert exact_e7_zero(T), T
            zeros[classify(R)] += 1
    return zeros, base


def horizon16():
    z = np.exp(2j * np.pi / 16)
    ks = np.arange(1, 16, 2)
    out = Counter()
    for Q in itertools.combinations(range(16), 5):
        u = np.array([sum(z ** (k * (a + b)) for a, b in itertools.combinations(Q, 2)) for k in ks])
        if np.abs(u).min() < 1e-9:
            continue
        fixed = bool(np.allclose((u / np.conj(u)) ** 32, 1, atol=1e-7))
        nm = float(np.prod(np.abs(u)))
        two = abs(nm - 2 ** round(np.log2(nm))) < 1e-6 * nm
        out[(fixed, two, refl(Q, 16))] += 1
    return out


def level32(samples, seed):
    n, k0, q = 32, 6, 13
    ks = np.arange(1, n, 2)
    z = np.exp(2j * np.pi / n)
    X = sympy.symbols("x")
    phi = sympy.Poly(X ** 16 + 1, X)
    rng = random.Random(seed)
    fixed, odd = 0, []
    for _ in range(samples):
        Q = sorted(rng.sample(range(n), q))
        E = np.zeros((k0 + 1, len(ks)), complex)
        E[0] = 1
        for a in Q:
            x = z ** (ks * a)
            for i in range(k0, 0, -1):
                E[i] = E[i] + E[i - 1] * x
        u = E[k0]
        if np.abs(u).min() < 1e-9 or not np.allclose((u / np.conj(u)) ** 64, 1, atol=1e-6):
            continue
        fixed += 1
        Ep = [sympy.Poly(0, X)] * (k0 + 1)
        Ep[0] = sympy.Poly(1, X)
        for a in Q:
            for i in range(k0, 0, -1):
                Ep[i] = (Ep[i] + Ep[i - 1] * sympy.Poly(X ** a, X)).rem(phi)
        nm = abs(int(sympy.resultant(phi.as_expr(), Ep[k0].as_expr(), X)))
        f = {p: e for p, e in sympy.factorint(nm).items() if p != 2}
        odd.append(f)
    return fixed, odd


def main():
    zeros, base = shape_census()
    assert sum(zeros.values()) == 46208 and zeros["R refl"] == 40832, zeros
    assert zeros["R^2 refl"] == 2560 and zeros["one parity class"] == 2816 and zeros["other"] == 0, zeros
    assert base == {"R refl": 3136, "R^2 refl": 3456, "one parity class": 1024, "other": 21504}, base
    print("(1) shape census at N = 32: zeros %s; baseline over antipodal-free 4-sets %s" % (dict(zeros), dict(base)))
    rng = random.Random(1)
    rand = [sorted(rng.sample(range(N), 14)) for _ in range(2000)]
    hits = sum(broad_symmetry(T, N) for T in rand)
    allQ = sum(broad_symmetry(Q, 16) for Q in itertools.combinations(range(16), 5))
    assert hits == 1793 and allQ == 4368, (hits, allQ)
    print("(2) broad tower-symmetry test: %d / 2000 random 14-sets, %d / 4368 five-subsets of Z/16 (vacuous)" % (hits, allQ))
    hz = horizon16()
    fixed = sum(v for (f, t, r), v in hz.items() if f)
    assert fixed == 1824 and sum(hz.values()) == 4320, hz
    assert all(t == f for (f, t, r) in hz), hz
    assert sum(v for (f, t, r), v in hz.items() if r) == 320 and all(f for (f, t, r) in hz if r), hz
    print("(3) horizon (level 16): %d of %d bulks have a conjugation-fixed ideal (u), exactly those with 2-power norm; 320 are "
          "reflection-symmetric" % (fixed, sum(hz.values())))
    fx, odd = level32(3000, 5)
    assert fx == 76 and sum(1 for f in odd if f) == 3, (fx, len(odd))
    for f in odd:
        for p, e in f.items():
            assert e % 2 == 0 and p % 32 in (1, 31), (p, e)
    print("(4) level 32: %d of 3000 sampled bulks have a fixed ideal; %d of them with an odd part, all squares of primes = ±1 mod 32"
          % (fx, sum(1 for f in odd if f)))
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
