#!/usr/bin/env python3
r"""KKH PROPER (ePrint 2026/782) AT THE FLAGSHIP -- and three corrections to ACC.KKHSIZE.

SOURCE NOW LOCAL AND READ IN FULL: Krachun, Kazanin, Haboeck, "Failure of proximity gaps
close to capacity", refs/kkh_eprint_2026-782.pdf.  Last round I only had Kambire's
companion (2604.09724) and drew three conclusions the actual paper contradicts:

  C1. THE COUNT.  Kambire's route gives C(s/2, r).  KKH Lemma 1 gives 2^r * C(s/2, r) --
      a factor 2^r I dropped.  (Sums come from subsets S with S ^ (-S) = empty, and each
      of the r indices carries an independent SIGN, so 2^r * C(s/2, r).)
  C2. rho = 1/2 IS NOT EXEMPT.  I claimed (L1) that r <= s/2 forces rho <= 1/2 - 2/s.
      That is Kambire's restriction, from HIS C(s/2,r).  KKH Prop 1 covers delta in
      [1/2,1), Remark 1 covers (0,1/2) by complements, and Prop 3/4 cover delta in (0,1).
      APPENDIX A's list is C(s, r-1) with r < s -- NO HALVING.  (L1) IS REFUTED.
  C3. THE DISTINCTNESS FENCE IS ROUTE-SPECIFIC, NOT FATAL.  I fenced everything on
      p > s^{s/2} failing.  KKH REMARK 5: "We do not need any additive combinatorics to
      see that different subsets S' yield different polynomials ... different subsets have
      different vanishing polynomials!  ... Since no resultants are involved".  So the
      LIST-SIZE route (section 3 / Appendix A) is UNCONDITIONAL.  My condensation
      objection applies only to section 2's scalar route.

APPENDIX A, THE ROUTE THAT ACTUALLY BINDS (no additive combinatorics):
  G < H, |G| = s, pi: H -> G, x |-> x^m, m = n/s.  u(x) = x^{rm}.
  L = { c in C^+ : Delta(c,u) <= delta^+ - 1/s },   |L| >= C(s, r-1).
  Lemma 3 [BCI+20]:  E_alpha |L(alpha)| >= (1/2) min(|L|, |S|/A),  here |S| = p, A <= k.
  Quotient at that z:  u_0 = u/(x^m - z^m), u_1 = 1/(x^m - z^m), k = (r-2)m, so
     Delta(u_1, C) >= delta* - 1/s   and   Delta(u_0 + lambda u_1, C) <= delta* - 2/s
     for every lambda in L(z).
  => soundness error  eps_ca >= |L(z)| / p ,  at gap b = 2n/s below capacity.
  Parameter chain: tau*log2(n)/c <= s < tau*(1+log2 n)/c with c = H_2(rho), and
  beta > max{tau+1, 12/5} where p = Theta(n^beta).

TO BREAK THE PRIZE:  eps_ca > eps* = 2^-128, i.e. |L(z)| > p * 2^-128.
"""
from math import comb, log2

N, K, LOG2P, SEC = 1 << 20, 1 << 19, 252.15, 128
LOG2N = 20
BETA = LOG2P / LOG2N


def H2(x):
    return -x * log2(x) - (1 - x) * log2(1 - x) if 0 < x < 1 else 0.0


def main():
    print(f"n = 2^{LOG2N}, log2 p = {LOG2P}, beta = log2p/log2n = {BETA:.3f}, "
          f"eps* = 2^-{SEC}")
    print(f"BAR:  |L(z)| > p*2^-128 = 2^{LOG2P - SEC:.2f}\n")
    print("APPENDIX A route (unconditional -- no resultant / distinctness hypothesis)")
    print(f"  {'rho':>7} {'s':>6} {'r':>5} {'gap 2n/s':>9} {'log2|L|':>9} "
          f"{'log2|L(z)|':>11} {'log2 eps':>9} {'tau':>6} {'beta req':>9} "
          f"{'beta ok':>8} {'BREAKS':>7}")
    for rho in [0.5, 0.25, 0.125, 0.0625]:
        c = H2(rho)
        for b in range(4, 15):
            s = 1 << b
            if (rho * s) % 1:
                continue
            r = int(rho * s) + 2
            if r - 1 > s or r < 2:
                continue
            L = comb(s, r - 1)
            k = int(rho * N)
            # Lemma 3 as STATED: E|L(alpha)| >= (1/2) min(|L|, |S|/A), |S| = p, A <= k.
            # beta > tau+1 is exactly the condition that the min is |L| rather than p/k;
            # it is NOT an independent gate -- the min already encodes it, and the p/k
            # branch is a perfectly good (and here enormous) bound.
            branch = "|L|" if L <= (2 ** LOG2P) / k else "p/k"
            Lz = 0.5 * min(L, (2 ** LOG2P) / k)
            eps = log2(Lz) - LOG2P
            brk = eps > -SEC
            if s >= 32:
                print(f"  {rho:>7.4f} {s:>6} {r:>5} {2*N//s:>9} {log2(L):>9.1f} "
                      f"{log2(Lz):>11.1f} {eps:>9.2f} {branch:>7} "
                      f"{'*** BREAKS eps* ***' if brk else 'no':>19}")
        print()

    print("=== THE PINCH AT rho = 1/2, EXACTLY ===")
    c = H2(0.5)
    for s in [128, 256]:
        r = s // 2 + 2
        L = comb(s, r - 1)
        Lz = 0.5 * min(L, (2 ** LOG2P) / K)
        tau = s * c / LOG2N
        print(f"  s = {s:>4}: log2|L(z)| = {log2(Lz):>7.2f} vs bar {LOG2P-SEC:.2f} "
              f"({log2(Lz)-(LOG2P-SEC):+.2f});  tau = {tau:.2f}, needs beta > "
              f"{max(tau+1, 2.4):.2f}, has {BETA:.2f} "
              f"({'OK' if BETA > max(tau+1,2.4) else f'SHORT by {max(tau+1,2.4)-BETA:.2f}'})")
    need = (max(256 * c / LOG2N + 1, 2.4)) * LOG2N
    print(f"\n  s = 128 misses the COUNT bar; s = 256 misses the FIELD-SIZE requirement.")
    print(f"  s = 256 would need log2 p > {need:.1f}; the flagship has {LOG2P}"
          f"  -> SHORT BY {need - LOG2P:.1f} BITS.")
    print("  THE DYADIC LADDER STRADDLES THE ATTACK: neither rung works, and there is")
    print("  no rung between them.  THAT is the divisor-lattice defence, in KKH's own")
    print("  parameters rather than in a criterion I invented.")


if __name__ == "__main__":
    main()
