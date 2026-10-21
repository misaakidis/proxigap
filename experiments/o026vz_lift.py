#!/usr/bin/env python3
"""
o026vz — the lift theorem: the zeros of the middle window with reflection-symmetric singles are exactly lifts of the whole zero set of the
same window one level down (round note §217).

Runtime: about 7 min.  numpy (imports o026vw for the exhaustive census).

Setting.  N = 2^m >= 16, t = N/2 - 2, j = t/2 = N/4 - 1 (odd), the window e_j on t-subsets of mu_N.  Shape: T = R ⊔ ±sqrt(Q), R an antipodal-
free 4-set (the singles), Q ⊂ mu_{N/2} with |Q| = j - 2 (the squares of the pairs), Q disjoint from R^2.  k1 = (j-1)/2, k0 = k1 - 1.

Claims.
(1) [P] Lift theorem.  If R is reflection-symmetric with centre c (R = zeta^c R^{-1}; the centre is unique for an antipodal-free 4-set), then
    e_j(T) = 0  iff  e_{k1}(Q) = zeta^c e_{k0}(Q).
    Proof: Graeffe gives e_j(T) = ±(e_{k1}(Q) e_1(R) - e_{k0}(Q) e_3(R)); the mirror law gives e_3(R) = e_4(R) conj(e_1(R)) = zeta^{2c} zeta^{-c} e_1(R),
    and e_1(R) != 0.  Consequently: for c odd only the degenerate bulks e_{k0}(Q) = e_{k1}(Q) = 0 occur ({1, zeta} is a basis over
    Q(zeta_{N/2})); for c even and e_{k0}(Q) != 0, the condition says that the completing point of Q is -zeta^c, i.e. Q ∪ {-zeta^c} is a zero of
    e_{k1} on (j-1)-subsets of mu_{N/2}.  Since j - 1 = (N/2)/2 - 2, this is the same middle-window family at conductor N/2.
(2) [T] Exact at N = 32.  Rebuilding from the 392 zeros of e_3 on 6-subsets of mu_16 (all structured, §212(c)) gives 48 000 zeros of e_7: the
    40 832 non-degenerate zeros of the census class "R reflection-symmetric" of §214, exactly, plus 7 168 over degenerate bulks.
(3) [M] At N = 64: for 256 sampled zeros with reflection-symmetric singles, Q ∪ {-zeta_64^c} is an exact zero of e_7 on 14-subsets of mu_32; no
    odd-centre zero occurs.
(4) [P] Count.  The class is at most sum over even c of #{R with centre c} · #{T' in Z_{N/2} : -zeta^c in T'} plus the degenerate bulks, i.e. a
    polynomial factor (about N^3/32 · t'/(N/2)) times the full zero count one level down.

(5) [T] The sporadic layer is the non-torsion branch.  For the 26 sporadic representatives of §198 in the window (0, 7) at N = 32 (4 592
    sets with their orbit weights), no singles set is reflection-symmetric and no W_R (the roots of the singles' odd part) is a set of
    roots of unity: 4 singles 952 (W_R unimodular, non-torsion); 6 singles 1 176 unimodular + 448 off the circle; 8 singles 448 + 1 120;
    10 singles 448 off the circle.  So the zeros explained by the lift (torsion W_R) and the sporadic zeros are disjoint.
(6) [T] The non-torsion zeros of the 4-singles shape at N = 32 are associate coincidences.  For all 5 376 of them (classes "one parity class"
    2 816 and "R^2 reflection-symmetric" 2 560 of §214), u = e_2(Q) and v = e_1(R) satisfy u = omega·lambda·v with omega a root of unity and
    lambda real of 2-power norm (norms 2^-2, 1, 2^2, 2^4, 2^6 over Q(zeta_32)): the two have the same odd divisor.  For 1 664 of them
    lambda = (1 + zeta^a) for a single a (a rotated chord).  With h^+ = 1, every such lambda is a root of unity times a product of chord
    ratios and powers of (1 - zeta), so the sporadic layer of this shape is the associate-class problem of Conjecture U.

The prize is not proved.
"""
import itertools
import random
from collections import defaultdict

import numpy as np

import o026vw_symmetry_census as census


def ezero(T, n, j):
    c = np.array([1.0 + 0j])
    for a in T:
        c = np.convolve(c, [1, np.exp(2j * np.pi * a / n)])
    return abs(c[j]) < 1e-8


def exact_zero(T, n, j):
    h = n // 2
    E = [np.zeros(h, dtype=object) for _ in range(j + 1)]
    E[0][0] = 1
    for a in T:
        v = np.zeros(h, dtype=object)
        a %= n
        v[a % h] = 1 if a < h else -1
        for r in range(j, 0, -1):
            f = np.convolve(E[r - 1], v)
            o = f[:h].copy()
            o[: len(f) - h] -= f[h:]
            E[r] = E[r] + o
    return not any(E[j])


def rebuild32():
    N, h = 32, 16
    Z16 = [set(T) for T in itertools.combinations(range(16), 6) if ezero(T, 16, 3)]
    assert len(Z16) == 392
    built = set()
    for cls in itertools.combinations(range(h), 4):
        for sg in itertools.product((0, 1), repeat=4):
            R = tuple(a + h * s for a, s in zip(cls, sg))
            Rs = set(R)
            cs = [c for c in range(N) if all((c - x) % N in Rs for x in Rs)]
            assert len(cs) <= 1
            if not cs or cs[0] % 2:
                continue
            c = cs[0]
            sq = {x % h for x in R}
            xpt = (c // 2 + 8) % 16                                   # -zeta_32^c = zeta_16^{c/2 + 8}
            for Tp in Z16:
                if xpt in Tp:
                    Q = Tp - {xpt}
                    if not (Q & sq):
                        built.add(tuple(sorted(Rs | {a for s in Q for a in (s, s + h)})))
    z = np.exp(2j * np.pi / 16)
    deg = 0
    for T in built:
        assert exact_zero(T, 32, 7), T
        S = set(T)
        Q = [a for a in T if a < h and (a + h) % N in S]
        if all(abs(sum(z ** (k * (a + b)) for a, b in itertools.combinations(Q, 2))) < 1e-9 for k in range(1, 16, 2)):
            deg += 1
    return len(built), deg


def check64(want, seed):
    P = census.P
    N, h, q, k1, k0 = 64, 32, 13, 7, 6

    def root(o, p):
        for g0 in range(2, p):
            g = pow(g0, (p - 1) // o, p)
            if pow(g, o // 2, p) == p - 1:
                return g

    zs = [root(N, p) for p in P]

    def es(exps, k, i):
        e = [1] + [0] * k
        for a in exps:
            v = pow(zs[i], a % N, P[i])
            for r in range(k, 0, -1):
                e[r] = (e[r] + e[r - 1] * v) % P[i]
        return e

    keys = defaultdict(list)
    for S in itertools.combinations(range(h), 4):
        for sg in range(16):
            ex = tuple(S[i] + (h if (sg >> i) & 1 else 0) for i in range(4))
            Rs = set(ex)
            cs = [c for c in range(N) if all((c - x) % N in Rs for x in Rs)]
            if not cs:
                continue
            key = []
            for i in range(2):
                e = es(ex, 3, i)
                key.append(e[3] * pow(e[1], P[i] - 2, P[i]) % P[i])
            keys[tuple(key)].append((frozenset(S), cs[0]))
    rng = random.Random(seed)
    checked = ok = odd = 0
    while checked < want:
        Q = tuple(sorted(rng.sample(range(h), q)))
        key = []
        for i in range(2):
            e = es([2 * s for s in Q], k1, i)
            if e[k0] == 0:
                key = None
                break
            key.append(e[k1] * pow(e[k0], P[i] - 2, P[i]) % P[i])
        if not key:
            continue
        for S, c in keys.get(tuple(key), ()):
            if S & set(Q):
                continue
            if c % 2:
                odd += 1
                continue
            x = (c // 2 + 16) % 32
            Tp = sorted(set(Q) | {x})
            checked += 1
            ok += (x not in Q) and len(Tp) == 14 and exact_zero(Tp, 32, 7)
    return checked, ok, odd


def main():
    total, deg = rebuild32()
    zeros, _ = census.shape_census()
    assert total == 48000 and deg == 7168 and total - deg == zeros["R refl"] == 40832, (total, deg, zeros)
    print("(2) N = 32: rebuilt from the 392 zeros at N = 16: %d zeros = %d (the census class, exactly) + %d over degenerate bulks"
          % (total, total - deg, deg))
    checked, ok, odd = check64(256, 21)
    assert checked == ok == 256 and odd == 0, (checked, ok, odd)
    print("(3) N = 64: %d sampled zeros with reflection-symmetric singles all lift to zeros of e_7 at level 32; odd centres: %d" % (ok, odd))
    st = sporadic_branch()
    assert st == {(4, "unimodular"): 952, (6, "off circle"): 448, (6, "unimodular"): 1176, (8, "off circle"): 1120,
                  (8, "unimodular"): 448, (10, "off circle"): 448}, st
    print("(5) the 26 sporadic e_7 representatives at N = 32: no reflection-symmetric singles, no torsion W_R:", st)
    ac = associates32()
    assert ac == {("one parity class", True): 1280, ("one parity class", False): 1536, ("R^2 refl", True): 384, ("R^2 refl", False): 2176}, ac
    print("(6) N = 32 non-torsion zeros: u/v = root of unity x real of 2-power norm in all 5376; single chord in %d" % (ac[("one parity class", True)] + ac[("R^2 refl", True)]))
    print("The prize is not proved.")


def associates32():
    N, h = 32, 16
    P = census.P

    def emb(S, k, n):
        z = np.exp(2j * np.pi / n)
        ks = np.arange(1, n, 2)
        E = np.zeros((k + 1, len(ks)), complex)
        E[0] = 1
        for a in S:
            x = z ** (ks * a)
            for i in range(k, 0, -1):
                E[i] = E[i] + E[i - 1] * x
        return E[k]

    z32 = np.exp(2j * np.pi / N)
    ks = np.arange(1, N, 2)
    chords = [1 + z32 ** (ks * a) for a in range(1, N) if a != N // 2]
    out = {}
    for klass in ("one parity class", "R^2 refl"):
        keys = defaultdict(list)
        for cls in itertools.combinations(range(h), 4):
            for sg in itertools.product((0, 1), repeat=4):
                R = tuple(a + h * s for a, s in zip(cls, sg))
                if census.classify(R) != klass:
                    continue
                key = []
                for i in range(2):
                    e = census.esym_mod(R, 3, i)
                    key.append(e[3] * pow(e[1], P[i] - 2, P[i]) % P[i])
                keys[tuple(key)].append((set(cls), R))
        for Q in itertools.combinations(range(h), 5):
            key = []
            for i in range(2):
                e = census.esym_mod([2 * s for s in Q], 3, i)
                if e[2] == 0:
                    key = None
                    break
                key.append(e[3] * pow(e[2], P[i] - 2, P[i]) % P[i])
            if key is None:
                continue
            u = None
            for c, R in keys.get(tuple(key), ()):
                if c & set(Q):
                    continue
                if u is None:
                    u = emb([2 * s for s in Q], 2, N)
                lam = u / emb(R, 1, N)
                om2 = lam / np.conj(lam)
                assert np.allclose(om2 ** (2 * N), 1, atol=1e-6)          # lambda = omega x real
                nm = float(np.prod(np.abs(lam)))
                assert abs(np.log2(nm) - round(np.log2(nm))) < 1e-9, nm     # 2-power norm
                single = any(np.allclose(np.abs(lam / c), 1, atol=1e-7) and np.allclose((lam / c) ** (2 * N), 1, atol=1e-6) for c in chords)
                out[(klass, single)] = out.get((klass, single), 0) + 1
    return out


def sporadic_branch():
    line = [l for l in open(__file__.replace("o026vz_lift.py", "o026vl_A_counterexamples.py")).read().splitlines()
            if l.startswith("SPORADIC_32 =")][0]
    reps = [(T, o) for (a, b, T, o) in eval(line.split("=", 1)[1]) if (a, b) == (0, 7)]
    N, h = 32, 16
    out = {}
    for T, o in reps:
        S = set(T)
        R = [a for a in T if (a + h) % N not in S]
        assert not any(all((c - x) % N in S for x in R if x in S) and all((c - x) % N in set(R) for x in R) for c in range(N))
        c = np.array([1.0 + 0j])
        for a in R:
            c = np.convolve(c, [1, np.exp(2j * np.pi * a / N)])
        B = [c[i] for i in range(1, len(R) + 1, 2)]
        W = [1 / r for r in np.roots(B[::-1])]
        assert not all(abs(abs(w) - 1) < 1e-8 and abs(np.angle(w) / (2 * np.pi / h) - round(np.angle(w) / (2 * np.pi / h))) < 1e-6 for w in W)
        key = (len(R), "unimodular" if all(abs(abs(w) - 1) < 1e-8 for w in W) else "off circle")
        out[key] = out.get(key, 0) + o
    return out


if __name__ == "__main__":
    main()
