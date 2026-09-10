#!/usr/bin/env python3
"""NS1003 §49 — the geometric dictionary: centres of gravity, the landscape, moments, energies,
norms, the lattice, and the ground state.

THREE CENTRES OF GRAVITY, THREE ANSWERS.
  * the POINT CLOUD  T = {zeta^t}:   centre  e_1(T)/k.   NEVER zero for fold-injective T
                                     (Lam-Leung, safety(1), NS1003 §38(c)); its Galois-mean
                                     squared distance from the origin is exactly 1/k (§32(a)).
  * the SIGNED WAVE  Phi(phi) = prod_t sin((phi-theta_t)/2):   centre  int Phi = 2pi hatPhi(0),
                                     which is e_{k/2} up to a unit (§48).  ITS VANISHING IS THE
                                     CORE PROBLEM.  Observed zero for 0 of 3280 even-k sets at n=16.
  * the LOG-LANDSCAPE  U(phi) = log|P(e^{i phi})| = sum_t log|2 sin((phi-theta_t)/2)|:
                                     (1/2pi) int U = 0 EXACTLY, for every T (Jensen: monic, all
                                     roots on the circle, Mahler measure 1).  The one balance law
                                     that always holds -- and it is the wrong quantity.

THE LANDSCAPE IS HILLY, NOT FLAT.  |P(e^{i phi})| has k wells (at T) and k hills; the hump
areas of the coset are all equal ((max-min)/mean = 0), those of a fold-injective set are wildly
unequal (~3.9).  The Fourier spectrum of Phi is BELL-SHAPED on average -- mean|e_j|^2 = R_j - R'_j
tracks binom(k,j) -- so a lacuna would be a hole in the MIDDLE of the bell, where the energy is
largest.  "Lacunary" is literally the core problem: the coset is the pure tone sin(k phi/2).

MOMENTS.  p_r = sum_t zeta^{rt} = hat(mu_T)(r), the r-th Fourier coefficient of the point measure.
Odd r: Galois conjugates of p_1.  Even r: FOLDS -- p_2 = e_1(2T) (the fold is the second moment),
and ||p_r||^2 = the antipodal imbalance of the multiset rT (NS1003 §34(f)).  Parseval over
r in Z/n: sum_r |p_r|^2 = n k.

ENERGIES.  ||x||^2 := mean_c |sigma_c(x)|^2 = sum_i x_i^2 (§47).  ||e_j||^2 = R_j - R'_j =
(1/2) sum_v (N_j(v) - N_j(v+h))^2 = the ANTIPODAL IMBALANCE of the j-th mass distribution;
E - E' = ||e_1^2||^2 the additive energy (§40); and the TOTAL WAVE ENERGY

    W(T) = sum_j ||e_j||^2 = (1/2pi) int |P|^2 (Galois-averaged)
         = 2^k + sum_{l >= 2} 2^{k-2l} (D_l - D'_l),

D_l / D'_l = disjoint equal-sum / antipodal-sum pairs of l-subsets; the l = 1 term is EXACTLY zero
by fold-injectivity.  The coset has W = 2 (only e_0, e_k): lacunary = minimal wave energy.
Fold-injective sets stay near the generic 2^k: W_min(k) is reported below, together with its
minimisers (arithmetic progressions with one element flipped to its antipode).

NORMS.  Galois L^2 = euclidean on Z^h; the algebraic norm N(x) = prod_c sigma_c(x) is the
product of all views, |N(x)| >= 1 for x != 0 (AM-GM: ||x||^2 >= |N(x)|^{2/phi}); Mahler measure
M(P) = 1.

THE LATTICE.  Z[zeta_{2^m}] under the trace form has an ORTHOGONAL power basis
(Tr(zeta^i zeta^{-j}) = h [i=j]), so the canonical embedding is sqrt(h) Z^h -- CUBIC.  Over Qbar
there is no culprit lattice: the problem is that a specific integer vector D_j(T) in Z^h is
nonzero.  Over F_p the culprit is (C_p)'s relation lattice L = {v : sum v_i y_i = 0 mod p}, a
covolume-p sublattice of Z^128 whose geometry is the equidistribution of mu_256 in F_p.

THE GROUND STATE.  Electrostatic energy -sum_{s<t} log|zeta^s - zeta^t| is minimised (Fekete) by
configurations that ALL contain an antipodal pair (verified n=16, k=2,4,8): THE GROUND STATE IS
FORBIDDEN TO A HALF-SYSTEM.  Lacunarity (a pure tone) is a ground-state property; fold-injectivity
keeps T off the ground state.  Whether the EXCESS energy controls the middle coefficient is
measured below.

Scratch runs: scratchpad/cog.py, cog2.py, cog3.py.

This harness validates §49.  It proves nothing new about safety and does NOT prove the prize.
"""
import cmath
import itertools
import math
import random
from math import comb, log


# ------------------------------------------------------------- Z[zeta_N] = Z[z]/(z^h + 1)
def mul(a, b, h):
    r = [0] * h
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < h:
                        r[k] += x * y
                    else:
                        r[k - h] -= x * y
    return r


def mono(e, h, c=1):
    e %= 2 * h
    s = c
    if e >= h:
        e -= h
        s = -s
    r = [0] * h
    r[e] = s
    return r


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def erec(V, N):
    h = N // 2
    P = [[1] + [0] * (h - 1)]
    for t in V:
        z = mono(t, h)
        Q = [list(c) for c in P] + [[0] * h]
        for i, c in enumerate(P):
            Q[i + 1] = add(Q[i + 1], mul(c, z, h))
        P = Q
    return P


def nrm2(x):
    return sum(v * v for v in x)


def foldinj_all(N, minsize=1):
    h = N // 2
    for eps in itertools.product((None, 0, 1), repeat=h):
        V = [a + h * e for a, e in enumerate(eps) if e is not None]
        if len(V) >= minsize:
            yield V


def foldinj_k(N, k):
    h = N // 2
    for cs in itertools.combinations(range(h), k):
        for eps in itertools.product((0, 1), repeat=k):
            yield [c + h * e for c, e in zip(cs, eps)]


# --------------------------------------------------------------------------------- checks
def check_centres():
    N, h = 16, 8
    zero1 = zeromid = tot = even = 0
    for V in foldinj_all(N, 2):
        E = erec(V, N)
        k = len(V)
        tot += 1
        if all(v == 0 for v in E[1]):
            zero1 += 1
        if k % 2 == 0:
            even += 1
            if all(v == 0 for v in E[k // 2]):
                zeromid += 1
    print(f"(1) point cloud: e_1/k = 0 for {zero1} of {tot} fold-injective sets at n = 16 "
          f"(Lam-Leung: never)")
    print(f"    signed wave: int Phi ~ e_(k/2) = 0 for {zeromid} of {even} even-k sets "
          f"(= the core problem)")
    # Jensen, with a quadrature that respects the log singularities
    rng = random.Random(1)
    bad = tot = 0
    for N in (16, 32):
        for _ in range(12):
            V = sorted(rng.sample(range(N), rng.randint(2, 8)))
            M = 65536
            s = 0.0
            for m in range(M):
                phi = 2 * math.pi * (m + 0.5) / M
                s += sum(log(abs(cmath.exp(1j * phi) - cmath.exp(2j * math.pi * t / N))) for t in V)
            tot += 1
            if abs(s / M) > 2e-2:
                bad += 1
    print(f"    log-landscape: (1/2pi) int log|P| = 0 (Jensen, Mahler measure 1) : {tot} sets, "
          f"{bad} violations at tolerance 2e-2")
    assert zero1 == 0 and bad == 0
    return 0


def humps(V, N, S=1500):
    k = len(V)
    th = sorted(2 * math.pi * t / N for t in V)
    A = []
    for i in range(k):
        lo = th[i]
        hi = th[i + 1] if i + 1 < k else th[0] + 2 * math.pi
        acc = 0.0
        for s in range(S):
            phi = lo + (hi - lo) * (s + 0.5) / S
            p = 1.0
            for t in th:
                p *= math.sin((phi - t) / 2)
            acc += abs(p) * (hi - lo) / S
        A.append(acc)
    return A


def check_landscape(rng):
    A = humps([0, 4, 8, 12], 16)
    cv0 = (max(A) - min(A)) / (sum(A) / len(A))
    A = humps([0, 1, 2, 5], 16)
    cv1 = (max(A) - min(A)) / (sum(A) / len(A))
    print(f"(2) hump areas: coset (max-min)/mean = {cv0:.3f}; fold-injective {{0,1,2,5}} = {cv1:.3f} "
          f"-- the landscape is hilly, not flat")
    assert cv0 < 1e-6 and cv1 > 1
    N, h = 64, 32
    acc = [0.0] * 11
    cnt = 0
    for _ in range(150):
        cs = rng.sample(range(h), 10)
        V = [c + h * rng.randint(0, 1) for c in cs]
        E = erec(V, N)
        for j in range(11):
            acc[j] += nrm2(E[j])
        cnt += 1
    print("    spectrum, random fold-injective 10-sets at n = 64 (Galois energy of e_j vs binom):")
    print("      j      : " + " ".join(f"{j:>6d}" for j in range(11)))
    print("      energy : " + " ".join(f"{acc[j] / cnt:>6.1f}" for j in range(11)))
    print("      binom  : " + " ".join(f"{comb(10, j):>6d}" for j in range(11)))
    peak = max(range(11), key=lambda j: acc[j])
    assert peak == 5, "the spectrum should peak in the middle"
    return 0


def check_moments(rng):
    bad = tot = 0
    for N in (16, 32):
        h = N // 2
        for _ in range(40):
            V = sorted(rng.sample(range(N), rng.randint(2, 7)))
            k = len(V)
            E = erec(V, N)
            # p_2 = e_1(2T) = e_1^2 - 2 e_2
            p2 = [0] * h
            for t in V:
                p2 = add(p2, mono(2 * t, h))
            tot += 1
            if [a - 2 * b for a, b in zip(mul(E[1], E[1], h), E[2])] != p2:
                bad += 1
            # ||p_r||^2 = antipodal imbalance of rT ; Parseval sum_r |p_r|^2 = N k
            s = 0.0
            for r in range(N):
                s += abs(sum(cmath.exp(2j * math.pi * r * t / N) for t in V)) ** 2
            if abs(s - N * k) > 1e-6:
                bad += 1
            for r in (1, 2, 3, 4, 6):
                m = [0] * N
                for t in V:
                    m[(r * t) % N] += 1
                imb = sum((m[v] - m[(v + h) % N]) ** 2 for v in range(N)) // 2
                pr = [0] * h
                for t in V:
                    pr = add(pr, mono(r * t, h))
                if nrm2(pr) != imb:
                    bad += 1
    print(f"(3) moments: p_2 = e_1(2T) = e_1^2 - 2e_2 (the fold is the second moment); "
          f"||p_r||^2 = antipodal imbalance of rT; sum_r |p_r|^2 = n k : {tot} sets, {bad} failures")
    return bad


def check_wave_energy():
    """W(T) = sum_j ||e_j||^2 = 2^k + sum_{l>=2} 2^{k-2l}(D_l - D'_l); the coset has W = 2;
    W_min(k) over fold-injective sets, and its minimisers."""
    bad = 0
    # the identity, on random sets (fold-injective or not: the l = 1 term is then present)
    rng = random.Random(3)
    for N in (16, 32):
        h = N // 2
        for _ in range(20):
            V = sorted(rng.sample(range(N), rng.randint(2, 7)))
            k = len(V)
            E = erec(V, N)
            W = sum(nrm2(E[j]) for j in range(k + 1))
            rhs = 2 ** k
            for l in range(1, k // 2 + 1):
                D = Dp = 0
                for A in itertools.combinations(V, l):
                    rest = [t for t in V if t not in A]
                    for B in itertools.combinations(rest, l):
                        d = (sum(A) - sum(B)) % N
                        if d == 0:
                            D += 1
                        elif d == h:
                            Dp += 1
                rhs += 2 ** (k - 2 * l) * (D - Dp)
            if W != rhs:
                bad += 1
    print(f"(4) W(T) = 2^k + sum_l 2^(k-2l)(D_l - D'_l) : {bad} failures;  coset {{0,4,8,12}} has W = "
          f"{sum(nrm2(x) for x in erec([0, 4, 8, 12], 16))}")
    print(f"    {'n':>3} {'k':>2} {'W_min':>6} {'2^k':>5} {'minimiser':>30}")
    for N, ks in ((16, (2, 3, 4, 5, 6, 7, 8)), (32, (4, 5, 6))):
        for k in ks:
            best = None
            for V in foldinj_k(N, k):
                E = erec(V, N)
                W = sum(nrm2(E[j]) for j in range(k + 1))
                if best is None or W < best[0]:
                    best = (W, V)
            print(f"    {N:>3} {k:>2} {best[0]:>6} {2 ** k:>5} {str(best[1]):>30}")
            assert best[0] > 2, "a fold-injective set is never lacunary-minimal"
    return bad


def check_lattice():
    bad = 0
    for m in (3, 4, 5, 6, 7):
        N = 1 << m
        h = N // 2
        for i in range(h):
            for j in range(h):
                x = mono(i - j, h)
                if h * x[0] != (h if i == j else 0):
                    bad += 1
    print(f"(5) Tr(zeta^i zeta^-j) = h [i=j], m = 3..7 : {bad} failures -> the power basis is "
          f"orthogonal, Z[zeta_(2^m)] = sqrt(h) Z^h is CUBIC")
    return bad


def check_ground_state(rng):
    def elec(V, N):
        return -sum(log(abs(cmath.exp(2j * math.pi * s / N) - cmath.exp(2j * math.pi * t / N)))
                    for s, t in itertools.combinations(V, 2))
    N = 16
    print("(6) the electrostatic ground state (Fekete) on mu_16:")
    for k in (2, 4, 6, 8):
        allmin = min(elec(V, N) for V in itertools.combinations(range(N), k))
        argmin = [V for V in itertools.combinations(range(N), k) if abs(elec(V, N) - allmin) < 1e-9]
        forbidden = all(any((a - b) % N == N // 2 for a in V for b in V) for V in argmin)
        fimin = min(elec(V, N) for V in foldinj_k(N, k))
        print(f"    k={k}: every global minimiser contains an antipodal pair: {forbidden}; "
              f"excess energy of the best half-system: {fimin - allmin:.4f}")
        assert forbidden
    N, h, k = 32, 16, 8
    pts = []
    for _ in range(800):
        cs = rng.sample(range(h), k)
        V = [c + h * rng.randint(0, 1) for c in cs]
        pts.append((elec(V, N), nrm2(erec(V, N)[k // 2]) / comb(k, k // 2)))
    pts.sort()
    q = len(pts) // 4
    lo = sum(p[1] for p in pts[:q]) / q
    hi = sum(p[1] for p in pts[-q:]) / q
    print(f"    does excess energy control the middle coefficient?  n=32, k=8: normalised "
          f"||e_4||^2/binom(8,4) -- lowest-energy quartile {lo:.3f}, highest {hi:.3f}, "
          f"overall min {min(p[1] for p in pts):.3f}")
    return 0


def main():
    rng = random.Random(20260907)
    bad = 0
    bad += check_centres()
    bad += check_landscape(rng)
    bad += check_moments(rng)
    bad += check_wave_energy()
    bad += check_lattice()
    bad += check_ground_state(rng)
    assert bad == 0, f"{bad} failures"
    print("\nPASS — NS1003 §49.  Three centres of gravity: the log-landscape is exactly balanced for\n"
          "every T (Jensen) and is the wrong quantity; the point cloud is never balanced (Lam-Leung);\n"
          "the signed wave's balance IS the core problem.  The landscape is hilly, the spectrum is a\n"
          "bell, a lacuna would be a hole in its middle.  Moments are the Fourier coefficients of the\n"
          "point measure and the fold is the second moment.  The ring lattice is cubic -- no hidden\n"
          "geometry over Qbar; the only culprit lattice is (C_p)'s covolume-p relation lattice.  The\n"
          "electrostatic ground state is forbidden to every half-system.  The prize is not proved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
