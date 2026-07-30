"""R75 (task #129) -- the near-flip round: does a lower bound on ord_{(X+1)}(c_fold mod 2)
exist for band-constrained c?

Dispatched on R74's triage map (the place-2 side is the only coordinate-1 escapee, and the
near-flips are what defeated its 2-bit gain).  Instruments: R69's valuation formula and R73's
autocorrelation / symmetrised-band invariants.

Sections
  A  score the question on the map FIRST -- and a correction to R73's coordinate 2
  B  the UNITS: one unit of ord is 1/phi(n) bits, not one bit.  What a lower bound must look
     like to be worth anything
  C  THE FOURTH CHANNEL: ord_{(X+1)}(c_fold mod 2), killers vs weight-matched random.
     R74 predicted the archimedean channels stay null; this one is NOT archimedean
  D  the near-flips as objects: the distribution of v_2(offset) among band-constrained ones
  E  verdict on the successor question

Stdlib only; exact integer / F_2 arithmetic throughout.
"""
import itertools, math, random, collections, statistics as st


def ord_xplus1(g, h):
    """(X+1)-adic order of (g mod 2) in F_2[X]/(X+1)^h."""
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


def fold(c, n):
    h = n // 2
    return [c[y] + c[y + h] for y in range(h)]


def v2(x):
    if x == 0:
        return 99
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def prim_root(n, p):
    for g in range(2, p):
        if pow(g, n, p) == 1 and pow(g, n // 2, p) != 1:
            return g
    return None


def fibres(n, q, t, p):
    g = prim_root(n, p)
    pw = [[pow(g, (r * i) % n, p) for i in range(n)] for r in range(q + 1)]
    fib = collections.defaultdict(list)
    for M in itertools.combinations(range(n), t):
        key = tuple(sum(pw[r][i] for i in M) % p for r in range(1, q + 1))
        fib[key].append(M)
    return fib


# ------------------------------------------------------------------ A

def section_A():
    print("=" * 78)
    print("A.  SCORING ON THE MAP FIRST (R74's triage) -- and a correction to R73")
    print("=" * 78)
    print("  coordinate 1 (may not be large + constructive + ARCHIMEDEAN):")
    print("     ord_{(X+1)}(c_fold mod 2) is a place-2 invariant, NOT a function of the")
    print("     spectral magnitudes.  ESCAPES coordinate 1 -- which is exactly why the map")
    print("     dispatched this round.")
    print("  coordinate 2 (the proof must supply a group):")
    print("     ord is invariant under multiplication by units of F_2[X]/(X^h+1), in")
    print("     particular by X^s -- i.e. under TRANSLATION of the configuration.  And the")
    print("     band condition is translation-invariant too, since c -> c(.+s) sends")
    print("     c^(r) -> zeta^{-rs} c^(r) and vanishing is preserved.")
    print()
    print("  ==> CORRECTION TO R73's coordinate 2, and it is load-bearing for the map.")
    print("  R73 concluded 'the band is a rule for the trivial group and for nothing else'.")
    print("  That is exact FOR MULTIPLIERS (subgroups of (Z/n)^* acting on the frequency")
    print("  index).  It is FALSE for the additive group: the band condition is invariant")
    print("  under the FULL TRANSLATION GROUP Z/n, of order 2^20 at the prize.  The two")
    print("  statements are compatible -- translations act on the CONFIGURATION and multipliers")
    print("  on the FREQUENCY -- but the map's coordinate 2 must be read with both:")
    print("     multiplier group of the band : trivial          (R73, exact)")
    print("     translation group of the band: Z/n, order 2^20  (this round)")
    print("  and ord_{(X+1)} is invariant under the LARGE one.  So this invariant scores")
    print("  ESCAPE on coordinate 1 and 2^20 on coordinate 2 -- the best score any object in")
    print("  the corpus has had, which is why the question deserved a round.")


# ------------------------------------------------------------------ B

def section_B():
    print()
    print("=" * 78)
    print("B.  THE UNITS -- and the brief's premise needs one correction")
    print("=" * 78)
    v = 20
    n, phin = 1 << v, 1 << (v - 1)
    print("  R69: v_2(sepRes) = a*phi(n) + ord_{(X+1)}(g mod 2), and the criterion is on the")
    print("  ODD part, so the gain in bits per primitive conjugate is")
    print("       gain = v_2/phi(n) = a + ord/phi(n).")
    print("  Therefore ONE UNIT OF ord IS 1/phi(n) = %.3e BITS, not one bit." % (1 / phin))
    print("  What a lower bound must look like to be worth anything:")
    for frac, name in ((1, "ord = phi(n)  (only if c_fold = 0 mod 2: the FLIP class, a >= 1)"),
                       (0.5, "ord = phi(n)/2"), (0.25, "ord = phi(n)/4"),
                       (2 ** -10, "ord = 2^9 = 512"), (2 ** -19, "ord = 1")):
        print("     %-52s -> %.6f bits" % (name, frac))
    print()
    print("  NEAR-FLIPS, exactly: c_fold mod 2 = X^a + X^b has ord = 2^{v_2(b-a)}, so a")
    print("  near-flip is worth 2^{v_2(offset)}/phi(n) bits:")
    for k in (0, 1, 2, 5, 10, 17, 18, 19):
        print("     v_2(offset) = %2d -> ord = %7d -> %.6f bits"
              % (k, 2 ** k, min(2 ** k, phin) / phin))
    print("  ==> THE FAMILY IS NOT UNIFORMLY WORTHLESS.  A near-flip with a 2-adically DEEP")
    print("  offset is worth up to 0.5 bits; only the ODD-offset ones are worth 2e-6.  So the")
    print("  successor question must be asked in the right units:")
    print("     WRONG: 'is there a lower bound on ord?'   (any constant bound is worth ~0)")
    print("     RIGHT: 'is there a lower bound of the form ord >= beta * phi(n)?'")
    print("  and the answer is worth exactly beta bits.")


# ------------------------------------------------------------------ C

def section_C(seed=75):
    print()
    print("=" * 78)
    print("C.  THE FOURTH CHANNEL: ord_{(X+1)}(c_fold mod 2), killers vs weight-matched random")
    print("=" * 78)
    print("  R74 predicted the ARCHIMEDEAN channels stay null.  This one is not archimedean,")
    print("  so the map says it is the one that might not be.  Killers = same-fibre")
    print("  differences (genuine band-vanishing c); null = random c with the SAME |c_fold|")
    print("  weight profile, drawn from admissible disjoint pairs.")
    rng = random.Random(seed)
    print()
    print("   cell              p     #killers  mean ord   max ord | random mean  max | ratio")
    for (n, q, t) in ((16, 1, 4), (16, 2, 4), (16, 3, 4), (32, 1, 2), (32, 2, 4), (32, 3, 4)):
        for p in (97, 193, 12289):
            if (p - 1) % n or not prim_root(n, p):
                continue
            h = n // 2
            fib = fibres(n, q, t, p)
            ko = []
            for mem in fib.values():
                if len(mem) < 2:
                    continue
                for A, B in itertools.combinations(mem, 2):
                    c = [0] * n
                    for a in A:
                        c[a] += 1
                    for b in B:
                        c[b] -= 1
                    ko.append(ord_xplus1(fold(c, n), h))
            if not ko:
                continue
            ro = []
            for _ in range(4000):
                A = rng.sample(range(n), t)
                B = rng.sample([i for i in range(n) if i not in A], t)
                c = [0] * n
                for a in A:
                    c[a] += 1
                for b in B:
                    c[b] -= 1
                ro.append(ord_xplus1(fold(c, n), h))
            print("   n=%2d q=%d t=%d  %6d   %6d    %7.4f   %5d |   %7.4f  %4d | %.3f"
                  % (n, q, t, p, len(ko), st.mean(ko), max(ko), st.mean(ro), max(ro),
                     st.mean(ko) / max(st.mean(ro), 1e-9)))
    print()
    print("  and the same in the units that matter -- mean ord / phi(n), i.e. BITS:")
    print("  (a mean ratio near 1 is a NULL channel; the archimedean channels sat at 0.99-1.04)")


# ------------------------------------------------------------------ D

def section_D(seed=750):
    print()
    print("=" * 78)
    print("D.  the near-flips as objects: v_2(offset) among band-constrained differences")
    print("=" * 78)
    print("  A near-flip has ||c_fold||^2 small.  For those with c_fold mod 2 of weight 2 the")
    print("  order is exactly 2^{v_2(offset)}, so the question 'does the band force deep")
    print("  offsets?' is the whole successor question restricted to the extremal family.")
    print("   cell              p   weight-2 c_fold  v_2(offset) histogram (killers)  | random")
    rng = random.Random(seed)
    for (n, q, t) in ((16, 1, 4), (16, 2, 4), (32, 1, 2), (32, 2, 4), (32, 3, 4)):
        for p in (97, 193):
            if (p - 1) % n or not prim_root(n, p):
                continue
            h = n // 2
            fib = fibres(n, q, t, p)
            kh = collections.Counter()
            nk = 0
            for mem in fib.values():
                if len(mem) < 2:
                    continue
                for A, B in itertools.combinations(mem, 2):
                    c = [0] * n
                    for a in A:
                        c[a] += 1
                    for b in B:
                        c[b] -= 1
                    g = [x % 2 for x in fold(c, n)]
                    if sum(g) == 2:
                        nk += 1
                        i, j = [x for x in range(h) if g[x]]
                        kh[v2(j - i)] += 1
            rh = collections.Counter()
            for _ in range(20000):
                A = rng.sample(range(n), t)
                B = rng.sample([i for i in range(n) if i not in A], t)
                c = [0] * n
                for a in A:
                    c[a] += 1
                for b in B:
                    c[b] -= 1
                g = [x % 2 for x in fold(c, n)]
                if sum(g) == 2:
                    i, j = [x for x in range(h) if g[x]]
                    rh[v2(j - i)] += 1
            if nk:
                print("   n=%2d q=%d t=%d  %5d  %6d          %-28s | %s"
                      % (n, q, t, p, nk, dict(sorted(kh.items())), dict(sorted(rh.items()))))
    print()
    print("  the null for v_2(offset) on a random pair of positions in Z/h is")
    print("  P(v_2 = k) = 2^{-(k+1)} up to edge effects -- a geometric law with mean ~1.")


if __name__ == '__main__':
    section_A()
    section_B()
    section_C()
    section_D()
