#!/usr/bin/env python3
"""Class 2 and the rank-2 probe (extends first_class_d4_gauss.py; results in
notes/first_class_theorem.md SS "Extensions").

CLASS 2 — J=(0,0,2) vs J'=(2,2,2) (the only other non-paired class over
j in {0,2} at d=4):  S/(p-1)^5 = Sum_t T0^2 T2 conj(T2)^3, and the exact
T0^2 = g^2 psi(-1/2t) - 2 eta(t) g psi(-1/4t) + 1 reduces it to three
signed sixth-moment sums R_w = Sum_t w(t) T2 conj(T2)^3.  Each is
p * (mixed character sum on the FIXED 3-dim quadric {a^2 = b^2+c^2+d^2})
+ Kloosterman corrections; constant-weight subvarieties (a=+-b, c=+-id)
carry nonconstant psi-phases, so generic Deligne scale O(p^{3/2}) applies
=> |R_w| <= C p^{5/2} => |S| <= C' p^6 (p-1)^{5/2}.
MEASURED: |R_w|/p^{5/2} <= 2.9 (mostly <= 1.9); S reconstruction exact
(1e-13); class constant C <= 0.37 at p in {29,...,449}.

RANK-2 PROBE — J=(0,1,1) vs J'=(0,0,2) (one rank-2 kernel pair T1^2):
T0 conj(T0)^2 expansion (6 explicit terms) reduces S to sums
Sum_t w(t) T1^2 conj(T2).  The dominant term needs <= C p^2 and MEASURES
<= 0.19 p^2, DECREASING in p; all others <= 0.4 p^{5/2}; reconstruction
exact; class constant C <= 0.21.  The rank obstruction is thus SOFTER than
feared: the reduced moment sums of rank-2 kernels also sit at generic
Deligne scale — what remains per class is the finite classification of
constant-weight subvarieties, not new cancellation phenomena.

CONSEQUENCE (recorded in the note): at FIXED twist order d, "(V) at k=3"
is plausibly a THEOREM-SCHEMA — every class reduces to finitely many
fixed-dimension mixed character sums at generic Deligne scale; the
genuinely open content is UNIFORMITY in d (the prize shape d ~ sqrt(p)).

Run: the two inline blocks in commit history; this file re-runs both.
"""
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


def run(p):
    n, g = p - 1, primitive_root(p)
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(n):
        ind[x] = k
        x = x * g % p
    a = np.arange(1, p)
    eta_a = np.where(ind[a] % 2 == 0, 1.0, -1.0)
    rho_a = np.exp(2j * np.pi * ind[a] / 4)
    psi_a = np.exp(2j * np.pi * a / p)
    g_eta = (eta_a * psi_a).sum()
    E2 = np.exp(2j * np.pi * np.outer(np.arange(p), (a * a) % p) / p)
    T0, T1, T2 = E2 @ psi_a, E2 @ (rho_a * psi_a), E2 @ (eta_a * psi_a)
    tv = np.arange(1, p)
    invt = np.array([pow(int(t), -1, p) for t in tv])
    inv2, inv4 = pow(2, -1, p), pow(4, -1, p)
    eta_t = np.array([1.0 if ind[t] % 2 == 0 else -1.0 for t in tv])

    # class 2
    X = T2 * T2.conj() ** 3
    w1 = np.exp(2j * np.pi * ((-inv2 * invt) % p) / p)
    w2 = eta_t * np.exp(2j * np.pi * ((-inv4 * invt) % p) / p)
    R1, R2, R3 = (w1 * X[1:]).sum(), (w2 * X[1:]).sum(), X[1:].sum()
    S = n ** 5 * (T0[1:] ** 2 * X[1:]).sum()
    S_rec = n ** 5 * (g_eta ** 2 * R1 - 2 * g_eta * R2 + R3)
    print(f"p={p:4d} class2: |R|/p^2.5 = {abs(R1)/p**2.5:.3f} "
          f"{abs(R2)/p**2.5:.3f} {abs(R3)/p**2.5:.3f}  rec "
          f"{abs(S - S_rec)/abs(S):.1e}  C={abs(S)/(p**6*n**2.5):.4f}")

    # rank-2 probe
    Y = T1 ** 2 * T2.conj()
    wm = eta_t * np.exp(2j * np.pi * ((inv4 * invt) % p) / p)
    wg = eta_t * np.exp(2j * np.pi * ((-inv4 * invt) % p) / p)
    wgg = np.exp(2j * np.pi * ((inv2 * invt) % p) / p)
    Rm, Ro = (wm * Y[1:]).sum(), Y[1:].sum()
    Rg, Rgg = (wg * Y[1:]).sum(), (wgg * Y[1:]).sum()
    S = n ** 5 * (T0[1:] * T0[1:].conj() ** 2 * Y[1:]).sum()
    S_rec = n ** 5 * (p * g_eta.conjugate() * Rm - 2 * p * Ro + g_eta * Rg
                      - g_eta.conjugate() ** 2 * Rgg
                      + 2 * g_eta.conjugate() * Rm - Ro)
    print(f"          rank2: |Rmain|/p^2 = {abs(Rm)/p**2:.3f}  others/p^2.5 = "
          f"{abs(Ro)/p**2.5:.3f} {abs(Rg)/p**2.5:.3f} {abs(Rgg)/p**2.5:.3f}  "
          f"rec {abs(S - S_rec)/abs(S):.1e}  C={abs(S)/(p**6*n**2.5):.4f}")


if __name__ == "__main__":
    for p in (29, 53, 101, 229, 449):
        run(p)
