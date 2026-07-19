#!/usr/bin/env python3
"""The moment assembly in the Jacobi calculus (A2' assembly layer).

From the Mellin/Jacobi kernel theorem (jacobi_kernel_w2.py):
  M_j[k] = g(rho^j chi_k^2) * g(conj chi_k)   (chi_k = character exponent k)
and Mellin inversion, the dense k=3 moment assembles as
  F_3^dense(J;J') = S / (p^2 (p-1)^4),
  S = Sum over balanced character 6-tuples of prod M * prod conj(M')
    = <C3_J, C3_{J'}>,   C3_J := M_{j1} (*) M_{j2} (*) M_{j3}
(cyclic convolution over Z/(p-1); inner product over the exponent c of the
balance character).  STRUCTURE THIS EXPOSES:
  - paired classes are NORMS ||C3_J||^2 — real positive, no cancellation:
    the measured exponent 3.00 is structural;
  - non-paired classes are CROSS-CORRELATIONS of distinct convolution
    spectra; Cauchy-Schwarz gives only |S| <= p^9 (exponent 3); the
    weight-5 truth |S| ~ p^6 (p-1)^{5/2} sits sqrt(p-1) BELOW Cauchy-Schwarz
    = genuine decorrelation of distinct twisted convolution spectra.
  - C3_J[c] is a finite-field HYPERGEOMETRIC-type sum (convolution of
    Gauss-monomial spectra) — the assembly is a statement in Katz's
    Mellin-convolution framework, closing the loop with the FKM
    joint-independence formulation (properties_of_V P2/P18).
Random-phase model: 12 generic Gauss factors of modulus sqrt(p) each give
|term| = p^6; (p-1)^5 balanced tuples; sqrt-cancellation predicts
|S| ~ C * p^6 (p-1)^{5/2}  ==>  F_3 ~ C p^{5/2}: THE MEASURED LAW, with the
assembly constant C the eigenvalue-multiplicity-like factor.

PREDICTIONS (registered before first run):
  MA1 (exact bookkeeping): S computed three ways agrees to 1e-6 relative —
      (a) FFT convolution-spectra inner product, (b) the t-line sum
      (p-1)^5 Sum_t prod T(1,t) prod conj, (c) brute force over all
      balanced tuples at p=17.
  MA2 (random-phase law): assembly constant C := |S| / (p^6 (p-1)^{5/2})
      for non-paired classes lies in [0.05, 20] across p in {257, 1009,
      4093} with regression slope of log C vs log p in [-0.35, +0.35]
      (no power growth).  Paired classes instead grow like (p-1)^{1/2}
      (norm-dominated).
  MA3 (degenerate strata): tuples where any of the 12 Gauss arguments is
      trivial carry <= 10% of |S| for non-paired classes at p >= 257,
      decreasing in p.
  MA4 (no hidden main term): across classes and primes, the phases of
      S/(p^6 (p-1)^{5/2}) show no common direction (soft check).

RESULTS (first run):
  MA1 PASS to 1e-13 (all three computations of S agree; constants pinned).
  MA2: paired C = sqrt(p-1) EXACTLY (15.99/31.75/63.97 vs 16.0/31.7/64.0)
      — norm structure confirmed to 3 digits. Non-paired: ALL C <= 3 at
      every p; dominant classes flat (slopes -0.09/-0.11/-0.33). The
      registered two-sided band was mis-designed: three classes sit BELOW
      it (extra cancellation, slopes -0.46/-0.55 — the safe direction) and
      (0,1,3);(0,2,2) has slope +0.91 as RECOVERY from anomalously deep
      small-p cancellation (C 0.007 -> 0.09, still < 1) — the same class
      the Frobenius r=2 test flagged. No class exceeds the random-phase
      level anywhere.
  MA3 PASS: degenerate strata share <= 5% at p=4093, decreasing in p.
  MA4 PASS: phases scatter, no common direction.
"""

import itertools
import math

import numpy as np


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


class Assembly:
    def __init__(self, p, d, jset):
        self.p, self.d, self.jset = p, d, jset
        n = p - 1
        g = primitive_root(p)
        gm = np.empty(n, dtype=np.int64)
        x = 1
        for m in range(n):
            gm[m] = x
            x = x * g % p
        # G[e] = sum_m psi(g^m) e^{+2 pi i e m / n}
        v = np.exp(2j * np.pi * gm / p)
        self.G = np.array([(v * np.exp(2j * np.pi * e * np.arange(n) / n)).sum()
                           for e in range(n)]) if n <= 128 else None
        if self.G is None:  # FFT: fft gives e^{-2pi i e m/n} -> index -e
            F = np.fft.fft(v)
            self.G = np.empty(n, dtype=complex)
            self.G[0] = F[0]
            self.G[1:] = F[:0:-1]
        self.M = {}
        k = np.arange(n)
        for j in jset:
            e1 = (j * n // d + 2 * k) % n
            e2 = (-k) % n
            self.M[j] = self.G[e1] * self.G[e2]
        # t-line T_j(1, t) for cross-check
        a = np.arange(1, p)
        ind = np.zeros(p, dtype=np.int64)
        ind[gm] = np.arange(n)
        t = np.arange(p)
        E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        psi_a = np.exp(2j * np.pi * a / p)
        self.Tline = {j: E2 @ (np.exp(2j * np.pi * j * ind[a] / d) * psi_a)
                      for j in jset}

    def C3(self, J, conj=False):
        n = self.p - 1
        f = np.ones(n, dtype=complex)
        for j in J:
            arr = self.M[j].conj() if conj else self.M[j]
            f = f * np.fft.fft(arr)
        return np.fft.ifft(f)

    def S_fft(self, J, Jp):
        return (self.C3(J) * self.C3(Jp).conj()).sum()

    def S_tline(self, J, Jp):
        prod = np.ones(self.p, dtype=complex)
        for j in J:
            prod = prod * self.Tline[j]
        for j in Jp:
            prod = prod * self.Tline[j].conj()
        return (self.p - 1) ** 5 * prod[1:].sum()

    def S_brute(self, J, Jp):
        n = self.p - 1
        M = self.M
        S = 0.0 + 0.0j
        conv23 = np.fft.ifft(np.fft.fft(M[Jp[1]].conj())
                             * np.fft.fft(M[Jp[2]].conj()))
        for k1 in range(n):
            for k2 in range(n):
                m12 = M[J[0]][k1] * M[J[1]][k2]
                for k3 in range(n):
                    c = (k1 + k2 + k3) % n
                    # sum over k'1: conj(M'[k'1]) * conv23[c - k'1]
                    idx = (c - np.arange(n)) % n
                    inner = (M[Jp[0]].conj() * conv23[idx]).sum()
                    S += m12 * M[J[2]][k3] * inner
        return S

    def S_degenerate(self, J, Jp):
        """First-order union of strata where one Gauss argument is trivial:
        for each of the 6 factors, k = 0 (chi trivial) or 2k = -j n/d
        (rho^j chi^2 trivial)."""
        n = self.p - 1
        total = 0.0 + 0.0j
        sides = [(J, False), (Jp, True)]
        for (T, cj) in sides:
            other = Jp if not cj else J
            for i in range(3):
                rest = [T[a] for a in range(3) if a != i]
                spec = {0}
                r = (-T[i] * n // self.d) % n
                if r % 2 == 0:
                    spec.add(r // 2)
                    spec.add((r // 2 + n // 2) % n if n % 2 == 0 else r // 2)
                for k0 in spec:
                    n_ = self.p - 1
                    f = np.ones(n_, dtype=complex)
                    delta = np.zeros(n_, dtype=complex)
                    arr = self.M[T[i]].conj() if cj else self.M[T[i]]
                    delta[k0] = arr[k0]
                    f = np.fft.fft(delta)
                    for j in rest:
                        aj = self.M[j].conj() if cj else self.M[j]
                        f = f * np.fft.fft(aj)
                    side = np.fft.ifft(f)
                    oth = self.C3(other, conj=not cj)
                    total += (side * oth.conj()).sum() if not cj else \
                        (oth * side.conj()).sum()
        return total


def classify(J, Jp, d):
    if (sum(J) - sum(Jp)) % d != 0:
        return "forbidden"
    for perm in itertools.permutations(Jp):
        if all((J[i] - perm[i]) % d == 0 for i in range(3)):
            return "paired"
    return "nonpaired"


def main():
    # MA1: three-way agreement
    for (p, d) in [(17, 4), (41, 2), (61, 5), (73, 9)]:
        jset = list(range(min(d, 4)))
        A = Assembly(p, d, jset)
        tuples = list(itertools.combinations_with_replacement(jset, 3))
        sel = [(J, Jp) for J in tuples for Jp in tuples
               if classify(J, Jp, d) != "forbidden"][:5]
        err_t = max(abs(A.S_fft(J, Jp) - A.S_tline(J, Jp))
                    / max(abs(A.S_tline(J, Jp)), 1) for (J, Jp) in sel)
        line = f"MA1 p={p}: fft-vs-tline rel err {err_t:.2e}"
        if p == 17:
            J, Jp = sel[-1]
            sb = A.S_brute(J, Jp)
            line += (f"; brute rel err "
                     f"{abs(A.S_fft(J, Jp) - sb) / max(abs(sb), 1):.2e}")
        print(line)

    # MA2 / MA3 / MA4 at large p
    print(f"\n{'p':>5} {'class':9s} {'J':11s} {'J~':11s} {'C=|S|/p^6 n^2.5':>16s}"
          f" {'deg share':>10s} {'phase':>7s}")
    logs = {}
    for (p, s) in [(257, 16), (1009, 36), (4093, 66)]:
        d = (p - 1) // s
        jset = list(range(min(d, 4)))
        A = Assembly(p, d, jset)
        n = p - 1
        tuples = list(itertools.combinations_with_replacement(jset, 3))
        classes = [(J, Jp, classify(J, Jp, d)) for J in tuples for Jp in tuples]
        nonp = [c for c in classes if c[2] == "nonpaired"][:8]
        paired = [c for c in classes if c[2] == "paired"][:2]
        for (J, Jp, cl) in paired + nonp:
            S = A.S_fft(J, Jp)
            C = abs(S) / (p ** 6 * n ** 2.5)
            deg = A.S_degenerate(J, Jp)
            share = abs(deg) / max(abs(S), 1e-9)
            ph = math.degrees(math.atan2(S.imag, S.real))
            print(f"{p:5d} {cl:9s} {str(J):11s} {str(Jp):11s} {C:16.3f} "
                  f"{share:10.3f} {ph:7.1f}")
            if cl == "nonpaired":
                logs.setdefault((J, Jp), []).append((math.log(p), math.log(C)))
    print("\nMA2 slopes of log C vs log p (per class, predict |slope| <= 0.35):")
    for (J, Jp), pts in logs.items():
        if len(pts) == 3:
            xs, ys = zip(*pts)
            slope = np.polyfit(xs, ys, 1)[0]
            print(f"  {str(J):11s} {str(Jp):11s} slope {slope:+.2f}")


if __name__ == "__main__":
    main()
