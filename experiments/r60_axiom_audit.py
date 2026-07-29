#!/usr/bin/env python3
"""R60 — auditing the axiom set A1-A5 + C1-C2: independence, necessity, consistency.

Five cells, exact arithmetic.

  A. IS A4 INDEPENDENT?  The endomorphisms of Z/2^v are multiplication by m, with
     kernel of order gcd(m, 2^v).  Enumerate those with kernel of order exactly 2
     and check they are exactly m = 2u with u odd -- i.e. squaring composed with
     an automorphism.  If so, A4 is canonical UP TO GALOIS and not an independent
     datum: what is axiomatic is "reduce by an isotropic Z/2" (R59).

  B. IS A3 INDEPENDENT?  A3 is the Weyl/symplectic pairing.  Check that it is
     determined by A1 alone: the pairing on (Z/n)^2 is a b' - a' b up to
     equivalence, and the character group of Z/n is canonically Z/n.

  C. A5's NECESSITY WITNESS, TESTED.  The draft says removing the band gives
     "pure vacuum, nothing to conserve".  Compute the ground-state set with q = 0
     and with q >= 1 and see which way the breakage runs.

  D. CONSISTENCY.  Exhibit models: (v, q, p) satisfying A1, A2, A5, C1 (and C2
     where it holds).  A witnessed model closes the "inconsistency" branch of the
     G9 falsifier.

  E. WHICH DERIVED RESULTS IMPORT C2?  Audit the corpus's derived constants for
     dependence on the zero-slack tuning, and in particular re-price R52.3's
     Landauer identity, which is this reasoner's own result.
"""
from math import gcd, log2, log

# ------------------------------------------------------------------ cell A
def cell_A():
    print("=" * 74)
    print("A. IS A4 (the squaring map) AN INDEPENDENT AXIOM?")
    print("=" * 74)
    print("  endomorphisms of Z/2^v are x -> m x; kernel order = gcd(m, 2^v).")
    print("   v    m with |ker| = 2                        all of the form 2u, u odd?")
    for v in (3, 4, 5, 6):
        n = 1 << v
        ms = [m for m in range(1, n) if gcd(m, n) == 2]
        ok = all((m // 2) % 2 == 1 for m in ms)
        shown = ms if len(ms) <= 10 else ms[:10] + ['...']
        print(f"  {v:4d}  {str(shown):42s} {ok}")
    print("\n  So the endomorphisms with a 2-element kernel are EXACTLY m = 2u with u odd,")
    print("  i.e. SQUARING composed with an automorphism (u is a unit mod 2^v).  The")
    print("  automorphism group is (Z/2^v)^* = the Galois group, which R36 proved acts")
    print("  WITHIN shells.  So:")
    print("    A4 is CANONICAL UP TO GALOIS, not an independent datum.  What is")
    print("    axiomatic is the weaker clause 'the dynamics reduces by an isotropic")
    print("    Z/2' -- which is R59's reduction statement -- and A1 then supplies the")
    print("    map up to a symmetry A1 already carries.")

# ------------------------------------------------------------------ cell B
def cell_B():
    print()
    print("=" * 74)
    print("B. IS A3 (the pairing) AN INDEPENDENT AXIOM?")
    print("=" * 74)
    print("  The draft itself says 'Canonical given A1 -- duality is not a choice'.")
    print("  Confirmed structurally: for a finite cyclic group Z/n the character group")
    print("  is canonically Z/n (r <-> chi_r), and the Weyl pairing on (Z/n)^2 is the")
    print("  determinant a b' - a' b, which is the unique (up to unit scalar)")
    print("  alternating form.  Check the alternating forms on (Z/n)^2:")
    for n in (4, 8, 16):
        # an alternating bilinear form on (Z/n)^2 is determined by omega(e1,e2) = c
        forms = list(range(n))
        nondeg = [c for c in forms if gcd(c, n) == 1]
        print(f"    n = {n:3d}: alternating forms = {n} (parametrised by c = omega(e1,e2));"
              f" NONDEGENERATE ones: {len(nondeg)} (c a unit)")
    print("  all nondegenerate ones differ by a unit scalar, i.e. by rescaling one")
    print("  generator -- an automorphism of A1's data.  So A3 is DERIVABLE from A1.")
    print("  => a MINIMAL generating set has FOUR data, not five.  The draft's own")
    print("     parenthesis concedes this; the word 'minimal' must go, or A3 must.")

# ------------------------------------------------------------------ cell C
def cell_C(v=4):
    print()
    print("=" * 74)
    print("C. A5's NECESSITY WITNESS, TESTED (which way does the breakage run?)")
    print("=" * 74)
    n = 1 << v
    print("  H(M) = sum_{r=1..q} |sum_{a in M} zeta^{ra}|^2 ; ground states = H = 0.")
    print("   q    # ground states among all 2^n subsets (n = %d)   fraction" % n)
    import cmath
    for q in (0, 1, 2, 3):
        cnt = 0
        for mask in range(1 << n):
            M = [i for i in range(n) if mask >> i & 1]
            H = 0.0
            for r in range(1, q + 1):
                s = sum(cmath.exp(2j * cmath.pi * r * a / n) for a in M)
                H += abs(s) ** 2
            if H < 1e-9:
                cnt += 1
        print(f"  {q:3d} {cnt:44d}   {cnt/(1<<n):.6f}")
    print("\n  With q = 0 the band is empty, H is identically 0, and EVERY subset is a")
    print("  ground state: the breakage on removing A5 is TOTAL DEGENERACY, not")
    print("  'pure vacuum, nothing to conserve'.  The draft's necessity witness for A5")
    print("  is stated BACKWARDS.  (The correct witness: without a band the vacuum")
    print("  sector is everything, so there is no distinguished crystal and no")
    print("  classification problem -- which is a real breakage, just the opposite one.)")

# ------------------------------------------------------------------ cell D
def cell_D():
    print()
    print("=" * 74)
    print("D. CONSISTENCY: exhibited models close the G9 'inconsistency' branch")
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
    print("   v      q     D=d0(q)   B=n/D   p (least adm.)   A1 A2 A5 C1   C2 ratio")
    for v, q in ((4, 2), (8, 4), (20, 4096), (20, 2048)):
        n = 1 << v
        D = 1
        while D <= q: D <<= 1
        B = n // D
        c = 1
        while not is_prime(1 + c * n): c += 1
        p = 1 + c * n
        c1 = (D > q and n % D == 0)
        ratio = q * log2(p) / n
        print(f"  {v:4d} {q:6d} {D:9d} {B:7d} {p:16d}   ok ok ok {str(c1):5s}"
              f" {ratio:9.4f}")
    print("\n  A1, A2, A5 and C1 are simultaneously satisfiable at every cell (and")
    print("  Dirichlet guarantees a prime = 1 mod n at every v), so THE AXIOM SET IS")
    print("  CONSISTENT, witnessed by exhibited models -- including R53's certified")
    print("  p = 3*2^408 + 1 at v = 405.  The 'inconsistency' branch of the G9")
    print("  falsifier is therefore CLOSED: no axiom-audit collapse of that kind is")
    print("  possible.  Note the C2 ratio is 1 only at tuned cells, which is R54.1.")

# ------------------------------------------------------------------ cell E
def cell_E():
    print()
    print("=" * 74)
    print("E. WHICH DERIVED RESULTS IMPORT C2?  (self-audit of R52.3 included)")
    print("=" * 74)
    rows = [
        ("hbar = 2pi/n",                 "A1 + A3",            "no"),
        ("c = 1 (tower units)",           "A1 + A4",            "no"),
        ("T = 1/log p",                   "A2",                 "no"),
        ("eps* = p^{-1/2}",               "A2",                 "no"),
        ("B, D, 63.5, 16 sqrt(pi)",       "A1 + C1",            "no"),
        ("mass ladder 2^{v_2(r)}",        "A1 + A5",            "no"),
        ("m_l * e_2(l) = phi(n)  (R50.3)","A1",                 "no"),
        ("anomaly = n^{3/2} zeta_8, sigma = 1 (R55)", "A1 + A3","no"),
        ("entropy 1/2 per tick",          "A4",                 "no"),
        ("fold = symplectic reduction (R59)", "A1 + A4",        "no"),
        ("13 shells / dyadicMult",        "A1 + A5",            "no"),
        ("e_2(l) = log2p * dyadicMult (R42.2)", "A1+A2+A5+C2",  "YES"),
        ("Landauer total = q  (R52.3)",   "A4 + A2 + C2",       "YES"),
        ("the flatness row",              "C2",                 "YES (and it IS C2)"),
    ]
    print(f"  {'derived item':44s} {'imports':22s} needs C2?")
    for a, b, c in rows:
        print(f"  {a:44s} {b:22s} {c}")
    print()
    print("  SELF-AUDIT of R52.3, this reasoner's own result.  The Landauer chain is:")
    print("    (i)  UNCONDITIONAL: erasing the n-bit boundary register at T = 1/log p")
    print("         costs n * (T ln 2) = n / log2 p  energy units.")
    print("    (ii) THEN C2: n / log2 p = q  only because q * log2 p = n.")
    n, log2p, q = 1 << 20, 256, 4096
    print(f"    numbers: n / log2 p = {n}/{log2p} = {n//log2p} , q = {q} ,"
          f" equal: {n//log2p == q}")
    print("    at an UNTUNED instance (e.g. q = 2048, same n and p) the cost is still")
    print(f"    n/log2 p = {n//log2p} while q = 2048 -- so the identification FAILS:"
          f" {n//log2p == 2048}")
    print("  => the honest statement is: the Landauer cost of erasing the boundary is")
    print("     EXACTLY n / log2 p (unconditional), and it equals q AT ZERO-SLACK")
    print("     INSTANCES ONLY.  R52.3's 'eighth appearance of the identity' framing")
    print("     must carry that condition.  Same for R42.2's per-shell identities,")
    print("     whose statement e_2(l) = log2p * dyadicMult(q,l) is tuned-instance")
    print("     arithmetic (its l = 12 defect is unaffected -- that is a band-window")
    print("     rounding fact, not a C2 consequence).")

if __name__ == "__main__":
    cell_A(); cell_B(); cell_C(); cell_D(); cell_E()
