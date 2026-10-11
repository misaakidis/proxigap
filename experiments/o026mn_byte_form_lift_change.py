"""o026mn -- the byte form of the exact committee expansion: every committee term is real, tau-invariant and rho-odd, so G = C Gamma with
C = prod_t c(x_t) lift-invariant and every committee part Gamma_S in the byte field Q(zeta_{n/2})^+; the alignment law as an eigenspace
statement; the lift-change lemma; and the frame of the section 110 orbit's lift cascade (mod + fold plane note MOD_FOLD_PLANE_20261011.md,
section M21).

Conventions of o026gi / o026kj: zeta = zeta_2n (zeta^n = -1), chiral k = 1 mod 4, x_j = zeta^(k_j), c(x) = x^2 + x^-2,
K(s, t) = (x_s + x_t)/(x_s - x_t), E(S) = sum over pairs of 2^v2(k_s - k_t), F = 4N + n + E_min, fe = v(G) - F,
sk = v(S1) - 20 - E_min with S1 = sum_{|S|=5} Vand(eta_S) at lift 0 (the class-set skeleton), u = fe - sk.  Galois maps rho: zeta -> i zeta
(rho(x_j) = i x_j), tau: zeta -> -zeta (tau(x_j) = -x_j, the all-point lift), sigma: zeta -> 1/zeta.  The exact committee form is
DISCUSSION_core_readings_20261006.md section 38.4:  G = sum_S T_S,  T_S = i^(N-5) G(S) prod_{t not in S} c(x_t) prod_{S x S^c} K(s, t).
It is checked here cleared of denominators, with D = prod_{a<b}(x_a - x_b).

Claims.
  (1) [P] The byte form.  Every committee term T_S is real, tau-invariant and rho-odd: G(S)(ix) = -G(S)(x) for five points, c(ix) = -c(x),
          K(is, it) = K(s, t), there are two outsiders, and sigma K = -K over |S x S^c| = 10 factors.  With C := prod over all t of c(x_t)
          (real, rho-odd, lift-invariant, v(C) = 4N), every Gamma_S := T_S / C lies in the byte field Q(zeta_{n/2})^+, whose valuations are
          multiples of 8 (e = n/8, v(2) = n), with v(Gamma_S) = n + E(S).  So G = C Gamma at every lift.  Also E(S) = 0 mod 8: the cross pairs
          between k = 1 and k = 5 mod 8 number a(5 - a) in {0, 4, 6}.  Hence F = 4 mod 8 and, with v(G) = 4 mod 8 (framework sections 66, 113,
          by complex conjugation), fe is a multiple of 8 at every lift.  New here: the committee-level byte form and E(S) = 0 mod 8.
          Checked on named lifted sets at 64 and 128 (rho/tau/sigma action on every cleared term D T_S; v(T_S) = 4N + n + E(S)).
  (2) [P] Alignment.  S1 lies in Q(zeta_n)^+ (tau negates eta, a five-point Vandermonde has 10 chords), so S1 = S1+ + S1- (rho-even, rho-odd)
          with v(S1+) in 8Z, v(S1-) in 4 + 8Z and v(S1) = min of the two; sk = v(S1) + 4 mod 8 and fe in 8Z give
              u = -sk mod 8,   and   u = 4 mod 8  <=>  sk = 4 mod 8  <=>  S1 is led by its rho-even part S1+,
          which G (rho-odd) cannot contain.  Checked on named sets at 64 and 128 (rho S1 computed as the Galois image of the S1 vector).
  (3) [P] given section 114: the lift-change lemma.  For every lift L and point a,
              v(G^L - G^(L+a)) >= 4N + 2n + min(E_min, min_{S containing a} (E(S) - nu_max(a; S))),   nu_max(a; S) = max_{b in S} 2^v2(k_a - k_b).
          Lifting a inverts the weights K at a (K^-2 - 1 = -4 x_s x_t/(x_s + x_t)^2, relative depth 2n - 2 nu >= n) and moves G(S), S containing a,
          by relative depth >= n - nu_max(a; S) (section 114).  So no lift changes fe while fe < n/2, and lifting a point with no quarter-turn
          partner changes nothing while fe < 3n/4.  [T] Scratch counts (lane L3, census_lifts64.py data with t4.py; u_lane_checks.py): no
          violation on all 320,320 single-lift differences at 64 (715 Galois representatives x 64 lifts mod tau x 7 points; equality on 76,800)
          and on 4,480 at 128.  Re-checked here on a subset.
  (4) [T] The frame of the section 110 orbit's lift cascade (lane L2, orbit_cascade.py).  Every class set of the orbit is c S0 mod 64,
          S0 = (1, 5, 9, 17, 33, 37, 49), c = 1 mod 4.  Normal form: divide every lifted exponent by k_c mod 128; the six remaining lift bits
          lam_j are Galois invariants.  Cascade: lam33 = lam17 XOR lam49 -> u = 4; otherwise lam17 = 1 -> 36; lam17 = 0, lam33 = 0 -> 52;
          lam17 = 0, lam33 = 1 -> 68 if lam5 = lam37 else 60.  Exact on all 16 class sets x 128 lifts = 2,048 / 2,048; the naive transfer of
          M19 (handedness, digit and orientation bits read in each set's own frame) gets 1,376 / 2,048.
  (5) [T] Census numbers (lane L3, census_lifts64.py: all 715 Galois representatives x 128 lifts at 64; census_lifts128.py: 8,276 class
          sets x 128 lifts at 128, all 3,276 through the octagon {1, 33, 65, 97}, 2,500 two-pair sets without an octagon, 2,500 random; not
          recomputed here): 0 <= u <= n + 4 everywhere; max u = 68 = n + 4 at 64, only on the section 110 orbit (8 of its 128 lifts), and 60 in
          the 128 sample (M22's exhaustive two-pair census: 68 = n/2 + 4); u = 0 whenever sk = 0 mod 8; the spread max_L v(G^L) - min_L v(G^L) is at most n
          (64 at 64, on the orbit only; 48 at 128); v(G) >= 4n only on 64 lifts of the orbit, so "G not in 16 O" is not the content of the bound,
          whose relative form is G not in 4 (zeta^2 + zeta^-2)^4 S1 O.  At 128 the lift-free part of u reaches 44 at every lift.  Named rows
          asserted here with Cyc.  By the number p of quarter-turn pairs (sets, max u): at 64, p = 0: 64, 0; p = 1: 336, 0; p = 2: 280, 28;
          p = 3: 35, 68; at 128, p = 0: 1,085, 28 (a lift-free padding = 4 mod 8); p = 1: 1,136, 0; p = 2: 5,679, 60; p = 3: 376, 36.
      [C] On seeds (p >= 2 for N = 7): u <= (p - 1) n/2 + 4, one order of the expansion around the exact zero (v(1 - i) = n/2) per pair beyond
          the first; attained at 128 with p = 2 and at 64 with p = 3; for seven points it gives lemma (U), u <= n + 4.
Runtime: about 15 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, skeleton  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def act(C, vec, a):
    """The Galois map zeta -> zeta^a on a Cyc vector."""
    n, out = C.n, [0] * C.n
    for e, c in enumerate(vec):
        if c:
            f = (a * e) % (2 * n)
            if f < n:
                out[f] += c
            else:
                out[f - n] -= c
    return out


def prod(C, vs):
    r = C.mono(0)
    for v in vs:
        r = C.mul(r, v)
    return r


def cleared_terms(C, ks):
    """D * T_S for every committee S (DISCUSSION 38.4, cleared), and D = prod_{a<b}(x_a - x_b)."""
    n, N = C.n, len(ks)
    X = [C.mono(k) for k in ks]
    D = prod(C, [C.sub(X[a], X[b]) for a, b in itertools.combinations(range(N), 2)])
    cc = [C.add(C.mono(2 * k), C.mono(-2 * k)) for k in ks]
    terms = {}
    for S in itertools.combinations(range(N), 5):
        Sc = [t for t in range(N) if t not in S]
        sign = (-1) ** sum(1 for s in S for t in Sc if s > t)
        fs = [C.G([ks[s] for s in S]), C.mono((N - 5) * (n // 2))] + [cc[t] for t in Sc]
        fs += [C.add(X[s], X[t]) for s in S for t in Sc]
        fs += [C.sub(X[a], X[b]) for a, b in itertools.combinations(range(N), 2) if (a in S) == (b in S)]
        terms[S] = C.scal(sign, prod(C, fs))
    return terms, D


def S1_vec(C, cs):
    eta = [C.add(C.mono(k), C.mono(-k)) for k in cs]
    s = [0] * C.n
    for S in itertools.combinations(range(len(cs)), 5):
        s = C.add(s, prod(C, [C.sub(eta[i], eta[j]) for i, j in itertools.combinations(S, 2)]))
    return s


lifted = lambda cs, L, n: [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
Emin = lambda ks, n: min(energy(S, n) for S in itertools.combinations(ks, 5))

if __name__ == "__main__":
    t0 = time.time()
    CS = {64: Cyc(64), 128: Cyc(128)}

    # (1) the byte form
    for n, cs, L in ((64, [1, 5, 9, 17, 33, 37, 49], 16), (64, [1, 5, 9, 25, 49, 53, 61], 37), (128, [21, 25, 37, 45, 85, 97, 101], 90)):
        C = CS[n]
        ks = lifted(cs, L, n)
        terms, D = cleared_terms(C, ks)
        tot = [0] * n
        for X in terms.values():
            tot = C.add(tot, X)
        assert tot == C.mul(D, C.G(ks)), ("38.4", n, cs)
        vD, I = C.val(D), C.mono(n // 2)
        xm6 = prod(C, [C.mono(-6 * k) for k in ks])
        for S, X in terms.items():
            assert C.val(X) - vD == 28 + n + energy([ks[s] for s in S], n)
            assert act(C, X, 1 + n // 2) == C.scal(-1, C.mul(I, X))       # rho(D) = i D, rho(T_S) = -T_S
            assert act(C, X, 1 + n) == C.scal(-1, X)                        # tau(D) = -D, tau(T_S) = T_S
            assert act(C, X, 2 * n - 1) == C.scal(-1, C.mul(xm6, X))        # sigma(D) = -D prod x^-6, sigma(T_S) = T_S
            assert energy([ks[s] for s in S], n) % 8 == 0
        Cc = prod(C, [C.add(C.mono(2 * k), C.mono(-2 * k)) for k in ks])
        assert C.val(Cc) == 28 and Cc == prod(C, [C.add(C.mono(2 * k), C.mono(-2 * k)) for k in cs])   # v(C) = 4N, lift-invariant
        assert (C.val(C.G(ks)) - (28 + n + Emin(ks, n))) % 8 == 0
    print(f"(1) byte form: every committee term real, tau-invariant, rho-odd, v(T_S) = 4N + n + E(S), E(S) = 0 mod 8, fe = 0 mod 8 "
          f"(two lifted sets at 64, one at 128) [{time.time() - t0:.0f} s]")

    # (2) alignment: u = -sk mod 8, S1 led by its rho-even part iff sk = 4 mod 8
    rows = 0
    for n, cs in ((64, [1, 5, 9, 17, 33, 37, 49]), (64, [1, 5, 9, 25, 49, 53, 61]), (64, [1, 5, 9, 25, 33, 41, 49]),
                  (64, [1, 5, 25, 37, 49, 57, 61]), (128, [21, 25, 37, 45, 85, 97, 101]), (128, [1, 9, 17, 33, 65, 73, 97])):
        C = CS[n]
        s1 = S1_vec(C, cs)
        rs1 = act(C, s1, 1 + n // 2)
        vS1, E = C.val(s1), Emin(cs, n)
        sk = vS1 - 20 - E
        assert vS1 % 4 == 0
        vplus, vminus = C.val(C.add(s1, rs1)) - n, C.val(C.sub(s1, rs1)) - n
        assert vplus % 8 == 0 and vminus % 8 == 4 and vS1 == min(vplus, vminus)
        assert (vplus == vS1) == (sk % 8 == 4)
        for L in (0, 5, 77):
            ks = lifted(cs, L, n)
            u = C.val(C.G(ks)) - (28 + n + E) - sk
            assert u % 8 == (-sk) % 8
            rows += 1
    print(f"(2) alignment: S1 led by its rho-even part iff sk = 4 mod 8, and u = -sk mod 8 ({rows} certificates on 6 class sets) "
          f"[{time.time() - t0:.0f} s]")

    # (3) the lift-change lemma on a subset
    tot = tight = 0
    for n, reps, nl in ((64, 6, 64), (128, 2, 24)):
        C = CS[n]
        rng = random.Random(n + 3)
        for _ in range(reps):
            cs = sorted(rng.sample(range(1, n, 4), 7))
            E = Emin(cs, n)
            Gs = {L: C.G(lifted(cs, L, n)) for L in range(128)}
            for a in range(7):
                m = min([E] + [energy([cs[t] for t in S], n) - max(2 ** v2((cs[a] - cs[b]) % (2 * n)) for b in S if b != a)
                               for S in itertools.combinations(range(7), 5) if a in S])
                for L in range(nl):
                    d = C.sub(Gs[L], Gs[L ^ (1 << a)])
                    if any(d):
                        vd = C.val(d)
                        assert vd >= 28 + 2 * n + m, (n, cs, L, a)
                        tot += 1
                        tight += vd == 28 + 2 * n + m
    print(f"(3) lift-change lemma: {tot} nonzero single-lift differences at 64 and 128, {tight} with equality [{time.time() - t0:.0f} s]")

    # (4) the orbit frame of lane L2
    n, N2, M = 64, 128, 6
    C = CS[64]
    S0 = (1, 5, 9, 17, 33, 37, 49)
    orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1

    def cascade_normal(lam):
        if lam[33] == (lam[17] ^ lam[49]):
            return 4
        if lam[17] == 1:
            return 36
        if lam[33] == 0:
            return 52
        return 68 if lam[5] == lam[37] else 60

    sets = sorted({tuple(sorted((c * j) % n for j in S0)) for c in range(1, n, 4)})
    assert len(sets) == 16
    ok_norm = ok_naive = total = 0
    for cs in sets:
        c = [c for c in range(1, n, 4) if tuple(sorted((c * j) % n for j in S0)) == cs][0]
        E = Emin(cs, n)
        sk = 44 if cs != sets[0] else skeleton(C, list(cs))
        assert sk == 44
        c0 = min(x for x in cs if all((x + 16 * j) % n in cs for j in range(4)))
        octo = [(c0 + 16 * j) % n for j in range(4)]
        prT = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2 and a not in octo][0]
        us = []
        for L in range(128):
            ks = lifted(cs, L, n)
            u = C.val(C.G(ks)) - (28 + n + E) - sk
            us.append(u)
            kk = dict(zip(cs, ks))
            ic = pow(kk[c], -1, N2)
            lam = {j: (((kk[(j * c) % n] * ic) % N2) - j) // n for j in S0}
            assert lam[1] == 0
            ok_norm += cascade_normal(lam) == u
            total += 1
        lb = lambda L, x: (L >> cs.index(x)) & 1
        lk = lambda L, x: x + n * lb(L, x)

        def feats(L):
            A, B = (c0, (c0 + 32) % n), ((c0 + 16) % n, (c0 + 48) % n)
            h = orient(lk(L, A[0]), lk(L, A[1])) ^ orient(lk(L, B[0]), lk(L, B[1]))
            return h, lb(L, c0) ^ lb(L, (c0 + 16) % n), orient(lk(L, A[0]), lk(L, A[1])), orient(lk(L, prT[0]), lk(L, prT[1]))

        hs = feats(0)[0] if us[0] > 4 else 1 - feats(0)[0]
        for L in range(128):
            h, g, oo, o3 = feats(L)
            pred = 4 if h != hs else (36 if g == 0 else (52 if oo == 0 else (68 if o3 == 0 else 60)))
            ok_naive += pred == us[L]
        assert sorted(set(us)) == [4, 36, 52, 60, 68] and [us.count(x) for x in (4, 36, 52, 60, 68)] == [64, 32, 16, 8, 8]
    assert (ok_norm, ok_naive, total) == (2048, 1376, 2048)
    print(f"(4) orbit frame: normal-form cascade {ok_norm}/{total}, naive M19 transfer {ok_naive}/{total} [{time.time() - t0:.0f} s]")

    # (5) named census rows
    for n, cs, L, sk0, u0 in ((64, [1, 5, 9, 17, 33, 37, 49], 0, 44, 4), (64, [1, 5, 9, 17, 33, 37, 49], 16, 44, 68),
                              (64, [1, 5, 9, 25, 49, 53, 61], 0, 16, 0), (128, [21, 25, 37, 45, 85, 97, 101], 0, 76, 60),
                              (128, [49, 57, 69, 85, 113, 117, 121], 0, 68, 44), (128, [49, 57, 69, 85, 113, 117, 121], 99, 68, 44)):
        C = CS[n]
        sk = skeleton(C, cs)
        ks = lifted(cs, L, n)
        vG = C.val(C.G(ks))
        u = vG - (28 + n + Emin(cs, n)) - sk
        assert (sk, u) == (sk0, u0), (n, cs, L, sk, u)
        if n == 64 and cs[3] == 17:
            assert (vG >= 4 * n) == (L == 16)        # the orbit's u = 68 lift has G in 16 O; its u = 4 lift does not
    print(f"(5) named census rows: orbit u = 4 / 68 (G in 16 O at the latter), u = 0 at sk = 16, u = 60 and the lift-free u = 44 at 128 "
          f"[{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s.  The prize is not proved.")
