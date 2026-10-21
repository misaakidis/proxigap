#!/usr/bin/env python3
"""
o026wd — the complete zero set of the middle window e_7 on 14-subsets of mu_32 (723 280 sets) and its classification by mechanism
(round note §220).

Runtime: about 5 min.  numpy.  Data: notes/o026_scripts/middle32_20261021/zeros_e7_n32_t14.npz (the zero set as 32-bit masks), produced by
notes/o026_scripts/middle32_20261021/enumerate_e7_n32.py (about 10 min; the configuration-lift enumeration of §217(f) modulo two primes).

Claims.
(1) [T] The zero set.  e_7 has exactly 723 280 zeros on the 471 435 600 subsets of size 14 of mu_32.  By number s of singles (points whose
    antipode is not in the set): s = 0: 11 440, 2: 70 560, 4: 299 648, 6: 280 960, 8: 41 728, 10: 11 776, 12: 7 168, 14: 0.  Checked here: a
    every set is verified exactly in Z[zeta_32] (so there are no false positives of the modular enumeration, and a true zero is never
    missed because it vanishes modulo every prime); the rows s <= 4 are recomputed.
(2) [T] Classification (in this order; each set is counted once):
      (a) antipodally closed                                              11 440
      (a) reflection-symmetric with both fixed points in the set           79 520
      (b) padding: free singles over a core Q (the pairs' squares) that
          kills the window for every choice of singles                    553 984
      (b) four reflection-symmetric singles over a zero at N = 16 (§217)   28 032
      (c) other                                                            50 304   (s = 4: 5 376, 6: 29 056, 8: 14 848, 10: 1 024)
    So 93.05 % of the zeros are dihedral at level 32 or lie over a structured configuration at level 16; for s = 2 the core is one of the 392
    zeros at N = 16, for s = 4 one of the 48 degenerate bulks (the mu_4-cosets plus one point), for s = 6 a mu_4-coset.
(3) [T] The 26 sporadic representatives of §198 in this window all lie in class (c); every class is invariant under Aff(Z/32), so their
    whole orbits do.
(4) [T] Class (c) on positive-dimensional cosets (scratch run coset_mechanisms_class_c.py, about 97 min; labels in class_c_mechanisms.npz):
    9 216 have a free point (e_6(T∖x) = e_7(T∖x) = 0), 30 592 a mirror pair (e_6(T∖{x, x'}) = 0, the inverse tie x u, x'/u), and 10 496 have
    neither, nor a charge of 3 or 4 points, nor a tie of at most 4 points.  The last number is exactly the count of sporadic sets of §198,
    found independently by lane L's census.  Checked here: the label file covers class (c) exactly, 300 random labels re-verified, the
    26 sporadic representatives labelled sporadic.

The prize is not proved.
"""
import itertools
import os
import random

import numpy as np

N, h = 32, 16
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "notes", "o026_scripts", "middle32_20261021", "zeros_e7_n32_t14.npz")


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


def exact_all(M, chunk=40000):
    """e_7(T) in Z[x]/(x^16 + 1) for every mask, exactly (int64; values are bounded by C(14, 7))"""
    bad = 0
    for st in range(0, len(M), chunk):
        m = M[st:st + chunk]
        E = np.zeros((len(m), 8, h), dtype=np.int64)
        E[:, 0, 0] = 1
        for a in range(N):
            sel = ((m >> np.uint64(a)) & np.uint64(1)).astype(bool)
            if not sel.any():
                continue
            sub = E[sel]
            sh, sg = a % h, (1 if a < h else -1)
            for r in range(7, 0, -1):
                prev = sub[:, r - 1, :]
                shifted = np.concatenate([-prev[:, h - sh:], prev[:, : h - sh]], axis=1) if sh else prev.copy()
                sub[:, r, :] += sg * shifted
            E[sel] = sub
        bad += int(np.any(E[:, 7, :] != 0, axis=1).sum())
    return bad


def bits(m):
    return [a for a in range(N) if (m >> a) & 1]


def perm_tables(f):
    T = np.zeros((4, 256), dtype=np.uint64)
    for k in range(4):
        for b in range(256):
            v = 0
            for i in range(8):
                if b >> i & 1:
                    v |= 1 << (f(8 * k + i) % N)
            T[k, b] = v
    return T


def apply(T, m):
    out = np.zeros_like(m)
    for k in range(4):
        out |= T[k][((m >> np.uint64(8 * k)) & np.uint64(255)).astype(np.int64)]
    return out


def rows_small():
    """recompute the rows s = 0, 2, 4 by the configuration lift modulo two primes"""
    P = [998244353, 7340033]

    def root(o, p):
        for g0 in range(2, p):
            g = pow(g0, (p - 1) // o, p)
            if pow(g, o // 2, p) == p - 1:
                return g

    Z = [root(N, p) for p in P]
    pw = [[pow(Z[i], e, P[i]) for e in range(N)] for i in range(2)]
    out = {}
    for s in (0, 2, 4):
        q = (14 - s) // 2
        found = set()
        for C in itertools.combinations(range(h), s):
            rest = [a for a in range(h) if a not in C]
            Qs = list(itertools.combinations(rest, q))
            signs = list(itertools.product((0, 1), repeat=s))
            ok = np.ones((len(Qs), len(signs)), bool)
            for i in range(2):
                p = P[i]
                EQ = np.zeros((len(Qs), 4), dtype=np.int64)
                for r, Q in enumerate(Qs):
                    e = [1, 0, 0, 0]
                    for x in Q:
                        v = pw[i][(2 * x) % N]
                        for k in range(3, 0, -1):
                            e[k] = (e[k] + e[k - 1] * v) % p
                    EQ[r] = [e[0], (-e[1]) % p, e[2], (-e[3]) % p]
                B = np.zeros((len(signs), 4), dtype=np.int64)
                for r, sg in enumerate(signs):
                    e = [1] + [0] * s
                    for a, b in zip(C, sg):
                        v = pw[i][(a + h * b) % N]
                        for k in range(s, 0, -1):
                            e[k] = (e[k] + e[k - 1] * v) % p
                    bb = [e[2 * k + 1] if 2 * k + 1 <= s else 0 for k in range(4)]
                    B[r] = bb[::-1]
                ok &= (EQ @ B.T) % p == 0
            for a_, b_ in zip(*np.nonzero(ok)):
                m = 0
                for a, b in zip(C, signs[b_]):
                    m |= 1 << (a + h * b)
                for x in Qs[a_]:
                    m |= (1 << x) | (1 << (x + h))
                found.add(m)
        out[s] = found
    return out


def classify(M):
    rot16 = perm_tables(lambda a: a + 16)
    anti = apply(rot16, M) == M
    singles = M & ~apply(rot16, M)
    s = np.array([bin(int(x)).count("1") for x in singles])
    refl_fix = np.zeros(len(M), bool)
    R_refl = np.zeros(len(M), bool)
    for c in range(N):
        Tc = perm_tables(lambda a, c=c: c - a)
        inv = apply(Tc, M) == M
        if c % 2 == 0:
            f1 = np.uint64(1) << np.uint64(c // 2)
            f2 = np.uint64(1) << np.uint64(c // 2 + 16)
            refl_fix |= inv & ((M & f1) != 0) & ((M & f2) != 0)
        R_refl |= apply(Tc, singles) == singles
    z16 = np.exp(2j * np.pi / 16)
    ks = np.arange(1, 16, 2)

    def killing_core(m, s_):
        Q = [a for a in range(16) if (m >> a) & 1 and (m >> (a + 16)) & 1]
        E = np.zeros((4, len(ks)), complex)
        E[0] = 1
        for a in Q:
            x = z16 ** (ks * a)
            for i in range(3, 0, -1):
                E[i] = E[i] + E[i - 1] * x
        return all(np.abs(E[l]).max() < 1e-8 for l in range(max(3 - (s_ - 1) // 2, 0), 4))

    pad = np.array([s_ >= 2 and killing_core(int(m), int(s_)) for m, s_ in zip(M, s)])
    cls = np.where(anti, "a anti", np.where(refl_fix, "a refl", np.where(pad, "b pad",
                   np.where((s == 4) & R_refl, "b lift", "c"))))
    return cls, s


def _evals(pts, k):
    z = np.exp(2j * np.pi / N)
    ks = np.arange(1, N, 2)
    sh = pts.shape[:-1]
    E = np.zeros(sh + (k + 1, len(ks)), complex)
    E[..., 0, :] = 1
    for i in range(pts.shape[-1]):
        x = z ** (pts[..., i, None] * ks)
        for r in range(k, 0, -1):
            E[..., r, :] = E[..., r, :] + E[..., r - 1, :] * x
    return E


def coset_mechanism(T):
    """1 free point, 2 mirror pair, 3 charge (w = 3, 4), 4 tie (|A| <= 4), 0 none"""
    T = np.array(T)
    z0 = lambda v: np.abs(v).max(axis=-1) < 1e-7
    for i in range(14):
        E = _evals(np.delete(T, i)[None, :], 7)[0]
        if z0(E[6]) and z0(E[7]):
            return 1
    pairs = np.array(list(itertools.combinations(range(14), 2)))
    if z0(_evals(np.array([np.delete(T, p) for p in pairs]), 6)[:, 6, :]).any():
        return 2
    for w in (3, 4):
        subs = np.array(list(itertools.combinations(range(14), w)))
        ER = _evals(np.array([np.delete(T, sb) for sb in subs]), 7)
        EQ = _evals(T[subs], w)
        gap = np.ones(len(subs), bool)
        for l in range(8 - w, 7):
            gap &= z0(ER[:, l, :])
        if (gap & z0(ER[:, 7, :] + EQ[:, w, :] * ER[:, 7 - w, :])).any():
            return 3
    for a in (1, 2, 3, 4):
        subs = np.array(list(itertools.combinations(range(14), a)))
        EA = _evals(T[subs], a)
        EB = _evals(np.array([np.delete(T, sb) for sb in subs]), 7)
        ok = np.ones(len(subs), bool)
        for i in range(a + 1):
            ok &= z0(EA[:, i, :]) | z0(EB[:, 7 - i, :])
        if ok.any():
            return 4
    return 0


def main():
    M = np.load(DATA)["masks"].astype(np.uint64)
    assert len(M) == 723280 and len(np.unique(M)) == len(M)
    singles = M & ~((M << np.uint64(16)) | (M >> np.uint64(16))) & np.uint64(0xFFFFFFFF)
    rows = {}
    for x in singles:
        k = bin(int(x)).count("1")
        rows[k] = rows.get(k, 0) + 1
    assert rows == {0: 11440, 2: 70560, 4: 299648, 6: 280960, 8: 41728, 10: 11776, 12: 7168}, rows
    rng = random.Random(219)
    for m in rng.sample(list(M), 300):
        assert exact_e7_zero(bits(int(m)))
    assert exact_all(M) == 0
    small = rows_small()
    have = {k: {int(m) for m, x in zip(M, singles) if bin(int(x)).count("1") == k} for k in (0, 2, 4)}
    assert all(small[k] == have[k] for k in (0, 2, 4))
    print("(1) 723 280 zeros of e_7 on 14-subsets of mu_32; rows by singles", rows, "; all exact in Z[zeta_32]; rows s <= 4 recomputed")
    cls, s = classify(M)
    tally = {}
    for c in cls:
        tally[str(c)] = tally.get(str(c), 0) + 1
    assert tally == {"a anti": 11440, "a refl": 79520, "b pad": 553984, "b lift": 28032, "c": 50304}, tally
    crow = {int(k): int(((cls == "c") & (s == k)).sum()) for k in range(0, 15, 2) if ((cls == "c") & (s == k)).sum()}
    assert crow == {4: 5376, 6: 29056, 8: 14848, 10: 1024}, crow
    print("(2) classification", tally, "; class (c) by singles", crow)
    line = [l for l in open(os.path.join(HERE, "o026vl_A_counterexamples.py")).read().splitlines() if l.startswith("SPORADIC_32 =")][0]
    reps = [T for (a, b, T, o) in eval(line.split("=", 1)[1]) if (a, b) == (0, 7)]
    idx = {int(m): i for i, m in enumerate(M)}
    for T in reps:
        m = sum(1 << a for a in T)
        assert m in idx and cls[idx[m]] == "c", T
    print("(3) the %d sporadic representatives of section 198 in this window all lie in class (c)" % len(reps))
    lab = np.load(os.path.join(os.path.dirname(DATA), "class_c_mechanisms.npz"))
    assert np.array_equal(np.sort(lab["masks"].astype(np.uint64)), np.sort(M[cls == "c"]))
    codes = lab["codes"]
    assert [int((codes == k).sum()) for k in (0, 1, 2)] == [10496, 9216, 30592]
    lm = {int(m): int(c) for m, c in zip(lab["masks"], codes)}
    for T in reps:
        assert lm[sum(1 << a for a in T)] == 0
    rng2 = random.Random(4)
    picks = rng2.sample(range(len(codes)), 300)
    for i in picks:
        T = bits(int(lab["masks"][i]))
        got = coset_mechanism(T)
        assert got == int(codes[i]), (T, got, int(codes[i]))
    print("(4) class (c): free point 9216, mirror pair 30592, sporadic 10496 (= lane L's count); 300 labels re-verified")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
