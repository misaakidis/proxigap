#!/usr/bin/env python3
"""Resolves ST.WEIL.CENTRAL.MEASURED's open item, and NOT in the expected direction.

That claim records as unresolved: "raw crystal-atom indicators and the quadratic-
residue gas vector are NOT individual S-eigenvectors -- support-size separation
holds (crystal -> support E, gas -> dense) but theta-eigenvector status needs
GAUSS-SUM LINEAR COMBINATIONS, unresolved."

RESULT.  No Gauss-sum combination is needed.  A coset/subgroup indicator is
ALREADY a Fourier eigenvector, and the condition is exactly self-duality:

    1_H is an Sh-eigenvector   <==>   |H|^2 = n   (i.e. H = H-perp)

with eigenvalue exactly 1.  Verified at n = 16, 64, 256 for every subgroup order,
with a clean iff: eigenvector at E = sqrt(n) and at no other E.  What the corpus
was missing was the SELF-DUALITY CONDITION, not a Gauss-sum combination -- and the
reason its crystal atoms failed the test is that the prize-shaped crystal does not
satisfy it (part 3).

TWO CORRECTIONS THIS FORCES, one to the corpus and one to a prediction of mine.

(a) THE EIGENVALUE IS 1, NOT zeta_8, and the quadratic-phase twist T.1_H is NOT an
    eigenvector at all.  So the metaplectic anomaly zeta_8 is NOT the multiplier of
    this theta-like vector: the anomaly lives in the GROUP RELATION (Sh.T)^3 = zeta_8.I,
    a statement about the metaplectic generators, while the self-dual coset sits in
    the EIGENVALUE-1 eigenspace of Sh.  Two different objects.  The suggestion that
    the measured anomaly "should be derivable as the theta multiplier" is withdrawn.

(b) TWO DIFFERENT "LAGRANGIAN" CONDITIONS ARE IN PLAY AND MUST NOT BE CONFLATED:
      symplectic isotropy in phase space (Z/n)^2 :  D * B = n
      Fourier self-duality of a configuration    :  E^2 = n,  H = H-perp
    FOLD.IS.SYMPLECTIC.REDUCTION's comb stabilizer L = <(B,0),(0,D)> is maximal
    isotropic for ANY D*B = n, and the prize's (D,B) = (2^13, 2^7) satisfies it.
    But the associated STATE is Fourier-self-dual only when D = B = sqrt(n) = 2^10.
    So the prize crystal is a SKEW Lagrangian -- isotropic but not balanced -- and is
    provably not a Fourier eigenvector.  The theta point of the family exists (v = 20
    is even, so sqrt(n) = 2^10 is an integer) but the prize instance is not it, off
    by a factor 2^3 in each coordinate.

So the theta reading of the crystal half-survives: the EXISTENCE condition is
confirmed and is exactly self-duality, and the MULTIPLIER half is refuted.
"""

import numpy as np

Z8 = np.exp(1j * np.pi / 4)


def unitary_dft(n):
    j = np.arange(n)
    return (np.exp(2j * np.pi / n) ** np.outer(j, j)) / np.sqrt(n)


def subgroup_indicator(n, E):
    """Indicator of the order-E subgroup of Z/n, in the exponent picture."""
    f = np.zeros(n, complex)
    f[:: n // E] = 1.0
    return f


def eigen_test(Sh, f):
    """Return (is_eigenvector, eigenvalue)."""
    g = Sh @ f
    nz = np.nonzero(f)[0]
    lam = g[nz[0]] / f[nz[0]]
    return np.allclose(g, lam * f), lam


def part1_iff(vs=(4, 6, 8)):
    print("1. 1_H IS AN Sh-EIGENVECTOR IFF |H|^2 = n   (clean iff, every subgroup order)")
    ok = True
    for v in vs:
        n = 2 ** v
        Sh = unitary_dft(n)
        rows = []
        for k in range(v + 1):
            E = 2 ** k
            iseig, lam = eigen_test(Sh, subgroup_indicator(n, E))
            ok &= (iseig == (E * E == n))
            if iseig:
                rows.append(f"E={E}(lam={lam.real:.0f})")
        print(f"   n={n:4d}  eigenvector exactly at: {', '.join(rows) or 'none'}"
              f"    predicted E=sqrt(n)={int(round(np.sqrt(n)))}")
    print(f"   iff holds at every tested order: {ok}\n")
    return ok


def part2_multiplier(vs=(4, 6, 8)):
    print("2. THE MULTIPLIER IS 1, NOT zeta_8, AND THE QUADRATIC TWIST IS NOT AN EIGENVECTOR")
    for v in vs:
        n = 2 ** v
        E = int(round(np.sqrt(n)))
        if E * E != n:
            continue
        Sh = unitary_dft(n)
        tau = np.exp(1j * np.pi / n)
        j = np.arange(n)
        T = np.diag(tau ** (j * j))
        H = subgroup_indicator(n, E)
        for name, vec in (("1_H", H), ("T.1_H", T @ H), ("conj(T).1_H", np.conj(T) @ H)):
            iseig, lam = eigen_test(Sh, vec)
            tag = ""
            if iseig:
                tag = f"   lam == 1: {np.allclose(lam,1)}   lam == zeta_8: {np.allclose(lam,Z8)}"
            print(f"   n={n:4d} E={E:3d}  {name:12s} eigenvector: {str(iseig):>5}{tag}")
    print()


def part3_prize():
    print("3. THE PRIZE INSTANCE IS A SKEW LAGRANGIAN: ISOTROPIC BUT NOT SELF-DUAL")
    v, D, B = 20, 2 ** 13, 2 ** 7
    n = 2 ** v
    print(f"   n = 2^{v} = {n}   (D,B) = ({D},{B})")
    print(f"   symplectic isotropy  D*B == n : {D*B == n}   <- FOLD.IS.SYMPLECTIC.REDUCTION")
    print(f"   Fourier self-duality D*D == n : {D*D == n}   (needs D = sqrt n = {2**(v//2)})")
    print(f"   so the theta point of the family is D = B = 2^{v//2}; the prize sits off it"
          f" by 2^{13 - v//2} per coordinate.")
    print("   => the prize crystal is provably NOT a Fourier eigenvector, which is why")
    print("      the corpus's crystal-atom indicators failed the S-eigenvector test.")


def part4_s_invariance(vs=(4, 6, 8)):
    """What distinguishes the balanced instance: its Lagrangian is S-invariant."""
    print("\n4. THE BALANCED INSTANCE IS THE UNIQUE S-INVARIANT LAGRANGIAN")
    print("   L = <(B,0),(0,D)> in (Z/n)^2 ;  S:(a,b) -> (-b,a), the symplectic 90-deg rotation")

    def lagr(n, B, D):
        return frozenset(((i * B) % n, (j * D) % n)
                         for i in range(n // B) for j in range(n // D))

    for v in vs:
        n = 2 ** v
        inv = []
        for k in range(v + 1):
            B, D = 2 ** k, n // 2 ** k
            L = lagr(n, B, D)
            assert D * B == n and len(L) == n          # isotropic for EVERY factorization
            if frozenset(((-b) % n, a) for (a, b) in L) == L:
                inv.append((B, D))
        print(f"   n={n:4d}: every factorization is Lagrangian (|L| = n);"
              f"  S-invariant only at {inv}")
    print("   => radial dynamics (the fold) fixes the crystal for ANY D*B = n;")
    print("      angular dynamics (S) fixes ONLY the balanced D = B = sqrt(n).")
    print("      The balanced instance is the unique SIMULTANEOUS fixed point of both,")
    print("      and that is why its state is Fourier-self-dual: the Lagrangian is.")


if __name__ == "__main__":
    part1_iff()
    part2_multiplier()
    part3_prize()
    part4_s_invariance()
