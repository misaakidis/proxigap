"""R69 (task #120) -- EXACT GLOBAL EVALUATION, the last admissible instrument (R44, as
narrowed by R67 and R68).

The route: sepRes at the 13 dyadic rows is ONE algebraic number per shell (singleton orbits
at l = 11, 12).  `gauss_two_pow_closed` proves 2-power-domain objects CAN evaluate exactly.
Which families admit an exact resultant evaluation beyond the monomial case?

Sections
  A  [THM] the place-2 evaluation: v_2(sepRes) = a*phi(n) + ord_{(X+1)}(g mod 2), exact
  B  every FULL-SUPPORT +-1 polynomial reduces to (X+1)^{h-1} mod 2  ->  v_2 = phi(n) - 1
  C  the R68 extremizer exact-evaluated: flip x Rudin-Shapiro, and it BEATS the 0.2180 cap
  D  the anti-correlation: one object c_fold controls BOTH places -- and the near-flip
     family separates them, so the worst case gains 0.0000
  E  the archimedean branch of exact evaluation, tested on the most structured object
     available: the odd part of N(P_k) factored
  F  which families evaluate: the classification, and where the band constraint sits

Stdlib only.  All integer arithmetic exact (Bareiss determinants, no floats in any identity).
"""
import math, random, cmath

# ----------------------------------------------------------------- exact machinery

def rs(k):
    """Rudin-Shapiro P_k, Q_k of length N = 2^k, coefficients +-1."""
    P, Q = [1], [1]
    for _ in range(k):
        P, Q = P + Q, P + [-x for x in Q]
    return P, Q


def mulmod(a, b, h):
    """multiply in Z[X]/(X^h + 1)."""
    r = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h:
                        r[k] += ai * bj
                    else:
                        r[k - h] -= ai * bj
    return r


def norm_cyclo(f, h):
    """N(f(zeta)) for zeta a primitive 2h-th root = Res(f, X^h+1) = det of mult-by-f.
    Bareiss, exact integers."""
    cols = []
    for j in range(h):
        e = [0] * h
        e[j] = 1
        cols.append(mulmod(f, e, h))
    M = [[cols[j][i] for j in range(h)] for i in range(h)]
    n, sign, prev = h, 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def reduce_mod_phi(f, n):
    """f mod (X^{n/2} + 1), f of degree < n.  Returns a list of length n/2."""
    h = n // 2
    g = [0] * h
    for i, ci in enumerate(f):
        if i < h:
            g[i] += ci
        else:
            g[i - h] -= ci
    return g


def two_adic_split(g):
    """g = 2^a * gg with gg not identically 0 mod 2."""
    a = 0
    g = g[:]
    while any(g) and all(x % 2 == 0 for x in g):
        g = [x // 2 for x in g]
        a += 1
    return a, g


def ord_xplus1(g, h):
    """(X+1)-adic order of (g mod 2) in F_2[X]/(X+1)^h.  X^h+1 = (X+1)^h over F_2."""
    v = [x % 2 for x in g]
    if not any(v):
        return h
    o = 0
    while o < h:
        # divide by (X+1) in F_2[X]/(X^h+1): synthetic division, exact when divisible
        # v(1) must be 0 for divisibility
        if sum(v) % 2 == 1:
            return o
        # w = v / (X+1) in F_2[X] (deg drops by 1); v has deg < h and v(1)=0
        d = len(v) - 1
        while d >= 0 and v[d] == 0:
            d -= 1
        w = [0] * h
        carry = 0
        for i in range(d, 0, -1):
            carry = (carry + v[i]) % 2
            w[i - 1] = carry
        v = w
        o += 1
    return o


def v2_predicted(f, n):
    g = reduce_mod_phi(f, n)
    a, gg = two_adic_split(g)
    if not any(gg):
        return None                      # sepRes = 0
    return a * (n // 2) + ord_xplus1(gg, n // 2)


def v2_of(x):
    if x == 0:
        return None
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def factor(x, lim=2 * 10 ** 6):
    x = abs(x)
    f, d = {}, 2
    while d * d <= x and d < lim:
        while x % d == 0:
            f[d] = f.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        f[x] = f.get(x, 0) + 1
    return f


# ------------------------------------------------- A: the place-2 evaluation theorem

def section_A(seed=69):
    print("=" * 78)
    print("A.  [THM] the place-2 exact evaluation of sepRes")
    print("=" * 78)
    print("  2 is TOTALLY RAMIFIED in Q(zeta_n), n = 2^v: (2) = (1-zeta)^{phi(n)}, one prime,")
    print("  Galois-stable.  Hence v_2(N(x)) = v_{(1-zeta)}(x) for every x, and reduction")
    print("  mod 2 of Phi_n = X^{n/2}+1 is (X+1)^{phi(n)} over F_2.  Writing")
    print("      f mod Phi_n = 2^a * g   with g not identically 0 mod 2,")
    print("      v_2(sepRes n f) = a*phi(n) + ord_{(X+1)}(g mod 2).")
    print("  Tested against exact Bareiss resultants on random {-1,0,1} pairs and flips:")
    rng = random.Random(seed)
    bad = 0
    tot = 0
    for n in (8, 16, 32, 64):
        h = n // 2
        for _ in range(14):
            t = rng.randint(1, max(1, n // 4))
            A = rng.sample(range(n), t)
            B = rng.sample([i for i in range(n) if i not in A], t)
            c = [0] * n
            for a_ in A:
                c[a_] += 1
            for b_ in B:
                c[b_] -= 1
            if rng.random() < 0.4:                      # make it a flip half the time
                c = [0] * n
                A = rng.sample(range(n), t)
                if any(((a_ + h) % n) in A for a_ in A):
                    continue
                for a_ in A:
                    c[a_] += 1
                    c[(a_ + h) % n] -= 1
            R = norm_cyclo(reduce_mod_phi(c, n), h)
            pred = v2_predicted(c, n)
            got = v2_of(R)
            tot += 1
            if pred != got:
                bad += 1
                print("   MISMATCH n=%d pred=%s got=%s c=%s" % (n, pred, got, c))
    print("   %d/%d agree (n = 8, 16, 32, 64; ordinary pairs and antipodal flips)"
          % (tot - bad, tot))
    print()
    print("  WHY IT IS THE ONLY exact evaluation available: mod 2 the SIGNS DIE --")
    print("  f_D = 1_M - 1_M' reduces to the indicator of its SUPPORT, a purely")
    print("  combinatorial object.  Archimedeanly the signs are everything (they are what")
    print("  makes the cancellation), which is why no closed form exists there (section E).")


# --------------------------------- B: full-support +-1 polynomials, and RS in particular

def section_B():
    print()
    print("=" * 78)
    print("B.  [THM] every full-support +-1 polynomial of length h has v_2(sepRes) = h - 1")
    print("=" * 78)
    print("  D in {-1,1}^h  ==>  D = 1 + X + ... + X^{h-1} = (X^h+1)/(X+1) = (X+1)^{h-1}")
    print("  mod 2, so ord_{(X+1)}(D) = h - 1 = phi(2h) - 1 EXACTLY, for EVERY such D.")
    print("  Verified on the Rudin-Shapiro family by exact resultant:")
    print("    k  h=2^k    v_2(N(P_k))  h-1   log2|N|/phi(n)   bound 1/2 log2 h   gap")
    for k in range(1, 8):
        P, _ = rs(k)
        h = len(P)
        N = norm_cyclo(P, h)
        v2 = v2_of(N)
        lg = math.log2(abs(N)) / h
        print("    %d  %6d    %8d   %5d   %10.5f       %10.5f     %.4f"
              % (k, h, v2, h - 1, lg, 0.5 * math.log2(h), 0.5 * math.log2(h) - lg))
    print("  and the same holds for random full-support +-1 polynomials (it is an identity,")
    print("  not a property of RS): mod 2 every one of them IS (X+1)^{h-1}.")


# --------------------------- C: the R68 extremizer, exact-evaluated against its own cap

def section_C():
    print()
    print("=" * 78)
    print("C.  the R68 extremizer exact-evaluated -- and it BEATS the 0.2180-bit cap")
    print("=" * 78)
    print("  The extremizer is c = (1 - X^{n/2}) D, D full-support Littlewood of length h.")
    print("  EXACT IDENTITY: c mod Phi_n = 2 D, so sepRes n c = 2^{phi(n)} N(D(zeta)),")
    print("  hence v_2(sepRes) = phi(n) + (h-1) = 2 phi(n) - 1 exactly.  p is ODD, so the")
    print("  whole 2-part is INVISIBLE to p^{q/2} | sepRes: the sharp criterion is on the")
    print("  ODD PART.  Verified, and priced per primitive conjugate:")
    print("    k  h     log2|sepRes|/phi  v_2/phi   log2(ODD part)/phi   ledger bound  GAIN")
    for k in range(2, 8):
        P, _ = rs(k)
        h = len(P)
        n = 2 * h
        c = [0] * n
        for i, x in enumerate(P):
            c[i] += x
            c[i + h] -= x
        g = reduce_mod_phi(c, n)
        assert g == [2 * x for x in P], "the exact identity c mod Phi_n = 2D failed"
        R = norm_cyclo(g, h)
        v2 = v2_of(R)
        odd = abs(R) >> v2
        tot = math.log2(abs(R)) / h
        oddb = math.log2(odd) / h if odd > 1 else 0.0
        bound = 1 + 0.5 * math.log2(h)                 # 1 + 1/2 log2 t with t = h
        print("    %d %5d   %12.5f  %8.5f   %14.5f   %10.5f   %.4f"
              % (k, h, tot, v2 / h, oddb, bound, bound - oddb))
    print()
    print("  ==> exact evaluation separates the extremizer from the bound by ~2.2 bits,")
    print("      where R68 PROVED every archimedean estimate is capped at 0.2180 bits.")
    print("      Decomposition: 1.0000 bit (the flip's factor 2) + 1.0000 bit (the")
    print("      full-support 2-part, section B) + ~0.20 bits (the archimedean slack RS")
    print("      actually has).  The first two are EXACT and UNCONDITIONAL on the class.")


# ------------------------------------------- D: the anti-correlation, and its defeat

def section_D():
    print()
    print("=" * 78)
    print("D.  one object controls BOTH places -- and the near-flip family separates them")
    print("=" * 78)
    print("  c_fold(y) = c(y) + c(y + n/2) IS f mod Phi_n up to sign, so:")
    print("     ARCHIMEDEAN (R68):  mean_{m odd}|c^(m)|^2 = 4t - ||c_fold||_2^2")
    print("                          -> the bound is ATTAINED iff c_fold = 0 (flip)")
    print("     PLACE 2 (R69.A)  :  v_2(sepRes) = a*phi(n) + ord_{(X+1)}(c_fold mod 2)")
    print("                          -> a >= 1 iff c_fold = 0 mod 2")
    print("  So the estimate's WORST case is inside the valuation's BEST case: exactly the")
    print("  configurations that saturate the archimedean bound hand back >= 1.0000 bit at")
    print("  the place 2.  The two places anti-correlate through ONE object.")
    print()
    print("  BUT THE ANTI-CORRELATION IS NOT UNIFORM.  Take a NEAR-flip: one antipodal pair")
    print("  broken, so ||c_fold||^2 = 2 (archimedean cost still 1 + 1/2 log2 t - O(1/t))")
    print("  while c_fold mod 2 = X^a + X^b and ord_{(X+1)}(X^a + X^b) = 2^{v_2(b-a)}:")
    n = 64
    h = n // 2
    for off in (1, 2, 3, 4, 8, 16):
        g = [0] * h
        g[0] = 1
        g[off % h] = 1
        print("     offset b-a = %2d :  ord_{(X+1)} = %3d   (= 2^{v_2(offset)} = %3d)"
              % (off, ord_xplus1(g, h), 2 ** (len(bin(off)) - len(bin(off).rstrip('0')))))
    print("  An adversary picks the offset ODD, so ord = 1 and the place-2 gain is")
    print("  1/phi(n) = 0.0000 bits while the archimedean cost stays at the bound.")
    print()
    print("  ==> WORST-CASE GAIN OF THE EXACT PLACE-2 EVALUATION: 0.0000 bits.")
    print("      CLASS GAIN ON THE ESTIMATE'S OWN EXTREMIZER: 2.0000 bits exactly.")
    print("      The wall stands at 14.9943; what changed is that it is no longer the")
    print("      SAME configurations that bind both places.")


# --------------------- E: the archimedean branch of exact evaluation, tested and negative

def section_E():
    print()
    print("=" * 78)
    print("E.  does the ARCHIMEDEAN side evaluate?  the odd part of N(P_k), factored")
    print("=" * 78)
    print("  If any family has a closed-form resultant it should be Rudin-Shapiro: it is")
    print("  2-automatic, it obeys the exact Golay identity |P|^2 + |Q|^2 = 2N on the")
    print("  circle, and its transfer matrices have det = -2 zeta^{2^j}.  The odd parts:")
    for k in range(1, 8):
        P, _ = rs(k)
        h = len(P)
        N = norm_cyclo(P, h)
        v2 = v2_of(N)
        odd = abs(N) >> v2
        f = factor(odd)
        shown = " * ".join("%d^%d" % (q, e) if e > 1 else str(q)
                           for q, e in sorted(f.items()))
        print("    k=%d h=%4d : odd part = %s" % (k, h, shown if odd > 1 else "1"))
    print()
    print("  and the exact Golay relation, verified as a polynomial identity in")
    print("  Z[X]/(X^h+1) (P*P~ + Q*Q~ = 2h, where ~ is X -> X^{-1}):")
    for k in range(1, 7):
        P, Q = rs(k)
        h = len(P)
        n = 2 * h
        def rev(a):
            r = [0] * h
            for i, ai in enumerate(a):
                if ai:
                    j = (-i) % n
                    if j < h:
                        r[j] += ai
                    else:
                        r[j - h] -= ai
            return r
        s = [x + y for x, y in zip(mulmod(P, rev(P), h), mulmod(Q, rev(Q), h))]
        ok = (s[0] == 2 * h and all(x == 0 for x in s[1:]))
        print("    k=%d : P P~ + Q Q~ = %d + 0  -> %s" % (k, s[0], ok))
    print()
    print("  ==> the place-2 part evaluates in closed form (h-1, section B) and the ODD")
    print("      part does NOT: it is a sequence of large primes/semiprimes with no")
    print("      pattern, growing like 2^{2.3 h}.  The Golay identity is exact and")
    print("      splits the two norms, but it relates N(P) to N(2h - Q Q~) -- an equation")
    print("      between two unknowns, not an evaluation.  This is the measured negative")
    print("      on the archimedean branch, obtained on the best-structured object there is.")


# ------------------------------------------------------- F: the classification

def section_F():
    print()
    print("=" * 78)
    print("F.  which families admit exact resultant evaluation -- and where the band sits")
    print("=" * 78)
    rows = [
        ("monomial / quadratic phase  x -> x^2",
         "Gauss sum", "CLOSED FORM", "gauss_two_pow_closed: zeta^{k-1} S(2^k) = (1+zeta^2)^k"),
        ("product of two characters",
         "Jacobi sum", "CLOSED FORM", "J = g(chi)g(psi)/g(chi psi), |J| = sqrt p (verbatim)"),
        ("coset indicator 1_{mu_d}",
         "geometric", "CLOSED FORM", "0 off d | r, else d -- the char-0 condensate"),
        ("valuation of a Gauss sum",
         "Stickelberger", "CLOSED FORM", "ord_p G_k(q) = sigma_p(k)/(p-1) (verbatim)"),
        ("full-support +-1 (2-automatic)",
         "RS / Golay", "PLACE 2 ONLY", "v_2 = phi(n) - 1 exactly (R69.B); odd part opaque"),
        ("band-constrained f_D",
         "harith", "NOT A RULE", "defined by q mod-p CONDITIONS, not by a rule"),
    ]
    print("   family                                object        status         witness")
    for a, b, c, d in rows:
        print("   %-36s %-13s %-14s %s" % (a, b, c, d))
    print()
    print("  THE STRUCTURAL GAP, stated once.  Every closed form above evaluates an object")
    print("  given by an explicit RULE (a character, a coset, an automaton).  harith's")
    print("  object is given by an implicit CONDITION -- q vanishings mod p -- and a")
    print("  condition has no evaluation until it is solved, which is harith.  So 'exact")
    print("  global evaluation of band-constrained sepRes' is not a technique waiting to be")
    print("  applied; it presupposes the classification of the band's solution set.")
    print()
    print("  WHAT SURVIVES, and it is this round's asset: the place-2 evaluation (A, B) IS")
    print("  an exact global evaluation that needs NO rule, because mod 2 the object")
    print("  degenerates to its support.  Consistent with R44: it is finite-place data, so")
    print("  it cannot force vanishing on its own -- and D's worst-case 0.0000 confirms")
    print("  exactly that, from the arithmetic rather than from the prohibition.")


if __name__ == '__main__':
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
