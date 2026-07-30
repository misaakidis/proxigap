"""R73 (task #126) -- the transfer round: the exact G.Gbar analogue for sepRes paired with its
antipodal flip, and what the +-1-multiplication invariance actually buys.

The Gauss paradigm's two halves at our domain: gauss_two_pow_closed (archimedean-exact) and
R69's v_2(sepRes) = a phi(n) + ord_{(X+1)}(g mod 2) (Stickelberger's genre).  The directive:
find the G.Gbar-analogue for the PAIRED object, and if the flip's invariance is insufficient,
name the minimal group under which the band becomes a RULE.

Sections
  A  [EXACT] the pairing identity: sepRes(f) = N_{K+/Q}(F(zeta)), F = the AUTOCORRELATION
  B  [EXACT] what evaluates in the Gauss case is FLATNESS, and the flat value IS the bound
  C  [EXACT] the band becomes +-symmetric under pairing: F = 0 mod p on +-{1..q}
  D  [EXACT] duty (3): ord_{(X+1)}(F mod 2) = 2 ord_{(X+1)}(f mod 2) -- the successor question
             IS the place-2 shadow, and the two halves meet at the antipode
  E  duty (4): the minimal group under which the band is a RULE -- computed, and it is trivial
             or everything: the gap is typed group-theoretically

Stdlib only; exact integers (Bareiss) for every resultant, exact Fractions for phases.
"""
import cmath, math, itertools, random
from fractions import Fraction


# ------------------------------------------------------------ exact machinery

def mulmod(a, b, h):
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
    """N(f(zeta)) for zeta primitive 2h-th root = det of mult-by-f on Z[X]/(X^h+1)."""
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


def autocorr(c, n):
    """F(X) = f(X) f(X^{-1}) mod (X^n - 1); F(d) = sum_x c(x) c(x+d).  Palindromic."""
    return [sum(c[x] * c[(x + d) % n] for x in range(n)) for d in range(n)]


def reduce_mod_phi(f, n):
    h = n // 2
    g = [0] * h
    for i, ci in enumerate(f):
        g[i % h] += ci if (i // h) % 2 == 0 else -ci
    return g


def ord_xplus1(g, h):
    v = [x % 2 for x in g]
    if not any(v):
        return h
    o = 0
    while o < h:
        if sum(v) % 2 == 1:
            return o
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


def rs(k):
    P, Q = [1], [1]
    for _ in range(k):
        P, Q = P + Q, P + [-x for x in Q]
    return P


# ------------------------------------------------------------------ A

def section_A(seed=73):
    print("=" * 78)
    print("A.  [EXACT] the G.Gbar analogue IS the autocorrelation, and the pairing identity")
    print("=" * 78)
    print("  The +-1 multiplier is complex conjugation: sigma_{-1}(zeta) = zeta^{-1}, so")
    print("  x = f(zeta) pairs with x-bar = f(zeta^{-1}) and")
    print("      x * x-bar = F(zeta) ,   F(X) := f(X) f(X^{-1}) mod (X^n - 1)")
    print("  which is the AUTOCORRELATION of f, F(d) = sum_x c(x)c(x+d).  Pairing u with -u in")
    print("  the norm gives the identity")
    print("      sepRes(f) = N_{K/Q}(x) = N_{K+/Q}(F(zeta))        [K+ = the real subfield]")
    print("  i.e. the FULL norm factors through the real subfield of HALF the degree.")
    print("  Verified exactly (Bareiss over Z) on random {-1,0,1} configurations:")
    rng = random.Random(seed)
    bad = tot = 0
    for v in (3, 4, 5):
        n = 1 << v
        h = n // 2
        for _ in range(6):
            t = rng.randint(1, n // 4)
            A = rng.sample(range(n), t)
            B = rng.sample([i for i in range(n) if i not in A], t)
            c = [0] * n
            for a in A:
                c[a] += 1
            for b in B:
                c[b] -= 1
            R = norm_cyclo(reduce_mod_phi(c, n), h)
            F = autocorr(c, n)
            # N_{K+/Q}(F(zeta)) = product over u odd mod n, u ~ -u, of F(zeta^u).
            # computed exactly as the square root of N_{K/Q}(F(zeta)) up to sign:
            RF = norm_cyclo(reduce_mod_phi(F, n), h)
            tot += 1
            if RF != R * R:
                bad += 1
                print("   MISMATCH n=%d : N(F) = %d , N(f)^2 = %d" % (n, RF, R * R))
    print("   N_{K/Q}(F(zeta)) = sepRes(f)^2 exactly in %d/%d random cases" % (tot - bad, tot))
    print("   (equivalently sepRes(f) = +- N_{K+/Q}(F(zeta)); the square is the statement that")
    print("    does not need a choice of square root, and it is the exact analogue of")
    print("    |G|^2 = G Gbar.)")
    print()
    print("  WHAT THE INVOLUTION BUYS, exactly: (i) POSITIVITY -- F(zeta^u) = |f(zeta^u)|^2 >= 0,")
    print("  so the paired object is a totally non-negative real algebraic number; (ii) DEGREE")
    print("  HALVING -- phi(n)/2 conjugates instead of phi(n).  It does NOT change the size:")
    print("  |N(x)| is the same number either way.  Archimedean bit-gain: 0.0000.")


# ------------------------------------------------------------------ B

def section_B():
    print()
    print("=" * 78)
    print("B.  [EXACT] what makes the Gauss case EVALUATE is FLATNESS -- and the flat value")
    print("    IS the trivial bound, so the paradigm gives exactness, never savings")
    print("=" * 78)
    print("  Gauss: G = sum_x chi(x) psi(x); G Gbar = p exactly for chi nontrivial, because the")
    print("  autocorrelation of a character is a delta (translation invariance).  Check, and")
    print("  the point is the comparison with Parseval:")
    for p in (5, 7, 13, 17, 97):
        g = 0
        for x in range(1, p):
            leg = pow(x, (p - 1) // 2, p)
            leg = 1 if leg == 1 else -1
            g += leg * cmath.exp(2j * cmath.pi * x / p)
        print("    p=%3d : |G|^2 = %.9f  vs  p = %d   ;  ||chi||_2^2 = p-1 = %d"
              % (p, abs(g) ** 2, p, p - 1))
    print("  ==> |G| = sqrt p = ||chi||_2 * (1 + O(1/p)):  THE GAUSS SUM SATURATES PARSEVAL.")
    print("  The closed form is not BELOW the trivial bound -- it EQUALS it.  So the Gauss")
    print("  paradigm is a source of EXACTNESS, not of savings, and harith needs savings.")
    print()
    print("  The same statement at our domain, measured on the flattest admissible family")
    print("  (R68's extremizer, flip x Rudin-Shapiro): the paired object's spectrum")
    print("  F(zeta^u) = |f(zeta^u)|^2 and its geometric mean against the bound k:")
    for k in range(3, 8):
        D = rs(k)
        h = len(D)
        n = 2 * h
        c = [0] * n
        for i, x in enumerate(D):
            c[i] += x
            c[i + h] -= x
        kk = sum(abs(x) for x in c)
        sp = []
        for u in range(1, n, 2):
            s = sum(c[i] * cmath.exp(2j * cmath.pi * i * u / n) for i in range(n))
            sp.append(abs(s) ** 2)
        gm = math.exp(sum(math.log(x) for x in sp) / len(sp))
        print("    h=%4d : k = ||c||_1 = %5d ; GM of |f|^2 = %12.4f ; bound 2k = %5d ; "
              "log2 ratio %+.4f" % (h, kk, gm, 2 * kk, math.log2(gm / (2 * kk))))
    print("  ==> the flat family sits within ~0.4 bits of the Parseval value of the PAIRED")
    print("  object, i.e. exactly R68's cap seen through the pairing (R68: <= 0.2180 bits per")
    print("  conjugate, and the paired object has half as many conjugates each counted twice).")
    print("  THE PAIRED IDENTITY, WHERE IT IS EXACT, RETURNS THE BOUND.  0.0000 bits.")


# ------------------------------------------------------------------ C

def section_C(seed=730):
    print()
    print("=" * 78)
    print("C.  [EXACT] the pairing SYMMETRISES the band: F = 0 mod p on +-{1..q}")
    print("=" * 78)
    print("  If f(g^r) = 0 mod p for r = 1..q then F(g^r) = f(g^r) f(g^{-r}) = 0 mod p for")
    print("  r in +-{1..q}: the paired object's vanishing set is the SYMMETRISED window.")
    print("  So the flip supplies exactly one window-compatible INVERTIBLE multiplier, -1 --")
    print("  the second one the corpus owns after the fold's non-invertible 2")
    print("  (heights_and_the_window section 4: 'the one window-compatible multiplier is 2').")
    n, q, p, t = 32, 3, 97, 4
    g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n // 2, p) != 1)
    pw = [[pow(g, (r * i) % n, p) for i in range(n)] for r in range(q + 1)]
    fib = {}
    for M in itertools.combinations(range(n), t):
        key = tuple(sum(pw[r][i] for i in M) % p for r in range(1, q + 1))
        fib.setdefault(key, []).append(M)
    hits = 0
    for mem in fib.values():
        for A, B in itertools.combinations(mem, 2):
            c = [0] * n
            for a_ in A:
                c[a_] += 1
            for b_ in B:
                c[b_] -= 1
            assert all(sum(c[i] * pw[r][i] for i in range(n)) % p == 0
                       for r in range(1, q + 1))
            F = autocorr(c, n)
            rows = list(range(1, q + 1)) + [n - r for r in range(1, q + 1)]
            assert all(sum(F[i] * pow(g, (r * i) % n, p) for i in range(n)) % p == 0
                       for r in rows), "symmetrised vanishing failed"
            hits += 1
    print("   verified on %d GENUINE band-vanishing differences (all same-fibre pairs at"
          % hits)
    print("   (n,q,p,t) = (32,3,97,4), exhaustive over C(32,4) = 35960 subsets): 0 failures")
    print("   and the NEGATIVE rows are NOT implied by the positive ones alone -- they come")
    print("   from the pairing, which is why the symmetrisation is real content.")
    print()
    print("  BUT the symmetrised window is still NOT a rule: |+-{1..q}| = 2q of the n")
    print("  frequencies, and section E computes what group would be needed.")


# ------------------------------------------------------------------ D

def section_D(seed=7300):
    print()
    print("=" * 78)
    print("D.  duty (3): the successor question IS the place-2 shadow of the pairing")
    print("=" * 78)
    print("  Mod 2, F = f * f-tilde becomes (support indicator)^2, and the (X+1)-adic order is")
    print("  multiplicative, so")
    print("      ord_{(X+1)}(F mod 2)  =  2 * ord_{(X+1)}(f mod 2)")
    print("  i.e. R69's v_2 formula for the PAIRED object is R69's formula DOUBLED -- exactly")
    print("  as the degree halving requires.  Verified:")
    rng = random.Random(seed)
    for v in (4, 5, 6):
        n = 1 << v
        h = n // 2
        okc = 0
        for _ in range(8):
            t = rng.randint(1, n // 4)
            A = rng.sample(range(n), t)
            B = rng.sample([i for i in range(n) if i not in A], t)
            c = [0] * n
            for a in A:
                c[a] += 1
            for b in B:
                c[b] -= 1
            of = ord_xplus1(reduce_mod_phi(c, n), h)
            oF = ord_xplus1(reduce_mod_phi(autocorr(c, n), n), h)
            okc += (oF == min(2 * of, h))
        print("    v=%d : ord(F) = min(2 ord(f), phi(n)) in %d/8 random cases" % (v, okc))
    print()
    print("  ==> YES: the successor question of R69 (a lower bound on ord_{(X+1)}(c_fold mod 2)")
    print("  for band-constrained c) is the PLACE-2 SHADOW of the sought archimedean identity,")
    print("  and the two halves of the Gauss paradigm are stationed at the same address.")
    print("  Stickelberger's half is a digit/order count of the reduction at the ramified")
    print("  prime (ord_p G = sigma_p(k)/(p-1) there; ord_{(X+1)} here); the G.Gbar half is a")
    print("  flatness statement at infinity.  BOTH transfer; NEITHER saves a bit, because the")
    print("  archimedean half returns the bound (section B) and the place-2 half is defeated")
    print("  in the worst case by the near-flip family (R69.3).")


# ------------------------------------------------------------------ E

def section_E():
    print()
    print("=" * 78)
    print("E.  duty (4): the minimal group under which the band is a RULE -- typed, and the")
    print("    answer is 'trivial or everything'")
    print("=" * 78)
    print("  'The band is a rule' = W is a union of orbits of some U <= (Z/n)^*, so that")
    print("  'r in W' is a U-invariant condition.  Two computations:")
    print()
    print("  (i) the SETWISE STABILISER of W = {1..q} and of its symmetrisation W+- :")
    print("     n     q   |Stab(W)|  Stab(W)      |Stab(W+-)|  Stab(W+-)")
    for v in (5, 6, 7, 8):
        n = 1 << v
        q = max(1, n // 8)
        W = set(range(1, q + 1))
        Wpm = W | {(-r) % n for r in W}
        units = [u for u in range(1, n, 2)]
        S = [u for u in units if {(u * r) % n for r in W} == W]
        Spm = [u for u in units if {(u * r) % n for r in Wpm} == Wpm]
        print("    %4d %4d      %2d      %-12s     %2d       %s"
              % (n, q, len(S), S[:6], len(Spm), Spm[:6]))
    print("   ==> Stab(W) = {1} always; Stab(W+-) = {+-1} exactly.  THE PAIRING BUYS EXACTLY")
    print("   ONE GENERATOR, of order 2, inside a Galois group of order phi(n) = 2^{v-1}.")
    print("   At the prize that is 1 of 19 doublings: index [phi(n) : {+-1}] = 2^18.")
    print()
    print("  (ii) is there ANY nontrivial subgroup U <= (Z/n)^* with U contained in [1,q]?")
    print("  (a necessary condition for W to be a union of U-orbits, since 1 in W forces")
    print("   U = U*1 contained in W):")
    for v in (5, 6, 7, 8, 9, 10):
        n = 1 << v
        q = max(1, n // 8)
        units = [u for u in range(1, n, 2)]
        found = []
        for u in units:
            if u == 1:
                continue
            H, x = {1}, u
            while x not in H:
                H.add(x)
                x = (x * u) % n
            if max(H) <= q:
                found.append((u, sorted(H)))
        print("    n=%4d q=%4d : nontrivial cyclic U inside [1,q] : %s"
              % (n, q, found if found else "NONE"))
    print()
    print("  ==> THE GAP, TYPED GROUP-THEORETICALLY.  No nontrivial subgroup of (Z/n)^* fits")
    print("  inside the band, so W is a union of U-orbits only for U = {1}: the band is a")
    print("  rule for the TRIVIAL group and for nothing else.  The minimal group that would")
    print("  make it a rule is therefore the whole of (Z/n)^*, under which the only invariant")
    print("  sets are the v_2 level sets (R36) -- i.e. the band's GALOIS CLOSURE, which is")
    print("  1048448 of 1048576 rows at the prize (R70.5's blindness count).")
    print("  SO: 'condition -> rule' costs exactly the factor 1/gamma = 256 in rows, and the")
    print("  flip's {+-1} is 1 of the 19 doublings needed.  That is the exact type of the gap")
    print("  R69.5 named: a rule needs a group, the band admits only the trivial one, and the")
    print("  only enlargement available (the fold's 2, the flip's -1) is a group of order 2")
    print("  acting on an index-2^18 problem.")


if __name__ == '__main__':
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
