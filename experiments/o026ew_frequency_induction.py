#!/usr/bin/env python3
r"""O026ew -- INDUCTION IN THE FREQUENCY DOMAIN: the rung step is a first-order filter, a removed point sounds as its pure tone
in the gap, the spectrum of a locator on the circle is mirror-symmetric, hence the read phases of every rung are closed under
q <-> 2M-1-a-q, and every bad gamma of a structured line has the phase gamma/conj(gamma) = x^{m'} zeta^{-j}   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 84.  Runtime ~2 min (twelve engine runs at n = 32).
R_q = sum_i x^i P_{q+Mi} (the bulk response, P_S mod (z^M - x)), L_q = P_q + zeta^j P_{q+Mm'} (the ends), S the hole-completed
set, c = (-1)^{|S|} omega(S), conj is complex conjugation.

 (a) [P]+[T] THE TONE LAW.  F_k(T) = ((H_u + gamma H_w) v_T)_k.  If T' is a rung-a certificate for gamma and s in T', then
     F_{k+1}(T' - s) = s F_k(T' - s) for k < a: the gap harmonics of T' - s are the pure tone of s; removing two points leaves a
     two-tone sequence.  Exact mod q on 2000 sampled certificates per line (two removals each), M = 2 rung 3, M = 4 rung 5, and
     all 79 at M = 8 rung 9.  The tone is silent (F_0 = 0, the smaller set is a certificate one rung up) on 499 / 4000, 1669 / 4000,
     23 / 158 removals.
 (b) [P]+[T] THE MIRROR.  For ANY set at rung a <= M (|T| = n/2 - a), the read phases q >= M - a are closed under
     q' = 2M - 1 - a - q and R_{q'} = c x^{m'} conj(R_q), L_{q'} = c zeta^j conj(L_q): 19600 of 19600 random checks over six lines.
 (c) [P]+[T] THE PHASE LAW.  On every certificate that is consistent over C, gamma/conj(gamma) = x^{m'} zeta^{-j}.  Full census
     of twelve (line, rung) pairs; the only certificates not consistent over C are the 191 accidents of rung 2 of the level-2
     line (section 83).  Hence rung a is a - 1 real equations, and with section 82.3 gamma is determined up to sign.
 (d) [T] THE SIGNS, on the lines with x^{m'} = zeta^j (gamma real): negative / positive = 329968 / 213353 (M = 2, j = 7, rung 2),
     34945 / 20365 (rung 3), 2758 / 1526 (rung 4), 121 / 68 (rung 5); 306992 / 2189 (M = 4, j = 6, rung 4), 82679 / 192 (rung 5),
     17810 / 8 (rung 6).  No formula.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, random, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; rng = random.Random(4); wv = np.exp(2j * np.pi * np.arange(n) / n); w = lambda e: wv[e % n]
    def phases(Sarr, M, j):
        mp = h // M - 1; P = np.zeros((Sarr.shape[0], h + M), dtype=complex); P[:, 0] = 1
        for c in range(Sarr.shape[1]):
            r = wv[Sarr[:, c]][:, None]; P = np.concatenate([np.zeros((P.shape[0], 1)), P[:, :-1]], axis=1) - r * P
        x = w(M // 2); R = np.stack([sum(P[:, k + M * i] * x ** i for i in range(mp + 1)) for k in range(M)], axis=1)
        L = np.stack([P[:, k] + w(j) * P[:, k + M * mp] for k in range(M)], axis=1); return R, L, x ** mp / w(j)
    # (b)
    good = tot = 0
    for M, j in ((2, 7), (2, 4), (4, 6), (4, 3), (8, 1), (8, 5)):
        for a in range(1, M + 1):
            S = np.array([rng.sample(range(n), h - a) + list(range(M - 1)) for _ in range(200)]); R, L, ph = phases(S, M, j)
            c = (-1) ** S.shape[1] * wv[S.sum(axis=1) % n]
            for qq in range(M - a, M):
                q2 = 2 * M - 1 - a - qq; tot += 200
                good += int(((abs(R[:, q2] - c * w(M // 2) ** (h // M - 1) * R[:, qq].conj()) < 1e-7) & (abs(L[:, q2] - c * w(j) * L[:, qq].conj()) < 1e-7)).sum())
    assert (good, tot) == (19600, 19600), (good, tot)
    print(f"(b) mirror identities on {good} / {tot} random (set, phase) checks  [{time.time()-t0:.0f}s]")
    # (c), (d), and the certificates for (a)
    want = {(2, 7, 2): (543512, 191, 329968, 213353), (2, 7, 3): (55310, 0, 34945, 20365), (2, 7, 4): (4284, 0, 2758, 1526), (2, 7, 5): (189, 0, 121, 68),
            (2, 4, 3): (4694, 0, None, None), (4, 6, 4): (309181, 0, 306992, 2189), (4, 6, 5): (82871, 0, 82679, 192), (4, 6, 6): (17818, 0, 17810, 8),
            (4, 3, 4): (5876, 0, None, None), (4, 3, 5): (613, 0, None, None), (8, 1, 9): (79, 0, None, None), (8, 5, 9): (79, 0, None, None)}
    keep = {}
    for (M, j, a), (ncw, accw, negw, posw) in want.items():
        roots = list(range(M - 1)); gl, red = line(n, h, M, roots, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl); assert nc == ncw
        if (M, j, a) in ((2, 7, 3), (4, 6, 5), (8, 1, 9)): keep[(M, j, a)] = (gl, red, C)
        S = np.array([sorted(T) + roots for T in C]); R, L, ph = phases(S, M, j); rd = list(range(max(0, M - a), M))
        pick = np.abs(L[:, rd]).argmax(axis=1); idx = np.arange(S.shape[0]); g0 = -R[:, rd][idx, pick] / L[:, rd][idx, pick]
        res = np.abs(R[:, rd] + g0[:, None] * L[:, rd]).max(axis=1); cons = res < 1e-6 * (1 + np.abs(g0)); law = np.abs(g0 / g0.conj() - ph) < 1e-6
        assert int((~cons).sum()) == accw and bool(law[cons].all()), (M, j, a, int((~cons).sum()))
        if negw is not None:
            assert abs(ph - 1) < 1e-12; r = g0[cons].real; assert (int((r < 0).sum()), int((r > 0).sum())) == (negw, posw), (int((r < 0).sum()), int((r > 0).sum()))
        print(f"(c) M = {M}, j = {j}, rung {a}: {nc} certificates, {int((~cons).sum())} not consistent over C, phase law on all the others"
              + (f"; gamma real, negative / positive {negw} / {posw}" if negw is not None else "") + f"  [{time.time()-t0:.0f}s]", flush=True)
    # (a)
    silent_want = {(2, 7, 3): (4000, 499), (4, 6, 5): (4000, 1669), (8, 1, 9): (158, 23)}; rng = random.Random(6)
    for (M, j, a), (g, (su, sw), C) in keep.items():
        z = lambda k: pow(g, k % n, q); items = rng.sample(sorted(C.items(), key=lambda kv: sorted(kv[0])), min(2000, len(C))); n1 = sil = n2 = 0
        def gap(T, gm, rows):
            V = poly_from_roots(sorted(T), g, q); return [sum(V[m] * (su[k + m] + gm * sw[k + m]) for m in range(len(V))) % q for k in range(rows)]
        for T, gm in items:
            assert not any(gap(T, gm, a))
            for s in rng.sample(sorted(T), 2):
                F = gap(T - {s}, gm, a + 1); assert all(F[k + 1] == z(s) * F[k] % q for k in range(a)); n1 += 1; sil += F[0] == 0
            s, s2 = rng.sample(sorted(T), 2); F = gap(T - {s, s2}, gm, a + 2); n2 += 1
            assert all((F[k + 2] - (z(s) + z(s2)) * F[k + 1] + z(s) * z(s2) * F[k]) % q == 0 for k in range(a))
        assert (n1, sil) == silent_want[(M, j, a)], (M, n1, sil)
        print(f"(a) M = {M}, rung {a}: tone law on {n1} removals ({sil} silent), two-tone law on {n2}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
