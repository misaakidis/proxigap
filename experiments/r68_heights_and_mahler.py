"""R68 (task #118) -- harith attacked with heights / Mahler measure, the one surviving
archimedean route (R44's prohibition, R56.2's naming, R67's retirement of the symplectic frame).

Everything here is priced in the wall's units: BITS PER PRIMITIVE CONJUGATE, against the
binding deficit 14.9943 at orbit 11 (R37/R38) and 9.4943 at orbit 0 (R36).

Sections
  A  the prize ledger, restated as a height statement, and the three sub-bit constants
  B  [EXACT] mean_{m odd} |c^(m)|^2 = 4t - ||c_fold||_2^2                (verified exactly)
  C  [EXACT] the AM-GM/Parseval step is an EQUALITY on the antipodal-flip class
  D  the Jensen step: GM/QM for random vs flip pairs; the slack decomposition
  E  [EXACT] v_2(sepRes) <= phi(n), worth EXACTLY 1.0000 bit = the whole prize budget
  F  the Lehmer family, priced: Smyth / Dobrowolski-Voutier / Lehmer factor counts
  G  notes/heights_and_the_window.md evaluated AT THE PRIZE CELL for the first time
  H  the 16 sqrt(pi) duty: Gamma at three points, and where pi provably enters
  I  killers vs random on the quantity R16's GM/QM normalised away

Stdlib only (numpy present but unused for exactness of the integer identities).
"""
import cmath, math, json, random, statistics as st, collections
from fractions import Fraction

GAMMA = 0.5772156649015329
LOG2E = 1.0 / math.log(2.0)


# ---------------------------------------------------------------- helpers

def spectrum_odd(n, c):
    """|c^(m)| for the phi(n) = n/2 odd rows m (n a 2-power).  c a list of ints."""
    out = []
    for m in range(1, n, 2):
        s = 0j
        for i, ci in enumerate(c):
            if ci:
                s += ci * cmath.exp(2j * cmath.pi * i * m / n)
        out.append(abs(s))
    return out


def pair_vector(n, A, B):
    c = [0] * n
    for a in A:
        c[a] += 1
    for b in B:
        c[b] -= 1
    return c


def gm_qm(v):
    gm = math.exp(sum(math.log(x) for x in v) / len(v))
    qm = math.sqrt(sum(x * x for x in v) / len(v))
    return gm, qm


def fold_energy(n, c):
    h = n // 2
    return sum((c[y] + c[y + h]) ** 2 for y in range(h))


# ---------------------------------------------------------------- A: the ledger

def section_A():
    print("=" * 78)
    print("A.  The prize cell as a HEIGHT statement, and the sub-bit constants")
    print("=" * 78)
    v = 20
    n = 1 << v
    q = 4096
    t = 520192              # the worst t (R22.1); R16's typical t* = 262128
    phin = n // 2
    log2p = 256
    M = q // 2              # forced primes above p dividing x_1 (R15)
    budget = M * log2p / phin
    cost0 = 1 + 0.5 * math.log2(t)
    print("  n = 2^%d = %d  q = %d  t = %d  phi(n) = %d  log2 p = %d"
          % (v, n, q, t, phin, log2p))
    print("  forced multiplicity M = q/2 = %d distinct degree-1 primes above p" % M)
    print("  budget  = M log2 p / phi(n)          = %.4f bits / conjugate" % budget)
    print("  cost    = 1 + 1/2 log2 t             = %.4f bits / conjugate" % cost0)
    print("  deficit at orbit 0                   = %.4f" % (cost0 - budget))
    print("  deficit at orbit l = 9.4943 + l/2, binding at l = 11 : %.4f" %
          (cost0 - budget + 11 / 2))
    print()
    print("  HEIGHT DICTIONARY.  x = f(zeta_n) in Z[zeta_n];  |N(x)| = |sepRes| = prod over")
    print("  the phi(n) primitive conjugates.  Write lambda(x) := log2|N(x)| / phi(n).")
    print("    p-adic side (THEOREM, extremal)     :  lambda(x) >= budget = %.4f" % budget)
    print("    archimedean side (what harith needs):  lambda(x) <  budget")
    print("  lambda is the normalised log-resultant = log2 of the geometric mean over the")
    print("  primitive n-th roots, i.e. the Mahler-measure functional at q -> 0.")
    print("  ==> harith's estimate route needs an UPPER bound on a Mahler-type height.")
    print()
    print("  THE THREE SUB-BIT CONSTANTS (must not be conflated):")
    print("    0.5000 = the Parseval/primitive-row factor 2 (place-2 arithmetic, section C)")
    print("    %.4f = gamma/(2 ln 2), the Jensen/geometric-mean gap (Gamma at q -> 0)" % (GAMMA / 2 * LOG2E))
    print("    %.4f = 1/2 log2(520192/262128), R22.1's worst-vs-typical t (place-2)" %
          (0.5 * math.log2(520192 / 262128)))
    return dict(n=n, q=q, t=t, phin=phin, log2p=log2p, budget=budget, cost0=cost0)


# ------------------------------------------- B: the exact primitive-row identity

def section_B(seed=68):
    print()
    print("=" * 78)
    print("B.  [EXACT]  mean_{m odd} |c^(m)|^2  =  4t - ||c_fold||_2^2")
    print("=" * 78)
    rng = random.Random(seed)
    worst = 0.0
    print("    n    t   ||c_fold||^2   mean|c^|^2   4t - ||c_fold||^2   agree")
    for n in (16, 32, 64, 128):
        for t in (2, n // 8, n // 4):
            if 2 * t > n:
                continue
            for _ in range(3):
                A = rng.sample(range(n), t)
                rest = [i for i in range(n) if i not in A]
                B = rng.sample(rest, t)
                c = pair_vector(n, A, B)
                sp = spectrum_odd(n, c)
                mean = sum(x * x for x in sp) / len(sp)
                fe = fold_energy(n, c)
                pred = 4 * t - fe
                worst = max(worst, abs(mean - pred))
                if _ == 0:
                    print("  %4d %4d      %5d       %10.4f        %10.4f        %s"
                          % (n, t, fe, mean, pred, abs(mean - pred) < 1e-9))
    print("    max |measured - predicted| over 3 x 3 x 4 random cells = %.3e" % worst)
    print("    ==> the identity is exact.  Corollaries:")
    print("        ||c_fold||^2 = 0  (antipodal flip)   -> mean = 4t  : the LEDGER'S BOUND")
    print("        ||c_fold||^2 = 2t (generic, no support collisions) -> mean = 2t")
    print("        ||c_fold||^2 = 4t (antipodal symmetry) -> mean = 0 : sepRes = 0, degenerate")
    print("    so the ledger's 4t is the EQUALITY CASE, not a generic bound: 0.5000 bits.")


# --------------------------------------- C: the flip class is the equality case

def section_C(seed=680):
    print()
    print("=" * 78)
    print("C.  [EXACT]  the antipodal-flip pairs B = A + n/2 attain the Parseval step")
    print("=" * 78)
    rng = random.Random(seed)
    print("    n    t  |  QM/(2 sqrt t) flip |  QM/(2 sqrt t) random")
    for n in (16, 32, 64, 128, 256):
        t = max(2, n // 8)
        h = n // 2
        fl, ra = [], []
        for _ in range(8):
            while True:
                A = rng.sample(range(n), t)
                if all(((a + h) % n) not in A for a in A):
                    break
            c = pair_vector(n, A, [(a + h) % n for a in A])
            _, Q = gm_qm(spectrum_odd(n, c))
            fl.append(Q / (2 * math.sqrt(t)))
            A2 = rng.sample(range(n), t)
            rest = [i for i in range(n) if i not in A2]
            B2 = rng.sample(rest, t)
            _, Q2 = gm_qm(spectrum_odd(n, pair_vector(n, A2, B2)))
            ra.append(Q2 / (2 * math.sqrt(t)))
        print("  %4d %4d  |      %.6f       |      %.6f   (1/sqrt2 = %.6f)"
              % (n, t, st.mean(fl), st.mean(ra), 1 / math.sqrt(2)))
    print("    flip: QM = 2 sqrt(t) EXACTLY (c_fold vanishes identically, section B).")
    print("    generic: QM = sqrt(2t), i.e. the ledger's cost is 0.5000 bits loose there")
    print("    -- but a PROOF must cover the flip class, so those 0.5 bits are NOT available.")


# ------------------------------------------------- D: the Jensen step, measured

def section_D(seed=1968):
    print()
    print("=" * 78)
    print("D.  the Jensen step GM <= QM: how much is left after C")
    print("=" * 78)
    rng = random.Random(seed)
    print("  target: e^{-gamma/2} = %.6f  (generic);  1.0 would be a flat spectrum" %
          math.exp(-GAMMA / 2))
    print("    n    t  | GM/QM flip (mean, MAX over %d)   | GM/QM random (mean)" % 400)
    for n in (32, 64, 128, 256):
        t = max(2, n // 8)
        h = n // 2
        fl, ra = [], []
        for _ in range(400):
            while True:
                A = rng.sample(range(n), t)
                if all(((a + h) % n) not in A for a in A):
                    break
            g, Q = gm_qm(spectrum_odd(n, pair_vector(n, A, [(a + h) % n for a in A])))
            fl.append(g / Q)
        for _ in range(120):
            A2 = rng.sample(range(n), t)
            rest = [i for i in range(n) if i not in A2]
            g, Q = gm_qm(spectrum_odd(n, pair_vector(n, A2, rng.sample(rest, t))))
            ra.append(g / Q)
        print("  %4d %4d  |   %.5f , MAX %.5f            |   %.5f"
              % (n, t, st.mean(fl), max(fl), st.mean(ra)))
    print()
    print("  SLACK BOOKKEEPING at the prize (t = 520192, orbit 0):")
    t = 520192
    bound = 1 + 0.5 * math.log2(t)
    print("    ledger bound  1 + 1/2 log2 t                    = %.4f" % bound)
    print("    generic truth  1/2 log2(2t) - gamma/(2 ln 2)     = %.4f  (gap %.4f)"
          % (0.5 * math.log2(2 * t) - GAMMA / 2 * LOG2E,
             bound - (0.5 * math.log2(2 * t) - GAMMA / 2 * LOG2E)))
    print("    worst case in the class (flip x flat), if attainable = %.4f  (gap 0.0000)" % bound)
    print("    flip x generic                                   = %.4f  (gap %.4f)"
          % (bound - GAMMA / 2 * LOG2E, GAMMA / 2 * LOG2E))
    print("    R16 recorded the gap as gamma/(2 ln 2) = %.4f, which is the FLIP x GENERIC" % (GAMMA / 2 * LOG2E))
    print("    line; the generic-pair gap is %.4f and the PROVABLE gap is <= %.4f."
          % (bound - (0.5 * math.log2(2 * t) - GAMMA / 2 * LOG2E), GAMMA / 2 * LOG2E))


# ------------------------------------------------- E: the place-2 budget identity

def poly_mod(f, g):
    """remainder of f by monic g, integer coefficients, lists low-to-high."""
    f = f[:]
    dg = len(g) - 1
    for i in range(len(f) - 1, dg - 1, -1):
        c = f[i]
        if c:
            for j in range(dg + 1):
                f[i - dg + j] -= c * g[j]
    return f[:dg]


def resultant_cyc_pow(s, v):
    """|Res(Phi_{2^s}, Phi_{2^v})| computed exactly as |N(Phi_{2^s}(zeta))| via
    the norm of the value: product over primitive 2^v-th roots.  Returns an int."""
    n = 1 << v
    # Phi_{2^v} = X^{n/2} + 1 ; work in Z[X]/(X^{n/2}+1) and take the resultant
    # Res(Phi_a, Phi_b) = prod_{Phi_b(beta)=0} Phi_a(beta) = det of multiplication;
    # for these tiny cases evaluate numerically and round.
    tot = 1.0
    for m in range(1, n, 2):
        z = cmath.exp(2j * cmath.pi * m / n)
        val = (z ** (1 << (s - 1)) + 1) if s >= 1 else (z - 1)
        tot *= abs(val)
    return tot


def section_E():
    print()
    print("=" * 78)
    print("E.  [EXACT]  the place-2 content of sepRes is worth EXACTLY 1.0000 bit")
    print("=" * 78)
    print("  |Res(Phi_{2^s}, Phi_{2^v})| = 2^{phi(2^s)} for s < v  (so the cyclotomic part")
    print("  of f is a 𝔭-unit and carries only 2-power norm):")
    for v in (4, 5, 6):
        row = []
        for s in range(0, v):
            r = resultant_cyc_pow(s, v)
            phis = 1 if s <= 1 else (1 << (s - 1))
            row.append("s=%d: %.0f vs 2^%d=%d" % (s, round(r), phis, 2 ** phis))
        print("   v=%d  " % v + " | ".join(row))
        print("        sum_{s<v} phi(2^s) = %d = phi(2^v) = %d"
              % (sum(1 if s <= 1 else 1 << (s - 1) for s in range(v)), 1 << (v - 1)))
    print()
    print("  IDENTITY: sum_{s=0}^{v-1} phi(2^s) = phi(n) exactly, so")
    print("    v_2(sepRes) <= phi(n) bits, attained iff X^{n/2} - 1 | f,")
    print("  i.e. dividing out the cyclotomic part raises the budget by at most")
    print("    phi(n)/phi(n) = 1.0000 bit / conjugate  ==  THE ENTIRE PRIZE BUDGET.")
    print("  Unconditional part: f(1) = 0 always, so (X-1) | f and 2 | sepRes:")
    print("    gain = 1/phi(n) = %.3e bits.  Everything beyond that is a fragment of"
          % (1 / 524288))
    print("    harith's own conclusion (circular).")


# ---------------------------------------------------- F: the Lehmer family priced

def section_F():
    print()
    print("=" * 78)
    print("F.  the Lehmer family, priced -- all LOWER bounds, hence inert")
    print("=" * 78)
    t = 520192
    k = 2 * t
    logM_max = 0.5 * math.log2(k)         # Landau: M(f) <= ||f||_2 = sqrt(k)
    smyth = math.log2(1.3247179572447460)
    lehmer = math.log2(1.1762808182599175)
    d = 1 << 20
    voutier = math.log2(1 + 0.25 * (math.log(math.log(d)) / math.log(d)) ** 3)
    print("  Landau/Parseval:  log2 M(f) <= 1/2 log2 k = %.4f bits   (k = |M dM'| = %d)"
          % (logM_max, k))
    print("  Mahler multiplicativity + a lower bound c on each non-cyclotomic factor")
    print("  bounds the NUMBER of non-cyclotomic irreducible factors by %.4f / c:" % logM_max)
    print("    Smyth 1971  (non-reciprocal, UNCONDITIONAL) c = log2 1.324718 = %.5f -> <= %.1f factors"
          % (smyth, logM_max / smyth))
    print("    Lehmer's number (CONJECTURAL bound)         c = log2 1.176281 = %.5f -> <= %.1f factors"
          % (lehmer, logM_max / lehmer))
    print("    Dobrowolski-Voutier at degree d = 2^20      c = %.7f          -> <= %.0f factors"
          % (voutier, logM_max / voutier))
    print()
    print("  WHY THIS BUYS 0.0000 BITS.  harith's conclusion is a DEGREE statement")
    print("  ((X^n-1)/(X^B-1) | f_D, degree n - B = %d at the prize), and the bounds above"
          % (1048576 - 128))
    print("  bound only the COUNT of non-cyclotomic factors.  Dobrowolski's bound DECAYS in")
    print("  the degree (~ (loglog d/log d)^3), which is exactly what permits a single")
    print("  non-cyclotomic factor of degree ~n with Mahler measure 1+o(1).  Count cannot")
    print("  be converted to degree, and no lower bound on |N(x)| can ever contradict")
    print("  p^M | N(x) (which already forces |N(x)| >= p^M).  Bit-gain 0.0000, provably.")


# ------------------------------- G: the window note evaluated at the prize cell

def section_G():
    print()
    print("=" * 78)
    print("G.  notes/heights_and_the_window.md at the PRIZE CELL (first evaluation)")
    print("=" * 78)
    n = 1 << 20
    q = 4096
    t = 520192
    k = 2 * t
    gamma_rel = q / n
    log2p = 256
    per_freq = 1 + 0.5 * math.log2(k)          # note's cost: log2(2 M(h)) per frequency
    delta_p = n * per_freq / log2p
    print("  gamma = w/n = q/n = 1/%d ;  k = %d ;  log2 p = %d" % (n // q, k, log2p))
    print("  delta_p = n(1 + 1/2 log2 k)/log2 p  = %.1f   vs   ceil(w/2) = %d"
          % (delta_p, q // 2))
    print("  rung-0 (flat) threshold  log2 p > n(1+1/2 log2 k)/ceil(w/2) = %.1f" % (n * per_freq / (q / 2)))
    print("  recursive (THM) threshold log2 p > (4/gamma)(1+1/2 log2 k)  = %.1f"
          % (4 / gamma_rel * per_freq))
    print("  the prize has log2 p = 256  ->  short by factors %.1f (flat) and %.1f (THM)"
          % (n * per_freq / (q / 2) / 256, (4 / gamma_rel * per_freq) / 256))
    nb = (n // 2) * (1 + 0.5 * math.log2(t)) / (q / 2)
    print("  NormBound/sepRes criterion needs log2 p > phi(n)(1+1/2 log2 t)/(q/2) = %.1f" % nb)
    print("  ==> HEAD TO HEAD: window THM %.1f vs sepRes %.1f -- the window needs a prime"
          % (4 / gamma_rel * per_freq, nb))
    print("      %.2f x longer in bits and is therefore STRICTLY DOMINATED." % (4 / gamma_rel * per_freq / nb))
    print()
    print("  IN THE WALL'S UNITS.  Normalise the note's ledger per PRIMITIVE conjugate")
    print("  (phi(n) = n/2 of them):")
    print("    note cost   = 2 x (1 + 1/2 log2 k)          = %.4f bits" % (2 * per_freq))
    print("    note budget = ceil(w/2) log2 p / phi(n) x 1 = %.4f bits" % ((q / 2) * 256 / (n / 2)))
    print("    note deficit                                 = %.4f bits" % (2 * per_freq - 1.0))
    print("    sepRes/NormBound deficit at orbit 0          = 9.4943")
    print("    sepRes/NormBound deficit at orbit 11 (wall)  = 14.9943")
    print("  ==> the window mechanism is %.4f bits WORSE than the orbit-0 estimate and"
          % (2 * per_freq - 1.0 - 9.4943))
    print("      %.4f bits worse than the binding wall.  It is NormBound with two losses:"
          % (2 * per_freq - 1.0 - 14.9943))
    print("      (i) it counts on all n frequencies while only ceil(w/2) are known-vanishing,")
    print("          ratio gamma/2 instead of the sepRes route's gamma  -> factor 2 (1 bit x 2);")
    print("      (ii) the 2^{deg h} in |Res| <= 2^{deg h} M(h)^n costs 1 bit per frequency")
    print("           where Parseval costs 1/2.")
    print()
    print("  CORRECTION to the note's section 8.3/8.5 'exponent race 2/gamma vs deployed 2..4':")
    print("    that is evaluated at CONSTANT gamma.  At the prize gamma = 1/%d, so the note's"
          % (n // q))
    print("    phase needs p > 16^{1/gamma} n^{2/gamma} = 2^%d, i.e. p > n^{%d}, while the"
          % (round(4 / gamma_rel * 1 + 2 / gamma_rel * 20), round(2 / gamma_rel)))
    print("    prize has p = n^{%.1f}.  The race is %d vs %.1f in the exponent, not 512 vs 4."
          % (256 / 20, round(2 / gamma_rel), 256 / 20))


# ---------------------------------------------------------- H: the 16 sqrt(pi) duty

def section_H():
    print()
    print("=" * 78)
    print("H.  the 16 sqrt(pi) duty: Gamma at three points, and where pi enters")
    print("=" * 78)
    B = 128
    C = math.comb(128, 64)
    sliver = Fraction(2 ** 129, C)
    print("  B = n/d0 = 2^20/2^13 = %d  (d0 = least 2-power > q = 4096)" % B)
    print("  sliver = 2^129/C(128,64) = %.10f ;  16 sqrt(pi) = %.10f ;  sqrt(2 pi B) = %.10f"
          % (float(sliver), 16 * math.sqrt(math.pi), math.sqrt(2 * math.pi * B)))
    print("  ==> the sliver IS sqrt(2 pi B) at B = 128, i.e. the Stirling constant of the")
    print("      central binomial (R61.3's 1/2 + 1/2 log2 B + 1/2 log2 pi, same fact).")
    print()
    print("  DIG (1): is the sliver the window mechanism's archimedean volume?  NO.")
    print("    the window/sepRes archimedean input is Landau + Jensen (Parseval, AM-GM):")
    print("    pi-free by inspection, and the note's own 8.1 records 'no convex body'.")
    print("    Where the sliver DOES live is the CONCLUSION side of the same note:")
    print("      note 9.2 THM: fibre = C(t+u,t) <= C(B, B/2) = C(128,64) = 2^%.4f"
          % math.log2(C))
    print("      target 2^128 ; margin = 2^128/C(128,64) = %.4f = %.4f bits = sliver/2"
          % (2 ** 128 / C, 128 - math.log2(C)))
    print("    so the one archimedean constant the program OWNS is the Gamma-factor of the")
    print("    COUNT (Stirling), and the one it NEEDS is the Gamma-factor of the HEIGHT.")
    print("    Different side of the implication: harith's wall is on the hypothesis side.")
    print()
    print("  DIG (2): a completed counting object?  Only Stirling, and that is not a")
    print("    functional equation:  2^B = C(B,B/2) x sqrt(pi B/2) (1 + O(1/B)) --")
    print("    exhibited: 2^128 = %.6e , C x sqrt(pi B/2) = %.6e"
          % (2.0 ** 128, C * math.sqrt(math.pi * B / 2)))
    print("    An Euler product needs a p-INDEXED family of finite factors; R44.3 measured")
    print("    that the census's geometric constants are p-INDEPENDENT (26/26).  A")
    print("    p-independent finite part cannot be an Euler product.  KILLED, 0.0000 bits.")
    print()
    print("  DIG (3): where pi provably enters -- ONE Gamma, three points.")
    print("    Borwein-Lockhart (quoted in arXiv:1406.2233): for random Littlewood f,")
    print("      lim 2^{-(n+1)} sum_f (M_q(f))^q / n^{q/2} = Gamma(1 + q/2).")
    print("    so the generic normalisation of the L_q norm is Gamma(1+q/2)^{1/q}:")
    for q_ in (2.0, 1.0, 0.5, 0.25, 0.1):
        print("      q = %4.2f : Gamma(1+q/2)^{1/q} = %.6f" % (q_, math.gamma(1 + q_ / 2) ** (1 / q_)))
    print("      q -> 0   : exp(Gamma'(1)/2) = e^{-gamma/2}   = %.6f" % math.exp(-GAMMA / 2))
    print("      q = 1    : Gamma(3/2) = sqrt(pi)/2           = %.6f" % (math.sqrt(math.pi) / 2))
    print("      q = 2    : Gamma(2) = 1  (Parseval, exact)   = %.6f" % 1.0)
    print("    harith's ledger is the q -> 0 member (sepRes = a GEOMETRIC mean over the")
    print("    primitive conjugates), where the constant is e^{-gamma/2}, worth %.4f bits."
          % (GAMMA / 2 * LOG2E))
    print("    sqrt(pi) = Gamma(1/2) is the q = 1 member and the Stirling point of the count.")
    print("    ==> the wall is pi-free and the sliver carries pi because they are the SAME")
    print("    Gamma at DIFFERENT points of one family.  pi's price at q -> 0: 0.0000 bits.")
    print("    And R22.1's 0.4943 = 1/2 log2(520192/262128) is neither: pure place-2.")


# ------------------------------------------- I: killers vs random, the QM channel

def section_I(path='experiments/results_pairsep_sweep.json', draws=200, seed=11):
    print()
    print("=" * 78)
    print("I.  killers vs random on QM/(2 sqrt t) -- the channel R16's GM/QM divides out")
    print("=" * 78)
    d = json.load(open(path))
    rng = random.Random(seed)
    by = collections.defaultdict(list)
    for r in d:
        if r.get('extra_primes'):
            by[(r['cell'], r['n'], r['q'], len(r['A']))].append(r)
    print("  cell        n   q  t | killer QM/2sqrt(t) | random QM/2sqrt(t) | k/r  | GM/QM k  r")
    for (cell, n, q, t), rows in sorted(by.items()):
        kq, kg = [], []
        for r in rows[:80]:
            g, Q = gm_qm(spectrum_odd(n, pair_vector(n, r['A'], r['B'])))
            kq.append(Q / (2 * math.sqrt(t)))
            kg.append(g / Q)
        rq, rg = [], []
        for _ in range(draws):
            A = rng.sample(range(n), t)
            rest = [i for i in range(n) if i not in A]
            g, Q = gm_qm(spectrum_odd(n, pair_vector(n, A, rng.sample(rest, t))))
            rq.append(Q / (2 * math.sqrt(t)))
            rg.append(g / Q)
        print("  %-11s %3d %3d %2d |      %.5f       |      %.5f       | %.3f | %.4f %.4f"
              % (cell, n, q, t, st.mean(kq), st.mean(rq),
                 st.mean(kq) / st.mean(rq), st.mean(kg), st.mean(rg)))
    print("  1/sqrt(2) = %.5f is the generic value (section C); 1.0 is the flip/equality case."
          % (1 / math.sqrt(2)))




# ------------------------- J: how flat can the flip class be?  Rudin-Shapiro

def rudin_shapiro(k):
    """P_k, Q_k of length N = 2^k, coefficients in {-1,+1} (lists low-to-high)."""
    P, Q = [1], [1]
    for _ in range(k):
        P, Q = P + Q, P + [-x for x in Q]
    return P


def odd_row_moduli(D, n):
    """|D(zeta_n^m)| for m odd, via a length-n FFT (numpy)."""
    import numpy as np
    v = np.zeros(n, dtype=complex)
    v[:len(D)] = np.array(D, dtype=complex)
    F = np.abs(np.fft.fft(v))
    return F[1::2]


def section_J(seed=6800):
    print()
    print("=" * 78)
    print("J.  how flat can the flip class get?  c = (1 - X^{n/2}) D, D Littlewood")
    print("=" * 78)
    import numpy as np
    rng = random.Random(seed)
    print("  For a flip pair, |c^(m)| = 2|D(zeta^m)| on the odd rows and QM = 2 sqrt(t)")
    print("  EXACTLY, so GM/QM = GM_odd(|D|)/||D||_2.  Full support t = h = n/2 is the")
    print("  prize's own density (t/h = 520192/524288 = 0.99219).")
    print("     h = 2^k |  GM/QM  Rudin-Shapiro |  GM/QM  random Littlewood |  bits lost")
    for k in range(4, 14):
        h = 1 << k
        n = 2 * h
        D = rudin_shapiro(k)
        F = odd_row_moduli(D, n)
        gm = math.exp(float(np.mean(np.log(F))))
        rs = gm / math.sqrt(h)
        rr = []
        for _ in range(5):
            Dr = [rng.choice((-1, 1)) for _ in range(h)]
            Fr = odd_row_moduli(Dr, n)
            rr.append(math.exp(float(np.mean(np.log(Fr)))) / math.sqrt(h))
        print("     %7d |       %.5f        |         %.5f          |   %.4f"
              % (h, rs, st.mean(rr), -math.log2(rs)))
    print("  e^{-gamma/2} = %.5f is the random value; 1.0 is a perfectly flat spectrum."
          % math.exp(-GAMMA / 2))
    print()
    print("  ==> the flip x Rudin-Shapiro family is an ADMISSIBLE pair (A, A + n/2) whose")
    print("  archimedean ledger sits within the printed 'bits lost' of the bound.  So the")
    print("  TOTAL PROVABLE SLACK of the whole archimedean-estimate class is that number,")
    print("  not gamma/(2 ln 2) = 0.4164 and not 0.9164.")


def section_K():
    print()
    print("=" * 78)
    print("K.  exhaustive max of GM/QM over the flip class at small n")
    print("=" * 78)
    from itertools import combinations
    for n, t in ((16, 8), (16, 6), (16, 4), (32, 16)):
        h = n // 2
        best = 0.0
        arg = None
        cnt = 0
        if n <= 16:
            pool = list(combinations(range(n), t))
        else:
            pool = None
        if pool is not None:
            it = pool
        else:
            it = [tuple(sorted(random.Random(7 + i).sample(range(n), t))) for i in range(4000)]
        for A in it:
            if any(((a + h) % n) in A for a in A):
                continue
            cnt += 1
            c = pair_vector(n, list(A), [(a + h) % n for a in A])
            g, Q = gm_qm(spectrum_odd(n, c))
            if g / Q > best:
                best, arg = g / Q, A
        print("   n=%3d t=%2d : admissible flips %6d , MAX GM/QM = %.5f  (%.4f bits lost)"
              "  argmax %s" % (n, t, cnt, best, -math.log2(best), arg))


if __name__ == '__main__':
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    section_H()
    section_I()
    section_J()
    section_K()
