"""Pencil rigidity on the smooth domain: structured pencils are dihedral or Fregier-concurrent, accidents at a split prime
are deterministic (absent above a small prime, never near the structured maximum), not glass-like 1/p events.

Pencil lemma [P] (any field): the pencil <Lambda_E, Lambda_E'> with t = |E cap E'| has split members
Lambda_{E cap E'} * (fibres of phi = Lambda_{E minus E'} / Lambda_{E' minus E}) inside mu_N, hence
V <= (N - t)/(e - t), with equality iff mu_N minus (E cap E') is a union of full fibres of phi.

Claims checked exactly:
 1. N = 16, e = 2, 3, 4, all pencils (rotation-orbit weighted), at the characteristic-0 references p = 998244353 and
    p = 2013265921 (identical profiles), and the profiles
    e = 2, t = 0: {V=2: 3408, 3: 544, 7: 8, 8: 9}  (8: x -> -x and the 8 fixed-point-free reflections; 7: the 8
    reflections with two fixed points; 3: Fregier-concurrent chord triples);
    e = 4, t = 0: {2: 450264, 3: 52, 4: 5};  e = 4, t = 2: {2: 259200, 3: 24480, 5: 672, 6: 1288, 7: 80}.
    The pencil lemma holds in every profile.
 2. Prime part, by fibre size L = e - t, at the 12 split primes 257 <= p <= 65537. Glass model: accidental ordered-pair
    incidences ~ pairs * C(N-2e+t, L) p^{-(L-1)}; one accidental pencil orbit contributes about 6 * 32 = 192.
    L = 2 (e=2 t=0, e=3 t=1, e=4 t=2): no accidental pencil at any of the 12 primes, against about 1.1e4 predicted
    incidences for e = 2 alone (56 to 112 orbit events): far rarer than glass. Accidents occur only at 97 and 193
    (e = 2 at 97: 32 pencils with V = 4).
    L = 3 (e=3 t=0, e=4 t=1): accidental pencils exactly at 353 and 449 (one orbit each: 32 pencils for e = 3, 224 for
    e = 4, t = 1), against about 3.6 predicted orbit events in total: consistent with glass.
    L = 4 (e=4 t=0): none (predicted < 0.03 events).
 3. L = 2 at larger N (every Moebius involution through two disjoint pairs of mu_N, first pair through 1):
    the stabilizing involutions are exactly the dihedral ones, (N/2 - 1) + (N/2)(N/2 - 1) + (N/2 - 1)(N/2 - 2) triples;
    at p = 998244353 the largest non-stabilizing intersection is m = 6 for N = 32, 64 (three pairs: concurrent
    diagonals of the regular N-gon; Poonen-Rubinstein: no four concurrent away from the centre for N a power of 2);
    at the small prime 7681 accidents reach m = 10 at N = 64, below N^{2/3} = 16 and far below the structured m = N
    (Stepanov / Corvaja-Zannier regime N < p^{3/4}). Scratch run at N = 128: char-0 max 6, p = 7681 max 18 < 25.4
    (notes/o026_scripts/foldkernel_20261123/pencil/involutions.log).
Runtime: about 15 s.
"""
import itertools
from math import comb
from collections import defaultdict
import numpy as np


def root(N, p):
    for g in range(2, p):
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) != 1:
            return w


def pencil_profile(N, e, p):
    w = root(N, p)
    dom = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
    subs = list(itertools.combinations(range(N), e))
    idx = {s: i for i, s in enumerate(subs)}
    n = len(subs)
    Ev = np.ones((n, N), dtype=np.int64)
    for i, s in enumerate(subs):
        for a in s:
            Ev[i] = Ev[i] * ((dom - dom[a]) % p) % p
    inv = np.zeros_like(Ev)
    nz = Ev != 0
    inv[nz] = np.array([pow(int(v), p - 2, p) for v in Ev[nz]], dtype=np.int64)
    bits = np.array([sum(1 << a for a in s) for s in subs], dtype=np.int64)
    reps, orb, seen = [], [], set()
    for s in subs:
        if s in seen:
            continue
        o = {tuple(sorted((a + r) % N for a in s)) for r in range(N)}
        seen |= o
        reps.append(idx[s]); orb.append(len(o))
    sentinel = -1 - np.arange(N, dtype=np.int64)
    acc = defaultdict(float)
    for i, o in zip(reps, orb):
        js = np.arange(n); js = js[js != i]
        t = np.array([bin(int(x)).count('1') for x in (bits[js] & bits[i])])
        R = np.where((Ev[i][None, :] != 0) & (Ev[js] != 0), Ev[i][None, :] * inv[js] % p, sentinel[None, :])
        S = np.sort(R, axis=1)
        for tt in range(e):
            sel = t == tt
            if not sel.any():
                continue
            L, St = e - tt, S[sel]
            if L == 1:
                full = (St >= 0).sum(1)
            else:
                start = np.ones(St.shape, dtype=bool); start[:, 1:] = St[:, 1:] != St[:, :-1]
                full = ((St[:, :N - L + 1] == St[:, L - 1:]) & start[:, :N - L + 1] & (St[:, :N - L + 1] >= 0)).sum(1)
            for v, c in zip(*np.unique(2 + full, return_counts=True)):
                acc[(tt, int(v))] += o * c
    out = defaultdict(dict)
    for (tt, v), c in acc.items():
        out[tt][v] = round(c / (v * (v - 1)), 6)
    return out


def involution_profile(N, p):
    w = root(N, p)
    dom = np.array([pow(w, i, p) for i in range(N)], dtype=np.int64)
    k = N.bit_length() - 1
    T = np.array([(b, c, d) for b in range(1, N) for c in range(1, N) for d in range(c + 1, N) if b not in (c, d)],
                 dtype=np.int64)
    a = dom[0]
    hist = defaultdict(int)
    for s in range(0, len(T), 20000):
        B, C, D = dom[T[s:s + 20000, 0]], dom[T[s:s + 20000, 1]], dom[T[s:s + 20000, 2]]
        gam = (a + B - C - D) % p
        alp = (a * B - C * D) % p
        bet = (gam * (a * B % p) - alp * ((a + B) % p)) % p
        num = (alp[:, None] * dom[None, :] + bet[:, None]) % p
        den = (gam[:, None] * dom[None, :] - alp[:, None]) % p
        nN, dN = num.copy(), den.copy()
        for _ in range(k):
            nN, dN = nN * nN % p, dN * dN % p
        m = ((num != 0) & (den != 0) & (nN == dN)).sum(1)
        for v, c in zip(*np.unique(m, return_counts=True)):
            hist[int(v)] += int(c)
    return dict(hist)


if __name__ == '__main__':
    REF = (998244353, 2013265921)
    SMALL = (257, 353, 449, 577, 641, 769, 1153, 3089, 7681, 12289, 40961, 65537)
    N = 16
    for e in (2, 3, 4):
        ref = pencil_profile(N, e, REF[0])
        assert ref == pencil_profile(N, e, REF[1]), ("char-0 references disagree", e)
        for tt, prof in ref.items():
            assert max(prof) <= (N - tt) // (e - tt), ("pencil lemma", e, tt, prof)
        for p in SMALL:
            prof = pencil_profile(N, e, p)
            for tt in ref:
                if e - tt == 2:
                    assert prof[tt] == ref[tt], ("accidental L=2 pencil", e, p)
                if e - tt == 3:
                    acc = {v: round(c - ref[tt].get(v, 0)) for v, c in prof[tt].items() if round(c - ref[tt].get(v, 0))}
                    want = ({2: -96, 3: 32} if e == 3 else {2: -672, 3: 224}) if p in (353, 449) else {}
                    assert acc == want, ("L=3 accidents", e, p, acc)
                if e - tt >= 4:
                    assert prof[tt] == ref[tt]
        if e == 2:
            assert ref[0] == {2: 3408, 3: 544, 7: 8, 8: 9}
            p97 = pencil_profile(N, 2, 97)
            assert p97[0] == {2: 2448, 3: 800, 4: 32, 7: 8, 8: 9}
            glass257 = sum(v * (v - 1) * c for v, c in ref[0].items()) * comb(N - 4, 2) / 257
            print(f"e=2: char-0 profile {ref[0]}; p=97 adds 32 pencils with V=4; p>=257: none (glass predicts {glass257:.0f})")
        if e == 4:
            assert ref[0] == {2: 450264, 3: 52, 4: 5}
            assert ref[2] == {2: 259200, 3: 24480, 5: 672, 6: 1288, 7: 80}
        print(f"N=16 e={e}: char-0 profile at both references; L=2 identical at all {len(SMALL)} primes 257..65537; L=3 accidents only at 353, 449")
    for N, p, mx in ((32, 998244353, 6), (64, 998244353, 6), (32, 7681, 6), (64, 7681, 10)):
        h = involution_profile(N, p)
        h2 = N // 2
        assert h[N] == (h2 - 1) + h2 * (h2 - 1) + (h2 - 1) * (h2 - 2), ("stabilizer is dihedral", N, p, h[N])
        acc = max(v for v in h if v < N)
        assert acc == mx, (N, p, acc)
        assert acc < N ** (2 / 3)
        print(f"N={N} p={p}: dihedral involutions only stabilize mu_N; max accidental intersection m={acc} (N^(2/3)={N**(2/3):.1f})")
    print("all claims hold")
