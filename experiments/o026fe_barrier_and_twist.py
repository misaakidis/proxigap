#!/usr/bin/env python3
r"""O026fe -- THE BARRIER AND THE TWIST TEST: E4 is false over small fields (certificates with no periodic part exist over
F_97), so no argument valid over every field containing mu_2n proves it; the Galois twist separates the characteristic-zero
certificates from the small-field extras, imperfectly; the extras that pass are twist-fixed sets; "structural" is an identity in
Z[zeta] on every certificate of rung 2; the extra row of rung M+1 is the mirror of the top row   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) sections 88 and 89.  Runtime ~10 min (engine runs at n = 32 at seven
primes; exact group-ring arithmetic on the 543512 certificates of rung 2).  Level-4 lines (32,16), holes 0,1,2, e = 1; the
characteristic-zero census is taken at q0 = 1179649; tau is s -> s^17 (odd indices to their antipodes), the twisted line has
holes 0,17,2 and twist 17 j; defect_P(S) is the number of points of the hole-completed S outside full cosets of mu_P.

 (a) [T] <r> THE BARRIER.  At r = 97, 193, 257, 353, 449, 577 the census contains the census at q0 and has extra certificates:
     j = 3 rung 5: 8, 0, 1, 2, 1, 1;  j = 6 rung 5: 5, 4, 0, 2, 0, 0;  j = 4 rung 5: 6, 2, 0, 0, 1, 0;  j = 6 rung 4 (r = 97, 193,
     257): 322, 140, 25.  Every certificate of the census at q0 has defect_4 <= 7 or defect_2 <= 3; the extras reach defect_2 = 14,
     and the set 3,4,10,15,21,22,23,24,25,28,29 + holes (j = 6, rung 5, r = 97) has no antipodal pair; extras with no
     antipodal pair also occur at primes r = 1 mod 64 (which contain mu_2n), printed by the run.  M = 8, rung 9: no extra.
 (b) [T] THE TWIST TEST.  On the twist-stable lines every certificate of the census at q0 has its twist image a certificate of
     the twisted line with the same gamma, at every r; of the extras of (a) on those lines the twist image is a certificate
     (always with the same gamma) on 22 of 322, 3 of 140, 1 of 25 (j = 6, rung 4), 1 of 5, 0 of 4, 0 of 2 (j = 6, rung 5),
     5 of 6, 2 of 2, 1 of 1 (j = 4, rung 5); the deck image is a certificate with the same gamma on every extra.  Every extra
     that passes has defect_2 <= 1 and its twist image is a deck rotation of it; no failing extra has that property.  Scratch run over all
     six (line, rung) pairs and six primes: 1208 extras, 37 pass, 1208 pass the deck test, no certificate of the census at q0 fails.
 (c) [T] <0> On ALL 543512 certificates of rung 2 of the level-2 line (hole 0, j = 7) at q0 the minor alpha = U_0 W_1 - U_1 W_0
     is computed exactly in Z[zeta_32]: alpha = 0 on 543321, alpha != 0 on 191 (section 83's accidents); largest mass 2296820.
 (d) [P]+[T] <0> MIRROR CLOSURE AT RUNG M+1 (lane R, R18 finding 6): |S| = M(m'+1) - 2; R_{M-2-q} = c x^{m'} conj(R_q),
     L_{M-2-q} = c zeta^j conj(L_q) for q <= M-2; R_{M-1} = c x^{m'-1} conj(R_{M-1}); the extra row (x R_{M-1}, zeta^j P_{M-1+M(m'-1)})
     is c (x^{m'} conj(R_{M-1}), zeta^j conj(L_{M-1})).  1800 of 1800 random multisets, six lines.
 (e) [T] Section 87 on sets and multisets: of the 55310 rung-3 certificates 50687 are sets (N+ + N- = 13, so N- even forces
     T < 0) and 4623 multisets (N+ + N- = 12, no parity argument); T > 1 + 1e-9 with N- even occurs on none of either.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, math, random, time
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at

Q0 = 1179649; n = 32; h = 16

def census(M, R, j, a, q):
    g = ns.order_n_elt(n, q); gl, red = line(n, h, M, R, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl); assert len(C) == nc; return C

def defect(S, P):
    Sc = Counter(S); K = Counter(Sc)
    for s in range(n // P):
        m = min(Sc[(s + t * (n // P)) % n] for t in range(P))
        for t in range(P): K[(s + t * (n // P)) % n] -= m
    return sum((+K).values())

if __name__ == "__main__":
    t0 = time.time(); primes = (97, 193, 257, 353, 449, 577); R = [0, 1, 2]; Rt = [0, 17, 2]; Rd = [8, 9, 10]
    want = {(3, 5): ((8, 0, 1, 2, 1, 1), None), (6, 5): ((5, 4, 0, 2, 0, 0), (1, 0, 0, 0, 0, 0)), (4, 5): ((6, 2, 0, 0, 1, 0), (5, 2, 0, 0, 1, 0)),
            (6, 4): ((322, 140, 25), (22, 3, 1))}
    nopair = frozenset([3, 4, 10, 15, 21, 22, 23, 24, 25, 28, 29]); np64 = []
    deckimg = lambda S: any(sorted((s + 8 * i) % n for s in S) == sorted((17 * s) % n for s in S) for i in range(4))
    for (j, a), (exw, passw) in want.items():
        base = census(4, R, j, a, Q0); assert all(defect(sorted(T) + R, 4) <= 7 or defect(sorted(T) + R, 2) <= 3 for T in base)
        for i, r in enumerate(primes[:len(exw)]):
            C = census(4, R, j, a, r); assert set(base) <= set(C); ex = [T for T in C if T not in base]; assert len(ex) == exw[i], (j, a, r, len(ex))
            if (j, a, r) == (6, 5, 97): assert nopair in ex and defect(sorted(nopair) + R, 2) == 14
            if r % 64 == 1: np64 += [(j, a, r, sorted(T)) for T in ex if defect(sorted(T) + R, 2) == len(T) + 3]
            Cd = census(4, Rd, j, a, r); assert all(Cd.get(frozenset((s + 8) % n for s in T)) == C[T] for T in ex)
            if passw is not None:
                Ct = census(4, Rt, (17 * j) % n, a, r); tw = lambda T: frozenset((17 * s) % n for s in T)
                assert all(Ct.get(tw(T)) == C[T] for T in base)
                ok = [T for T in ex if tw(T) in Ct]; assert len(ok) == passw[i] and all(Ct[tw(T)] == C[T] and defect(sorted(T) + R, 2) <= 1 and deckimg(sorted(T) + R) for T in ok), (j, a, r, len(ok))
                assert not any(deckimg(sorted(T) + R) for T in ex if T not in ok)
        print(f"(a,b) j = {j}, rung {a}: extras {exw}" + (f", passing the twist {passw}, all with defect_2 <= 1" if passw else " (the twist moves the line)") + f"  [{time.time()-t0:.0f}s]", flush=True)
    assert np64; print(f"(a) extras with no antipodal pair at primes r = 1 mod 64: {len(np64)}, e.g. (j, rung, r, T) = {np64[0]}")
    base8 = census(8, list(range(7)), 1, 9, Q0); assert all(set(census(8, list(range(7)), 1, 9, r)) == set(base8) for r in primes)
    print(f"(a) M = 8, rung 9: no extra at the six primes  [{time.time()-t0:.0f}s]")
    # (d)
    rng = random.Random(12); wv = np.exp(2j * np.pi * np.arange(n) / n); good = tot = 0
    for M, j in ((2, 7), (2, 4), (4, 6), (4, 3), (8, 1), (8, 5)):
        mp = h // M - 1; x = wv[M // 2]; zj = wv[j % n]
        for _ in range(300):
            S = [rng.randrange(n) for _ in range(M * (mp + 1) - 2)]; P = np.zeros(h + M, dtype=complex); P[0] = 1
            for s in S: P = np.concatenate([[0], P[:-1]]) - wv[s] * P
            c = (-1) ** len(S) * wv[sum(S) % n]; Rr = [sum(P[q + M * i] * x ** i for i in range(mp + 1)) for q in range(M)]; L = [P[q] + zj * P[q + M * mp] for q in range(M)]
            ok = all(abs(Rr[M - 2 - q] - c * x ** mp * np.conj(Rr[q])) < 1e-6 and abs(L[M - 2 - q] - c * zj * np.conj(L[q])) < 1e-6 for q in range(M - 1))
            ok &= abs(Rr[M - 1] - c * x ** (mp - 1) * np.conj(Rr[M - 1])) < 1e-6 and abs(x * Rr[M - 1] - c * x ** mp * np.conj(Rr[M - 1])) < 1e-6
            ok &= abs(zj * P[M - 1 + M * (mp - 1)] - c * zj * np.conj(L[M - 1])) < 1e-6; tot += 1; good += bool(ok)
    assert (good, tot) == (1800, 1800); print(f"(d) mirror closure at rung M+1 on {good} / {tot} random multisets  [{time.time()-t0:.0f}s]")
    # (e)
    psi = math.pi / 32; gl, red = line(n, h, 2, [0], 1, 7, Q0); (nb, nc), C3 = certs_at(n, h, 3, Q0, red, gl); tab = Counter()
    for T in C3:
        S = sorted(T) + [0]; Np = sum(1 for s in S if 1 <= s <= 16); Nm = sum(1 for s in S if s >= 17)
        tab[(0 in T, Np + Nm, Nm % 2 == 0 and math.prod(math.tan((psi - 2 * math.pi * s / n) / 2) for s in S) > 1 + 1e-9)] += 1
    assert dict(tab) == {(False, 13, False): 50687, (True, 12, False): 4623}, tab
    print(f"(e) rung 3: 50687 sets, 4623 multisets; T > 1 (tolerance 1e-9) with N- even on none of either  [{time.time()-t0:.0f}s]")
    # (c)
    j = 7; fW = [ns.add(a_, ns.mulmono(n, b_, j)) for a_, b_ in zip(ns.E(n, 8, 0), ns.E(n, 8, 7))]; ex = ns.exact_line(n, h, 2, [0], ns.EV(n, 2, 8, 1), fW)
    g = ns.order_n_elt(n, Q0); (nb, nc), C = certs_at(n, h, 2, Q0, ns.reduce_line(ex, g, Q0), g); assert nc == 543512
    Ts = np.array([sorted(T) for T in sorted(C, key=sorted)], dtype=np.int64); ar = np.arange(32)
    def ring(v): out = np.zeros(32, dtype=np.int64); out[:16] = v; return out
    su = np.array([ring(v) for v in ex[0]]); sw = np.array([ring(v) for v in ex[1]])
    def rollby(A, s): return np.take_along_axis(A, ((ar[None, :] - s[:, None]) % 32)[:, None, :].repeat(A.shape[1], axis=1), axis=2)
    def conv(A, B):
        out = np.zeros_like(A)
        for b in range(32): out += A[:, b:b + 1] * np.roll(B, b, axis=1)
        return out
    nz = 0; mm = 0
    for lo in range(0, len(Ts), 40000):
        T = Ts[lo:lo + 40000]; m = T.shape[0]; V = np.zeros((m, T.shape[1] + 1, 32), dtype=np.int64); V[:, 0, 0] = 1
        for c in range(T.shape[1]): V = np.concatenate([np.zeros((m, 1, 32), dtype=np.int64), V[:, :-1, :]], axis=1) - rollby(V, T[:, c])
        rows = []
        for syn in (su, sw):
            for k in (0, 1):
                acc = np.zeros((m, 32), dtype=np.int64)
                for d in range(T.shape[1] + 1):
                    for e in range(32):
                        if syn[k + d][e]: acc += syn[k + d][e] * np.roll(V[:, d, :], e, axis=1)
                rows.append(acc)
        al = conv(rows[0], rows[3]) - conv(rows[1], rows[2]); al = al[:, :16] - al[:, 16:]
        nz += int(np.any(al != 0, axis=1).sum()); mm = max(mm, int((al.astype(object) ** 2).sum(axis=1).max()))
    assert (nz, mm) == (191, 2296820), (nz, mm)
    print(f"(c) rung 2: alpha = 0 exactly on {nc - nz}, alpha != 0 on {nz}; largest mass {mm}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
