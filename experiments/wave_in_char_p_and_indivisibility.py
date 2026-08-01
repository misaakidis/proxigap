#!/usr/bin/env python3
"""Two questions, both decidable, both answered here.

Q1  Working WITHOUT squares of probabilities, does the mod-p circle give a wave?
Q2  Where does Barandes indivisibility (arXiv:2302.10778) actually live in this
    model -- in the fold, or in the metaplectic layer?

ANSWER TO Q1: yes, and precisely half of one.  In char p you get the INTERFERENCE
half of wave behaviour, exactly and with no squaring anywhere, and you provably
cannot get the INTENSITY half.

  present in char p (part A):
    * superposition                      F_p-linearity
    * EXACT destructive interference     Sum_{x in mu_n} x^r = 0 for every
                                         r not divisible by n -- exactly 0, not
                                         small; and every proper subgroup's power
                                         sums vanish (the dark band)
    * phase and frequency                chi_r(x) = x^r, with v_2(r) the radial depth
    * an uncertainty principle, SHARP    |supp f| * |supp f-hat| >= n, attained
                                         exactly by every subgroup indicator

  absent in char p, structurally:
    * intensity / probability            needs |.|^2, hence an ORDERED field; F_p
                                         has no order
    * amplitude comparison               cannot say one amplitude is larger
    * propagation speed / wave equation  needs a derivative

So the mod-p circle is a wave as an INTERFERENCE PATTERN, not as an intensity
distribution.  This retroactively explains the corpus's B3 kill ("the band reads
AMPLITUDES c-hat(chi), not intensities |c-hat|^2"): that was not a defect, it was
char p asserting itself -- there is nothing to square into.  It also says what the
analysis quarantine really tracks: the boundary between the amplitude-only layer
(char p, combinatorial, interference) and the intensity layer (C, norms,
probability).

ANSWER TO Q2: NOT in the fold.  In the metaplectic layer, and exactly at (ST)^3.

  part B.  Barandes's dictionary Gamma_ij = |Theta_ij|^2 fits the fold EXACTLY, in
  the retrodictive direction:  Theta = T^t/sqrt2 (the normalized PULLBACK) and
  Gamma = T^t/2 (uniform over the 2 preimages).  Descent is Gamma = T, determin-
  istic 0/1.  Both directions are genuine column-stochastic matrices and both
  compose, so the fold tower is DIVISIBLE -- i.e. CLASSICAL by his criterion.  The
  fold cannot generate interference because its amplitude matrix carries no phases.

  part C.  For A = Sh.T (Sh the unitary DFT, T the Weil quadratic phase):
      Gamma(1<-0) = |A|^2   = J/n   the UNIFORM matrix, rank 1
      Gamma(3<-0) = |A^3|^2 = I     because (Sh.T)^3 = zeta_8 * I
  Any intermediate Gt would need Gt . Gamma(1<-0) = Gamma(3<-0), but
      rank(Gt . Gamma(1<-0)) <= rank(Gamma(1<-0)) = 1  <  n = rank(I),
  so NO intermediate matrix exists at all -- stochastic, signed, or otherwise.
  That is a rank obstruction, stronger than the usual negativity one, and the LP
  below confirms infeasibility independently at n = 8, 16, 32.

  So indivisibility bites exactly where the SL_2 relation closes up, i.e. exactly
  where the Weil index lives: the probability picture forgets EVERYTHING in one
  step (uniform mixing) while the amplitude picture returns to the identity after
  three.  Indivisibility, the zeta_8 anomaly, and "interference is not a Markov
  chain" are one phenomenon.
"""

import numpy as np
from scipy.optimize import linprog


def char_p_circle(n=8, p=17, trials=4000, seed=0):
    """Part A: interference and uncertainty in F_p, with no squaring."""
    print("A. CHAR-p CIRCLE -- interference and uncertainty, no |.|^2 anywhere")
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, k, p) != 1 for k in range(1, n)))
    mu = [pow(g, j, p) for j in range(n)]
    print(f"   F_{p},  mu_{n} = <{g}> = {mu}")

    psum = [sum(pow(x, r, p) for x in mu) % p for r in range(2 * n + 1)]
    exact = all(psum[r] == 0 for r in range(1, 2 * n + 1) if r % n)
    print(f"   Sum x^r over mu_n, r=0..{2*n}: {psum}")
    print(f"     vanishes for every r not divisible by n: {exact}   (EXACT)")
    for d in (2, 4):
        cos = [pow(g, j, p) for j in range(0, n, n // d)]
        s = [sum(pow(x, r, p) for x in cos) % p for r in range(1, d)]
        print(f"     order-{d} subgroup, power sums r=1..{d-1}: {s}  all zero: "
              f"{all(t == 0 for t in s)}")

    def dft(f):
        return [sum(f[j] * mu[(j * k) % n] for j in range(n)) % p for k in range(n)]

    rng = np.random.default_rng(seed)
    worst = None
    for _ in range(trials):
        f = [int(x) for x in rng.integers(0, p, n)]
        if not any(f):
            continue
        prod = sum(1 for x in f if x) * sum(1 for x in dft(f) if x)
        worst = prod if worst is None else min(worst, prod)
    print(f"   min over {trials} random f of |supp f|*|supp f^| = {worst}  >= n: {worst >= n}")
    print("   sharpness -- subgroup indicators attain the bound exactly:")
    for d in (1, 2, 4, 8):
        f = [0] * n
        for j in range(0, n, n // d):
            f[j] = 1
        sf, sh = sum(1 for x in f if x), sum(1 for x in dft(f) if x)
        print(f"     order {d}: {sf} * {sh} = {sf*sh}   attains n: {sf*sh == n}")


def fold_is_divisible(v=4):
    """Part B: the fold as a Barandes process. Column-stochastic convention."""
    print("\nB. THE FOLD IS A DIVISIBLE (CLASSICAL) STOCHASTIC PROCESS")
    N, M = 2 ** v, 2 ** (v - 1)
    T = np.zeros((M, N))
    for j in range(N):
        T[j % M, j] = 1.0                       # squaring on exponents: j -> j mod M
    down, up = T, T.T / 2.0
    theta_up = T.T / np.sqrt(2)
    print(f"   DOWN  Gamma = T      col sums {np.unique(down.sum(0))}   0/1: "
          f"{set(np.unique(down)) <= {0.0, 1.0}}  (deterministic descent)")
    print(f"   UP    Gamma = T^t/2  col sums {np.unique(up.sum(0))}  (uniform retrodiction)")
    print(f"   |Theta|^2 = Gamma_up with Theta = T^t/sqrt2 (normalized pullback): "
          f"{np.allclose(np.abs(theta_up) ** 2, up)}")
    print("   both are stochastic and both compose => DIVISIBLE => classical.")


def divisible(G1, G2):
    """LP feasibility: exists column-stochastic Gt >= 0 with Gt @ G1 == G2 ?"""
    m = G1.shape[0]
    Aeq, beq = [], []
    for r in range(m):
        for c in range(G1.shape[1]):
            row = np.zeros(m * m)
            row[r * m:(r + 1) * m] = G1[:, c]
            Aeq.append(row)
            beq.append(G2[r, c])
    for c in range(m):
        row = np.zeros(m * m)
        row[c::m] = 1.0
        Aeq.append(row)
        beq.append(1.0)
    return linprog(np.zeros(m * m), A_eq=np.array(Aeq), b_eq=np.array(beq),
                   bounds=[(0, None)] * (m * m), method="highs").success


def metaplectic_is_indivisible(vs=(3, 4, 5)):
    """Part C: indivisibility of A = Sh.T, by rank obstruction and by LP."""
    print("\nC. THE METAPLECTIC LAYER IS INDIVISIBLE, AND THE OBSTRUCTION IS RANK")
    for v in vs:
        n = 2 ** v
        tau = np.exp(1j * np.pi / n)
        z = tau ** 2
        j = np.arange(n)
        A = (z ** np.outer(j, j)) / np.sqrt(n) @ np.diag(tau ** (j * j))
        G = {t: np.abs(np.linalg.matrix_power(A, t)) ** 2 for t in (1, 2, 3)}
        uniform = np.allclose(G[1], np.ones((n, n)) / n)
        is_id = np.allclose(G[3], np.eye(n), atol=1e-6)
        print(f"   n={n:3d}  all |A^t|^2 stochastic: "
              f"{all(np.allclose(G[t].sum(0), 1) for t in G)}")
        print(f"          Gamma(1<-0) = J/n (uniform, rank 1): {uniform}"
              f"    Gamma(3<-0) = I: {is_id}")
        print(f"          rank obstruction 1 < {n}: no intermediate matrix exists at all")
        print(f"          LP: exists stochastic Gt for t=2 ? {divisible(G[1], G[2])}"
              f"   for t=3 ? {divisible(G[1], G[3])}")


if __name__ == "__main__":
    char_p_circle()
    fold_is_divisible()
    metaplectic_is_indivisible()
