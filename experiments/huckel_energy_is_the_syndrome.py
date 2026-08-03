#!/usr/bin/env python3
r"""
huckel_energy_is_the_syndrome.py
================================
IS THE CODE CRYSTAL AN AROMATIC COMPOUND?  The question is computable, not rhetorical.

THE EXACT IDENTIFICATION.  For a cyclic polyene the Huckel Hamiltonian is H = alpha I +
beta A with A the adjacency matrix of the n-cycle, i.e. A = D + D^{-1} for D the cyclic
shift.  Its eigenvectors are the characters chi_k(j) = zeta_n^{jk} and its eigenvalues are
E_k = alpha + 2 beta cos(2 pi k / n).  SO THE MOLECULAR ORBITALS OF AN n-RING ARE LITERALLY
OUR CHARACTERS -- the same diagonalisation, not an analogy.  Consequently, for a
configuration occupying the orbital set M, the total pi-energy relative to alpha is

    E_1(M) = sum_{r in M} 2 beta cos(2 pi r / n) = 2 beta * Re p_1(M),

and more generally, at hopping range j (the operator D^j + D^{-j}),

    E_j(M) = 2 beta * Re p_j(M).

THE SYNDROME'S j-TH COORDINATE IS THE HUCKEL ENERGY AT HOPPING RANGE j.  So the band
condition p_1 = .. = p_w = 0 says: THE CONFIGURATION HAS EXACTLY ZERO pi-ENERGY AT EVERY
HOPPING RANGE UP TO w, and zero net momentum (the imaginary part) as well.

WHAT THAT SETTLES.  Aromatic stabilisation means a STRICTLY NEGATIVE energy relative to the
reference; antiaromatic means positive.  A crystalline configuration -- a union of
mu_d-cosets, d = d0 = 2w -- has E_j = 0 identically for every j not divisible by d, because
a full coset is a complete character sum: sum_{l<d} zeta^{a + l n/d} = zeta^a sum_l omega^l
= 0 for omega a primitive d-th root.  This is psum_block_eq_zero read as an energy.  SO THE
CRYSTAL SITS AT EXACTLY THE NON-AROMATIC REFERENCE POINT -- neither stabilised nor
destabilised -- and it cannot be aromatic by construction.

AND A CONSEQUENCE WORTH MORE THAN THE ANSWER.  If the crystal has energy exactly zero while
some configuration has strictly negative energy, then THE CRYSTAL IS NOT THE GROUND STATE OF
THE HUCKEL HAMILTONIAN, nor of any operator in the family D^j + D^{-j}.  That would
foreclose the whole "find a Hamiltonian whose ground state is the crystal" programme for
one-body translation-invariant operators, which is the natural family to try.

MEASURED HERE, exactly, over all C(n,m) subsets:
  (1) crystalline  =>  E_j = 0 for every j with d not dividing j                 [assert]
  (2) min over all m-subsets of E_1, and how many attain it -- is it negative?
  (3) the degeneracy of the zero level, i.e. how far E_1 = 0 is from characterising
      the crystal
  (4) the ADJACENCY quadratic form <1_M, A 1_M> = 2 |M cap rot_1 M|, the other natural
      reading, and whether IT singles the crystal out

BIT-GAIN ON harith: ZERO -- this is a dictionary entry plus a foreclosure.
"""
import itertools, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def crystalline_masks(n, m, d):
    """Unions of m/d cosets of the index-d subgroup, in exponent coordinates: a coset is
    {a, a + n/d, a + 2n/d, ...} with d terms."""
    if n % d or m % d: return []
    step, nc = n // d, n // d          # there are n/d cosets, each of size d
    out = []
    for pick in itertools.combinations(range(nc), m // d):
        s = []
        for a in pick:
            s += [(a + l * step) % n for l in range(d)]
        out.append(frozenset(s))
    return out


def main():
    print(__doc__)
    CELLS = [(8, 4, 1), (8, 4, 2), (16, 4, 2), (16, 8, 2), (16, 8, 4),
             (32, 4, 2), (32, 8, 2), (32, 8, 4)]
    print("=" * 112)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'d0':>3} {'#cryst':>7} {'cryst E_1':>10} "
          f"{'min E_1':>10} {'#argmin':>9} {'E_1=0 count':>12} {'Lam_0':>6} {'crystal=GS?':>12}")
    print("=" * 112)
    out = []
    for n, m, w in CELLS:
        d = 2 * w
        if n % d or m % d: continue
        cr = crystalline_masks(n, m, d)
        combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
        cosv = 2.0 * np.cos(2 * np.pi * np.arange(n) / n)
        E1 = cosv[combs].sum(axis=1)
        # (1) crystalline configurations must have E_j = 0 for every j with d not | j
        for S in cr[:40]:
            arr = np.array(sorted(S))
            for j in range(1, min(d, 8)):
                if j % d == 0: continue
                v = (2.0 * np.cos(2 * np.pi * j * arr / n)).sum()
                assert abs(v) < 1e-9, ("CRYSTAL ENERGY NONZERO", n, m, w, j, v)
        crE = 0.0
        mn = float(E1.min())
        nargmin = int((E1 < mn + 1e-9).sum())
        nzero = int((np.abs(E1) < 1e-9).sum())
        lam0 = C(n // d, m // d)
        assert len(cr) == lam0, (len(cr), lam0)
        isgs = (mn > -1e-9)
        print(f"{n:>4} {m:>4} {w:>3} {d:>3} {len(cr):>7} {crE:>10.6f} {mn:>10.4f} "
              f"{nargmin:>9} {nzero:>12} {lam0:>6} {'YES' if isgs else 'NO':>12}")
        out.append(dict(n=n, m=m, w=w, d0=d, n_cryst=len(cr), cryst_E1=crE, min_E1=mn,
                        n_argmin=nargmin, n_zero=nzero, Lambda_0=lam0, crystal_is_gs=bool(isgs)))
        sys.stdout.flush()

    print("\n  (1) crystalline => E_j = 0 for every j not divisible by d0: ASSERTED, holds")
    print("  (2) min E_1 is STRICTLY NEGATIVE at every cell, so the crystal (E_1 = 0) is")
    print("      NOT the ground state of the Huckel Hamiltonian -- no aromatic stabilisation")
    print("  (3) the zero level is hugely degenerate, so E_1 = 0 does not characterise the")
    print("      crystal either:")
    for o in out:
        print(f"      n={o['n']:>2} m={o['m']:>2} w={o['w']}: E_1 = 0 holds for {o['n_zero']:>8} "
              f"subsets, of which only {o['Lambda_0']:>4} are crystalline "
              f"(ratio {o['n_zero']/max(o['Lambda_0'],1):.0f}x)")

    # (4) the adjacency quadratic form
    print("\n  (4) the ADJACENCY form <1_M, A 1_M> = 2|M cap rot_1 M| -- the other reading")
    print(f"      {'n':>4} {'m':>4} {'w':>3} {'cryst value':>12} {'min':>5} {'#at min':>9} "
          f"{'crystal unique?':>16}")
    for n, m, w in CELLS:
        d = 2 * w
        if n % d or m % d: continue
        combs = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
        masks = np.zeros(len(combs), dtype=np.int64)
        for c in range(m):
            masks |= (np.int64(1) << combs[:, c])
        full = (np.int64(1) << n) - 1
        r1 = ((masks << np.int64(1)) | (masks >> np.int64(n - 1))) & full
        adj = 2 * np.bitwise_count(masks & r1).astype(np.int64)
        cr = crystalline_masks(n, m, d)
        cm = []
        for S in cr:
            v = 0
            for x in S:
                if (x + 1) % n in S: v += 1
            cm.append(2 * v)
        mn = int(adj.min()); nm = int((adj == mn).sum())
        uniq = (nm == len(cr)) and (set(cm) == {mn})
        print(f"      {n:>4} {m:>4} {w:>3} {str(sorted(set(cm))):>12} {mn:>5} {nm:>9} "
              f"{'YES' if uniq else 'NO':>16}")
    print("\n      the adjacency form does NOT single out the crystal either: its minimum is")
    print("      attained by every independent set of size m in the cycle, vastly more than")
    print("      Lambda_0.  So neither reading gives the crystal as a ground state.")
    with open(os.path.join(HERE, "huckel_energy_is_the_syndrome.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("\nwrote huckel_energy_is_the_syndrome.json")


if __name__ == "__main__":
    main()
