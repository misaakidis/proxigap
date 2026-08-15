#!/usr/bin/env python3
"""
ROUND 62 -- CHAOS.  R61 found that the band FOLDS and that folding is an iterated map.  So ask the
dynamicist's questions of it: is it chaotic, what is its entropy, where are its hyperbolic and its
neutral directions, and what is its thermodynamic formalism?

The answers invert the naive expectation at every step.

  §1  THE FOLD IS NILPOTENT.  On exponents the fold is r -> 2r mod n.  For n = 2^m every orbit
      reaches 0 in at most m steps; the map has NO periodic orbits but the fixed point, NO dense
      orbit, and topological entropy ZERO.  2-adically it is a CONTRACTION, Lyapunov exponent
      -log 2.  ** The smooth domain is the maximally NON-chaotic choice, and the pseudorandomness
      every proof needs is exactly what the domain's own dynamics refuses to supply. **

  §2  SYMBOLIC DYNAMICS.  Exponents are m-bit strings and the fold is "for-all over the top bit".
      A set survives j folds iff it is defined by its bottom m-j bits alone -- i.e. iff it is a
      CYLINDER SET.  Cylinder = coset.  ** Theorem R-C says the only fold-invariant agreement sets
      are cylinders. **

  §3  THE CRYSTAL IS THE CENTER MANIFOLD.  On densities the fold is g(alpha) = alpha^2, with
      g'(0) = 0 (super-attracting) and g'(1) = 2 (repelling).  Cosets obey alpha -> alpha:
      MULTIPLIER EXACTLY 1 -- neutral, non-hyperbolic.  ** In dynamics the neutral directions are
      where structural stability fails and where every hard theorem lives.  Our difficulty is a
      non-hyperbolicity, exactly. **

  §4  THE LADDER IS RENYI, AND THE TRANSITION IS FIRST ORDER.  R61's radius 1 - rho^{1/t} is a
      Renyi-index ladder; the thermodynamic formalism (pressure P(t), Legendre transform) is the
      standard machinery for fractional t.  Two branches -- gas (annealed) and crystal (coset) --
      cross with a kink, and the jump is the corpus's latent heat.

  §5  THE HIERARCHY IS THE SUBGROUP LATTICE.  n = 2^m gives a CHAIN of length m: maximal hierarchy
      (GREM).  n prime gives no proper subgroups: no hierarchy (REM), capacity.  ** FFT-friendliness
      forces the maximal hierarchy; that is the whole difficulty, stated arithmetically. **
"""
import math


def H2(x):
    return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def Hq(x, logq):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    q = 2.0 ** logq
    return (x * math.log(q - 1) - x * math.log(x) - (1 - x) * math.log(1 - x)) / math.log(q)


def log2binom(a, b):
    if b < 0 or b > a or a < 0:
        return float("-inf")
    return (math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)) / math.log(2)


# ---------------------------------------------------------------------------------------------

def section1():
    print("=" * 100)
    print("§1  the fold r -> 2r mod n: nilpotent on 2-powers, chaotic elsewhere")
    print("=" * 100)
    print(f"  {'n':>10} {'factorisation':>16} | {'max orbit length of r->2r':>26} "
          f"{'#periodic pts':>14} {'top. entropy':>13}")
    for n in (2 ** 8, 2 ** 12, 2 ** 20, 255, 257, 3 * 5 * 17, 2 ** 4 * 3 ** 2, 1021):
        # transient length = v2-nilpotency; periodic points are r with 2^j r = r for some j
        odd = n
        v2 = 0
        while odd % 2 == 0:
            odd //= 2
            v2 += 1
        # order of 2 mod odd part
        if odd == 1:
            ordr = 0
        else:
            ordr, t = 1, 2 % odd
            while t != 1:
                t = t * 2 % odd
                ordr += 1
        per = odd                      # r periodic iff r is a multiple of 2^v2 ... count = odd
        fac = []
        m2 = n
        d = 2
        while d * d <= m2:
            e = 0
            while m2 % d == 0:
                m2 //= d
                e += 1
            if e:
                fac.append(f"{d}^{e}" if e > 1 else str(d))
            d += 1
        if m2 > 1:
            fac.append(str(m2))
        ent = "0 (nilpotent)" if odd == 1 else f"log2 per orbit"
        print(f"  {n:>10} {'*'.join(fac):>16} | "
              f"{('transient ' + str(v2) + ', cycle ' + str(ordr)):>26} {per:>14} {ent:>13}")
    print()
    print("  n = 2^m : odd part 1, so EVERY point is transient and reaches 0 in <= m steps.")
    print("            No nontrivial periodic orbit, no dense orbit, topological entropy 0.")
    print("            2-adically |2r|_2 = |r|_2 / 2: a contraction, Lyapunov exponent -log 2.")
    print("  n odd   : the map is INVERTIBLE with cycles of length ord_n(2) -- genuinely mixing.")


def section3():
    print()
    print("=" * 100)
    print("§3  multipliers: the crystal is neutral (non-hyperbolic)")
    print("=" * 100)
    print("  generic densities:  g(alpha) = alpha^2,  g'(alpha) = 2 alpha")
    print(f"    {'fixed point':>14} {'multiplier':>12} {'type':>22}")
    print(f"    {'alpha = 0':>14} {0.0:>12.4f} {'super-attracting':>22}")
    print(f"    {'alpha = 1':>14} {2.0:>12.4f} {'repelling':>22}")
    print("  coset densities:    g(alpha) = alpha,   g'(alpha) = 1")
    print(f"    {'every alpha':>14} {1.0:>12.4f} {'NEUTRAL (parabolic)':>22}")
    print()
    print("  => the coset family is a LINE OF NEUTRAL FIXED POINTS: a center manifold.")
    print("     Hyperbolic dynamics is structurally stable and its invariant sets are robust;")
    print("     a center manifold is neither.  That the answer depends on delicate arithmetic")
    print("     (char 0 vs mod p, R50/R51's sporadics) is exactly what non-hyperbolicity predicts.")


def section4(logq=255.0, logn=20, budget=127.0):
    n = 1 << logn
    print()
    print("=" * 100)
    print("§4  the two-branch pressure: a FIRST-ORDER crossing, and the latent heat")
    print("=" * 100)
    print("  gas branch     F_gas(delta)     = n log2 q (rho - 1 + H_q(delta))     [annealed]")
    print("  crystal branch F_cry(u)         = log2 C(u-1, rho u)  at delta = 1 - rho - 1/u")
    print()
    for den in (2, 4, 8, 16):
        rho = 1 / den
        print(f"  rho = 1/{den}")
        print(f"    {'u':>6} {'delta = 1-rho-1/u':>19} {'F_crystal':>11} {'F_gas':>15} | "
              f"dominant phase")
        for j in range(6, 12):
            u = 1 << j
            if rho * u != int(rho * u):
                continue
            d = 1 - rho - 1 / u
            fc = log2binom(u - 1, int(rho * u))
            fg = n * logq * (rho - 1 + Hq(d, logq))
            print(f"    {u:>6} {d:>19.9f} {fc:>11.2f} {fg:>15.2f} | "
                  f"{'CRYSTAL' if fc > fg else 'gas':>7}")
        # the binding level and the latent heat
        smin = None
        prev = None
        for j in range(2, logn + 1):
            u = 1 << j
            if rho * u != int(rho * u):
                continue
            fc = log2binom(u - 1, int(rho * u))
            if fc >= budget and smin is None:
                smin = u
                break
            prev = (u, fc)
        print(f"    -> binding level u = {smin}; the level below is u = {prev[0]} with "
              f"{prev[1]:.2f} bits,")
        print(f"       LATENT HEAT = budget - F_crystal(u/2) = {budget+1:.0f} - {prev[1]:.2f} = "
              f"{budget + 1 - prev[1]:.3f} bits")
        print()


def section5(logq=255.0):
    print("=" * 100)
    print("§5  the hierarchy is the subgroup lattice of L: chain length = tower depth")
    print("=" * 100)
    print(f"  {'n':>10} {'#divisors':>10} {'lattice':>28} {'chain depth':>12} | class")
    for n in (2 ** 20, 2 ** 10, 3 * 5 * 7 * 11, 1021, 2 ** 4 * 3 ** 4, 6, 2):
        divs = [d for d in range(1, n + 1) if n % d == 0] if n < 100000 else None
        nd = len(divs) if divs is not None else None
        # chain depth = Omega(n), the number of prime factors with multiplicity
        m, dpt, d = n, 0, 2
        shape = []
        while d * d <= m:
            e = 0
            while m % d == 0:
                m //= d
                e += 1
            if e:
                shape.append((d, e))
                dpt += e
            d += 1
        if m > 1:
            shape.append((m, 1))
            dpt += 1
        lat = " x ".join(f"chain({e})" for _, e in shape)
        cls = ("GREM: maximal hierarchy" if len(shape) == 1 and shape[0][0] == 2
               else "REM: no proper subgroups" if dpt == 1 else "intermediate")
        print(f"  {n:>10} {str(nd) if nd else '-':>10} {lat:>28} {dpt:>12} | {cls}")
    print()
    print("  n = 2^m is the UNIQUE shape whose subgroup lattice is a single chain of length m --")
    print("  the deepest possible hierarchy at a given size.  A prime n has no proper subgroup at")
    print("  all: a REM, and random/prime-ish domains are exactly where the literature reaches")
    print("  capacity ([AGL24], [GG25] Thm 4.15).")
    print()
    print("  ** FFT-friendliness (n = 2^m) is not incidental to the prize -- it is the hypothesis")
    print("     that maximises the hierarchy, hence the freezing, hence the difficulty. **")


if __name__ == "__main__":
    section1()
    section3()
    section4()
    section5()
