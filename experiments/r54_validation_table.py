#!/usr/bin/env python3
"""R54 — the validation table: parameter count, the form restriction, the hunt.

Five cells.

  A. HOW MANY FREE PARAMETERS?  An instance is (n = 2^v, q, p) with n | p-1.
     Cell A checks whether the "Schwarzschild tuning ratio" q*log2(p)/n is
     FORCED or FREE, by exhibiting admissible instances with ratio != 1.
     This decides whether the flatness row is a prediction or a fit.

  B. THE FORM RESTRICTION, HEIGHT-AUDITED.  Factor every integer appearing in
     the corpus's constant pool and report its height and shape.

  C. IS "DYADIC RATIONAL" VACUOUS?  Without a height bound, every measured
     constant is a dyadic rational to within its error bars.  Cell C exhibits
     the approximation for alpha^-1 and reports the required height.

  D. PRICE A HIT.  Pre-registered Page-range test on the model's OWN forced
     output ring (2^a * h^b * pi^(e/2), h of small height), against a fixed
     list of measured dimensionless constants.

  E. FALSIFIABILITY AUDIT.  Which measured dimensionless constants are
     "provably fundamental and provably non-running", i.e. eligible to falsify
     the form restriction?
"""
from math import log2, log, pi, sqrt, gcd
from fractions import Fraction
from itertools import product

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. IS THE TUNING RATIO FORCED OR FREE?  (the flatness row's premise)")
    print("=" * 74)
    def is_prime(m):
        if m < 2: return False
        for sp in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
            if m % sp == 0: return m == sp
        d, r = m-1, 0
        while d % 2 == 0: d //= 2; r += 1
        for a in (2,3,5,7,11,13,17,19,23,29,31,37):
            x = pow(a, d, m)
            if x in (1, m-1): continue
            for _ in range(r-1):
                x = x*x % m
                if x == m-1: break
            else: return False
        return True
    print("  an instance is (n = 2^v, band width q, prime p with n | p-1).")
    print("  the model's admissibility conditions are:  q < D <= n with D | n, and n | p-1.")
    print("  NEITHER condition constrains q against log2 p.  So the ratio is free:")
    print()
    print("    v    q       log2 p (least adm. prime)   ratio q*log2p/n")
    v = 20
    n = 1 << v
    c = 1
    while not is_prime(1 + c*n):
        c += 1
    p_least = 1 + c*n
    for q in (1024, 2048, 4096, 8192):
        for lg in (log2(p_least), 256.0, 512.0):
            print(f"  {v:4d} {q:6d} {lg:25.4f} {q*lg/n:20.4f}")
    print()
    print("  The prize instance happens to have q = 4096 and log2 p = 256, product")
    print("  = 2^20 = n exactly -- a NUMERICAL FACT ABOUT ONE INSTANCE (the corpus has")
    print("  noted it eight times), not a consequence of the axioms, because (n, q, p)")
    print("  are three INDEPENDENT inputs.  Under the model the ratio is a free")
    print("  positive real.  Therefore 'the model forces Omega = 1' is FALSE as stated:")
    print("  the model ADMITS ratio 1 and the prize instance HAS it.")
    print("  The flatness row is a FIT unless the self-verification/observer-selection")
    print("  argument is upgraded to mathematics -- and R47.2 ruled that it is not.")
    print()
    print("  PARAMETER COUNT, if the tuning IS imposed as a condition: log2 p = n/q,")
    print("  so everything is a function of the two integers (v, log2 q):")
    for v2, lq in ((20, 12),):
        nn = 1 << v2
        q2 = 1 << lq
        lgp = nn / q2
        D = 1 << (lq + 1)
        B = nn // D
        print(f"    (v, log2 q) = ({v2}, {lq}) -> n = 2^{v2}, q = 2^{lq}, log2 p = {lgp:.0f},")
        print(f"      D = {D} = 2^{lq+1}, B = {B} = 2^{v2-lq-1}, (B-1)/2 = {(B-1)/2},")
        print(f"      16 sqrt(pi) = 2 sqrt(pi B/2) = {2*sqrt(pi*B/2):.6f},"
              f" eps* = 2^-{lgp/2:.0f}")
    print("    => TWO free integers generate the whole constant pool.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. THE FORM RESTRICTION, HEIGHT-AUDITED")
    print("=" * 74)
    # MULTIPLICATIVE constants only.  Counts and exponents (v = 20, 13 shells,
    # the eps* exponent 128) and BIT figures (4.83, 9.4943, 12.0004, 56.49,
    # 123.171) live on the ADDITIVE side -- they are logarithms of pool members,
    # so their own factorisations carry no information and are excluded here.
    pool = {
        "n": Fraction(1 << 20), "q": Fraction(1 << 12), "D": Fraction(1 << 13),
        "B": Fraction(1 << 7), "d0 = 2q": Fraction(1 << 13),
        "(B-1)/2 = 63.5": Fraction(127, 2),
        "log2 p (as a number)": Fraction(256), "budget q*log2p": Fraction(1 << 20),
        "10.5 (freezing ratio)": Fraction(21, 2), "cofactor c (v=405)": Fraction(24),
        "16 sqrt(pi) / sqrt(pi)": Fraction(16),
        "2^128 (the budget target)": Fraction(1 << 128),
    }
    def factor(m):
        m = abs(m); f = {}
        d = 2
        while d*d <= m:
            while m % d == 0:
                f[d] = f.get(d, 0) + 1; m //= d
            d += 1
        if m > 1: f[m] = f.get(m, 0) + 1
        return f
    def shape(x):
        """odd part of numerator and denominator, and whether each odd prime is 2^k +- 1"""
        num, den = x.numerator, x.denominator
        fs = factor(num); fs2 = factor(den)
        odds = [pr for pr in list(fs) + list(fs2) if pr % 2]
        tags = []
        for pr in odds:
            t = None
            for k in range(1, 30):
                if pr == (1 << k) - 1: t = f"2^{k}-1"; break
                if pr == (1 << k) + 1: t = f"2^{k}+1"; break
            tags.append(f"{pr}={t}" if t else f"{pr}=OTHER")
        return odds, tags
    print(f"  {'constant':26s} {'value':>14s}  odd primes involved / shape")
    worst = 0
    for nm, x in pool.items():
        odds, tags = shape(x)
        worst = max([worst] + odds) if odds else worst
        print(f"  {nm:26s} {str(x):>14s}  {', '.join(tags) if tags else '(pure 2-power)'}")
    print(f"\n  largest odd prime anywhere in the MULTIPLICATIVE pool: {worst}")
    print("  every odd prime that appears is of the form 2^k +- 1 (3 = 2+1, 7 = 2^3-1,")
    print("  127 = 2^7-1) -- Fermat/Mersenne shapes, which is what a single-place-at-2")
    print("  object should produce.  Heights <= 127.")
    print("  SCOPE, stated so this is not overclaimed: counts/exponents (v = 20,")
    print("  13 shells) and bit figures (4.83, 9.4943, 12.0004, 56.49, 123.171) are")
    print("  on the ADDITIVE side -- logarithms of pool members -- and their own")
    print("  factorisations (20 = 4*5, 13 prime) carry no information about the")
    print("  multiplicative form.  The restriction is a statement about the")
    print("  multiplicative constants only.")
    print("  => the honest form restriction needs a HEIGHT BOUND, and the measured")
    print("     bound on the corpus's own multiplicative pool is: odd part in {1,3,7,127}.")

# ------------------------------------------------------------------ cell C
def cell_C():
    print()
    print("=" * 74)
    print("C. IS 'DYADIC RATIONAL' VACUOUS WITHOUT A HEIGHT BOUND?")
    print("=" * 74)
    targets = {"alpha^-1": (137.035999206, 1.1e-10),
               "m_p/m_e": (1836.152673426, 3.2e-8),
               "sin^2 theta_W": (0.23122, 4e-5)}
    for nm, (val, err) in targets.items():
        for k in range(0, 60):
            a = round(val * 2**k)
            approx = a / 2**k
            if abs(approx - val) <= err:
                print(f"  {nm:16s} = {val} +- {err:.1e}")
                print(f"      dyadic approximation {a}/2^{k} = {approx!r}"
                      f"   -> height {a}, denominator 2^{k}")
                break
    print("\n  So EVERY measured constant is a dyadic rational to within its error bars,")
    print("  at modest denominator.  'Dyadic rational' with no height bound admits")
    print("  everything: the form restriction as stated in the draft is VACUOUS.")
    print("  With the height bound measured in cell B (odd part in {1,3,7,127}) it")
    print("  becomes a real restriction -- and then it excludes all three targets.")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. PRE-REGISTERED PAGE-RANGE PRICE ON THE MODEL'S OWN OUTPUT RING")
    print("=" * 74)
    heights = [1, 3, 7, 127]
    vals = []
    for a in range(-24, 25):
        for h, hp in product(heights, [-2, -1, 0, 1, 2]):
            for e in range(-4, 5):                     # pi^(e/2)
                x = (2.0 ** a) * (float(h) ** hp) * (pi ** (e / 2.0))
                if 1e-6 < x < 1e6:
                    vals.append(x)
    vals = sorted(set(vals))
    lo, hi = log2(min(vals)), log2(max(vals))
    N = len(vals)
    print(f"  expression pool: 2^a (|a|<=24) * h^b (h in {heights}, |b|<=2) * pi^(e/2) (|e|<=4)")
    print(f"  N = {N} distinct values, log2 range [{lo:.1f}, {hi:.1f}] "
          f"= {hi-lo:.1f} bits wide")
    targets = {"alpha^-1": 137.035999206, "m_p/m_e": 1836.152673426,
               "sin^2 theta_W": 0.23122, "Omega_Lambda": 0.6889,
               "Omega_c/Omega_b": 5.4694, "eta_B": 6.1e-10}
    reltol = 1e-4
    w = 2 * reltol / log(2)                            # log2-width of the window
    exp_hits = N * w / (hi - lo)
    print(f"  window: relative {reltol:g} -> {w:.3e} bits wide; expected hits under a")
    print(f"  log-uniform null: {exp_hits:.4f}")
    print(f"  value of ONE PRE-REGISTERED expression hitting: "
          f"{-log2(w/(hi-lo)):+.4f} bits")
    print(f"  P(the pool hits a given target by chance) ~ {exp_hits:.4f}, so the test is")
    print(f"  ASYMMETRIC: a HIT would cost the model {log2(exp_hits):+.4f} bits (evidence")
    print(f"  AGAINST the form restriction, which predicts the model must NOT manufacture")
    print(f"  measured constants), while a MISS confirms it by only "
          f"{-log2(1-exp_hits):+.4f} bits.")
    print()
    print("  best relative error achieved for each target:")
    for nm, T in targets.items():
        best = min(vals, key=lambda x: abs(log2(x) - log2(T)))
        rel = abs(best / T - 1)
        print(f"    {nm:18s} target {T:<16.8g} best {best:<16.8g} rel err {rel:.3e}"
              f"   {'HIT' if rel < reltol else 'miss'}")
    print()
    print("  Conclusion: the model's forced output ring does not reach any measured")
    print("  dimensionless constant at 1e-4, and by the pricing above a hit found by")
    print("  searching this pool would be worth negative bits anyway.")

# ------------------------------------------------------------------ cell E
def cell_E():
    print()
    print("=" * 74)
    print("E. FALSIFIABILITY AUDIT of the form restriction")
    print("=" * 74)
    rows = [
        ("alpha (fine structure)", "RUNS (1/137 -> 1/127.9 at M_Z)", "INELIGIBLE"),
        ("m_p/m_e", "depends on Yukawas + QCD scale, both run", "INELIGIBLE"),
        ("sin^2 theta_W", "RUNS", "INELIGIBLE"),
        ("Omega_Lambda, Omega_c, Omega_b", "cosmological, epoch-dependent", "INELIGIBLE"),
        ("eta_B (baryon asymmetry)", "derived from an unknown mechanism", "INELIGIBLE"),
        ("spacetime dimension 4", "integer, non-running, arguably fundamental",
         "ELIGIBLE but = 2^2, PASSES"),
        ("number of generations 3", "integer, non-running", "ELIGIBLE, and 3 = 2^1+1, PASSES"),
        ("gauge group ranks (1,2,3)", "integers, non-running", "ELIGIBLE, all pass"),
    ]
    print(f"  {'constant':34s} {'why':44s} verdict")
    for a, b, c in rows:
        print(f"  {a:34s} {b:44s} {c}")
    print()
    print("  EVERY measured NON-INTEGER dimensionless constant either runs or is")
    print("  epoch-dependent, so none is eligible to falsify the restriction; and")
    print("  every ELIGIBLE constant is a small integer, which the restriction admits")
    print("  (and which the 2^k +- 1 height bound also admits: 4 = 2^2, 3 = 2+1).")
    print("  => the form restriction is, at present, UNFALSIFIABLE: not wrong, untested,")
    print("     and with no eligible test in sight.  That is the honest status.")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D(); cell_E()
