#!/usr/bin/env python3
"""
ROUND 59 -- WHAT IS GOING ON AT THE BAND, MECHANICALLY.

THE OBJECT.  C = RS[F, L, k] is the set of functions on L = mu_n whose Fourier support lies in the
BAND [0, k).  A word f is delta-close to C iff there is an error e with |supp e| <= delta*n whose
Fourier transform agrees with f-hat OUTSIDE the band:

    sigma := f-hat |_{[k,n)}   (the SYNDROME, n-k values)   =   e-hat |_{[k,n)}.

So decoding is a STATICS problem: n-k equilibrium equations, and the unknowns are delta*n error
POSITIONS and delta*n error VALUES.

  MAXWELL COUNT.   dof = 2*delta*n      (two per error: WHERE and HOW MUCH)
                   con = n - k
                   f - ss = 2*delta*n - (n-k)

  * isostatic   2*delta*n = n-k   <=>   delta = (1-rho)/2   =  THE UNIQUE-DECODING RADIUS.
  * over-braced (delta below)  -> ss > 0, the syndrome is redundant, decoding is unique.
  * mechanism   (delta above)  -> f > 0, and THE LIST IS THE MECHANISM'S CONFIGURATION SPACE.

  ** The factor 2 is R57's factor 2 again: an error is a COMPOUND datum (position AND value) just
     as a band constraint p_r = 0 is a COMPLEX equation.  Prony/Singleton price an error once and
     get 1-rho; Maxwell prices it twice and gets (1-rho)/2.  That is the entire gap between the
     code's distance and its unique-decoding radius, in one line of statics. **

THE INFORMATION-THEORETIC BOUND IS THE SAME COUNT, WITH THE POSITIONS PRICED IN FIELD-UNITS.
A position is not a field element: choosing supp(e) costs log_q C(n, delta*n) ~ n*H_2(delta)/log_2 q
field-dimensions, not delta*n.  Redo Maxwell in field-units:

    dof_q = log_q C(n, delta*n)  +  delta*n*log_q(q-1)      con_q = n - k

(the position is drawn from n sites; the value is drawn from the q-1 NONZERO field elements).
Divide by n and this is EXACTLY the q-ary entropy:

    dof_q / n  =  H_2(delta)/log_2 q  +  delta*log_q(q-1)  =  H_q(delta)      [an identity]

    isostatic  <=>  H_q(delta) = 1 - rho  <=>  THE ELIAS RADIUS = list-decoding capacity.

  ** So: unique decoding is Maxwell with positions priced at 1 each; the information-theoretic
     limit is Maxwell with positions priced at their entropy.  Johnson is neither -- it is a
     second-moment/metric bound, and R59 §3 shows the whole metric-SDP world stops there. **

AND THE PRIZE IS THE OVER-BRACING BUDGET.  delta*_C is where the mechanism's configuration space
has exactly eps* |F| points instead of 1:

    n * ( H_q(delta) - (1-rho) )  =  log_q(eps* |F|)  =  127/log_2 q.

This script checks all three against the published radii.
"""
import math


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def Hq(x, logq):
    """q-ary entropy H_q(x) = x log_q(q-1) - x log_q x - (1-x) log_q (1-x)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    q = 2.0 ** logq
    return (x * math.log(q - 1) - x * math.log(x) - (1 - x) * math.log(1 - x)) / math.log(q)


def solve(fn, target, lo=1e-12, hi=1 - 1e-12):
    for _ in range(300):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def chain_d(logq):
    print()
    print("=" * 100)
    print("§5  CHAIN D is dead by an identity: the proximity loss maps capacity ONTO Johnson")
    print("=" * 100)
    print("  [GCXK25] Thm 5.1 (LANDING Thm 5.1): |Lambda(C,delta)| <= L  =>")
    print("      eps_mca(C, 1 - sqrt(1-delta) + eta) <= (L^2 delta n + 1/eta)/|F|.")
    print("  The radius is paid for by delta -> 1 - sqrt(1-delta).  But")
    print("      1 - sqrt(1 - (1-rho))  =  1 - sqrt(rho)  =  JOHNSON, exactly.")
    print("  So even a PERFECT list bound at capacity yields MCA only up to Johnson, and the")
    print("  Elias radius -- strictly below capacity -- lands strictly BELOW Johnson.")
    print()
    print(f"  {'rho':>6} {'Elias':>11} {'image':>11} {'Johnson':>11} {'capacity':>10} "
          f"{'image of capacity':>18} | clears Johnson?")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        e = solve(lambda d: Hq(d, logq), 1 - rho)
        img = 1 - math.sqrt(1 - e)
        joh = 1 - math.sqrt(rho)
        imgcap = 1 - math.sqrt(1 - (1 - rho))
        print(f"  1/{den:<4} {e:>11.7f} {img:>11.7f} {joh:>11.7f} {1-rho:>10.6f} "
              f"{imgcap:>18.7f} | {'YES' if img > joh else 'NO (short by '+format(joh-img,'.5f')+')'}")


def main():
    logq = 255.0
    n = 1 << 20
    print("=" * 100)
    print("§1  the three Maxwell counts of the error framework, at the prize's four rates")
    print("=" * 100)
    print(f"  n = 2^20, log2|F| = {logq:g}, eps* = 2^-128, budget log_q(eps*|F|) = "
          f"{127/logq:.6f}")
    print()
    print(f"  {'rho':>6} | {'unique dec':>11} {'Johnson':>11} {'Elias (Hq)':>11} "
          f"{'capacity':>10} | {'delta* (budget)':>16} | LANDING Elias")
    landing = {2: 0.4961, 4: 0.7468, 8: 0.8728, 16: 0.9362}
    for den in (2, 4, 8, 16):
        rho = 1 / den
        ud = (1 - rho) / 2
        joh = 1 - math.sqrt(rho)
        elias = solve(lambda d: Hq(d, logq), 1 - rho)
        # delta* : n(H_q(delta) - (1-rho)) = 127/logq
        dstar = solve(lambda d: Hq(d, logq), (1 - rho) + (127 / logq) / n)
        print(f"  1/{den:<4} | {ud:>11.7f} {joh:>11.7f} {elias:>11.7f} {1-rho:>10.7f} "
              f"| {dstar:>16.9f} | {landing[den]}")

    print()
    print("=" * 100)
    print("§2  the identity, checked: entropy-weighted Maxwell == Elias")
    print("=" * 100)
    print(f"  {'rho':>6} {'delta':>11} | {'dof_q/n':>10} {'con_q/n':>9} {'f-ss':>12} | "
          f"H_q(delta)-(1-rho)")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        elias = solve(lambda d: Hq(d, logq), 1 - rho)
        for d in (elias - 1e-3, elias, elias + 1e-3):
            dof = H2(d) / logq + d * math.log(2.0 ** logq - 1) / (logq * math.log(2))
            con = 1 - rho
            print(f"  1/{den:<4} {d:>11.7f} | {dof:>10.7f} {con:>9.7f} {dof-con:>12.3e} | "
                  f"{Hq(d,logq)-(1-rho):>12.3e}")

    print()
    print("=" * 100)
    print("§3  the unique-decoding radius IS the plain Maxwell isostatic point")
    print("=" * 100)
    print(f"  {'rho':>6} {'2*delta*n = n-k at delta =':>27} {'(1-rho)/2':>11} | equal?")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        k = int(rho * n)
        d = (n - k) / (2 * n)
        print(f"  1/{den:<4} {d:>27.9f} {(1-rho)/2:>11.9f} | {abs(d-(1-rho)/2) < 1e-12}")

    print()
    print("=" * 100)
    print("§4  the affine chain: where the third-moment (three-body) count saturates")
    print("=" * 100)
    print("  Lemma: for three bad gammas, EITHER (g2-g3)u1 + (g3-g1)u2 + (g1-g2)u3 = 0 identically")
    print("  (the codeword map is affine on the triple) OR |S1 n S2 n S3| <= k-1, because the")
    print("  left side is a codeword vanishing on the triple intersection.")
    print()
    print("  Third-moment count with m = (1-delta)n, rho' = (k-1)/n:")
    print("      nu <= m(1 - (m/n)^2) / (m - k + 1)      [fraction of NON-affine triples]")
    print("      nu < 1  <=>  (1-delta)^3 > rho'  <=>  delta < 1 - rho'^(1/3)")
    print()
    print(f"  {'rho':>6} {'1-rho^(1/3)':>13} {'Johnson':>11} {'Elias':>11} | "
          f"{'nu at Johnson':>14} {'largest affine family':>22}")
    for den in (2, 4, 8, 16):
        rho = 1 / den
        r15 = 1 - rho ** (1 / 3)
        joh = 1 - math.sqrt(rho)
        elias = solve(lambda d: Hq(d, logq), 1 - rho)
        m = (1 - joh)
        nu = m * (1 - m ** 2) / (m - rho)
        frac = math.sqrt(max(0.0, 1 - nu)) if nu <= 1 else 0.0
        print(f"  1/{den:<4} {r15:>13.7f} {joh:>11.7f} {elias:>11.7f} | {nu:>14.4f} "
              f"{('B*'+format(frac,'.4f')) if frac else 'VACUOUS':>22}")
    print()
    print("  and the correlated-agreement LOSS from an affine family of size B':")
    print("      joint density >= (1-delta) - delta/(B'-1)   ->   loss O(1/B')")
    for B in (2, 3, 10, 1 << 20, 1 << 127):
        print(f"      B' = 2^{math.log2(B):<6.1f}  loss = delta/(B'-1) = "
              f"{1/(B-1):.6g} * delta")
    chain_d(logq)


if __name__ == "__main__":
    main()
