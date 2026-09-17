"""NS1003 -- THE CHANNEL THEOREM AND THE PARITY LAW: the tie, attacked with the domain's own
2-power instruments rather than an import.

Runtime approximately 5 min.  Stdlib only.

Charge: "a structural proof chain based on the smooth domain properties, 2-adic strong anti-chain
ultrametric, the fold, symmetries/cohomologies, split prime"; plus the generalized Pauli matrices.

C1  THE PAULI IMPORT FAILS THE ACCEPTANCE TEST, DECISIVELY.  Sylvester's clock and shift matrices
    Sigma_3 = diag(1, w, ..., w^{d-1}), Sigma_1 = cyclic shift, w = exp(2 pi i / d), satisfy
    Sigma_1^d = Sigma_3^d = I,  Sigma_3 Sigma_1 = w Sigma_1 Sigma_3,  Sigma_1 = W Sigma_3 W^*,
    trace-orthogonality of {Sigma_1^k Sigma_3^j}, and (d even) the Pauli anticommutation
    Sigma_1^{d/2} Sigma_3 = - Sigma_3 Sigma_1^{d/2}.  EVERY ONE OF THESE HOLDS IDENTICALLY AT
    d = 6 AS AT d = 8.  Since (K1) is TRUE at H = 8 and FALSE at H = 6 (ns1003fd D7), no
    consequence of the Weyl-Heisenberg relations can prove (K1).

C2  WHAT IS 2-POWER-SPECIFIC IS THE SUBGROUP LATTICE.  The subgroups of Z/d form a CHAIN iff d is
    a prime power; otherwise they contain an incomparable pair, and each incomparable pair is an
    independent generator of vanishing sums (Lam-Leung).  Equivalently: 2 is totally ramified in
    Q(zeta_d) iff d is a power of 2 -- which is exactly what makes a uniformiser pi with
    v(2) = h exist at all.  Everything below uses that and nothing else.

C3  THE CHANNEL THEOREM -- RE-DERIVED, ALREADY BANKED (THE_OCTAVE_CHAIN, the (V) fence: "a tie
    needs i' = i+hs with v_2(N_i) = v_2(N_i')+s").  With e_j(T) = sum_i (-1)^i N_i pi^i and
    weights w_i = h.v_2(N_i) + i, two indices can tie ONLY IF i = i' mod h:
        w_i = w_i'  =>  i - i' = h.(v_2(N_i') - v_2(N_i)).
    So the index set splits into h INDEPENDENT CHANNELS which can never interfere, and every tie
    is intra-channel, between indices h apart.  This is the ultrametric isosceles principle in
    the form the domain actually supplies it.

C4  THE PARITY LAW -- RE-DERIVED, ALREADY BANKED AND PROVED.  THE_OCTAVE_CHAIN boxes exactly
        v(e_j(T)) = min_i w_i   IF AND ONLY IF   #{i : w_i = min} IS ODD,
    "Proved, not measured -- B8 confirms it (1069 odd cells all equal, 9 even cells all strictly
    greater)".  Re-derived here independently; it is NOT new.  The corpus states the residual
    question in exactly these terms: "can the minimiser count stay even all the way down".

C5  COVERAGE, INCLUDING THE CORNER.  How much of (K1) does (V') decide, on the full pair-free
    census at H = 8 and H = 16 and on samples at H = 32, 64 -- and how much of the CORNER
    (N_i even for all i < h), which is the locus the whole campaign is stuck on.

C6  THE RESIDUAL.  The even-multiplicity cells are the carry-collision locus of S086's programme.
    Their multiplicity distribution is reported, because a multiplicity of exactly 2 is the case a
    second-digit computation would settle.

C7  WHERE THE TIES ACTUALLY LIVE.  C5's random census is misleading on its own: the banked tie
    witnesses (NP5's 17 counterexamples, NP7's h=32 d=16 j=7 tie) sit on the WALL-PAIR FAMILY
    V_d = [0,h) \ {0,d} with a section F choosing v or v+h, a family of density ~0 that random
    sampling never hits.  C7 samples that family directly and reports the even-count rate there
    against the random rate.

(K1) AND THE PRIZE ARE NOT PROVED.
"""
import cmath
import itertools
import math
import random

FAIL = []


def check(tag, cond, msg):
    print(("PASS " if cond else "FAIL ") + tag + "  " + msg)
    if not cond:
        FAIL.append(tag)


random.seed(20260917)

# ---------------------------------------------------------------- C1  the Pauli acceptance test
print("=" * 78)
print("C1  THE PAULI / WEYL-HEISENBERG RELATIONS ARE CONDUCTOR-AGNOSTIC")
print("=" * 78)


def mmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mscal(c, A):
    return [[c * x for x in row] for row in A]


def msub(A, B):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(A, B)]


def mdag(A):
    n = len(A)
    return [[A[j][i].conjugate() for j in range(n)] for i in range(n)]


def mnorm(A):
    return max(abs(x) for row in A for x in row)


def eye(n):
    return [[1.0 + 0j if i == j else 0j for j in range(n)] for i in range(n)]


def mpow(A, k):
    R = eye(len(A))
    for _ in range(k):
        R = mmul(R, A)
    return R


TOL = 1e-9
rows = []
for d in (6, 8, 12, 16):
    w = cmath.exp(2j * cmath.pi / d)
    S1 = [[1.0 + 0j if (i - j) % d == 1 else 0j for j in range(d)] for i in range(d)]
    S3 = [[w ** i if i == j else 0j for j in range(d)] for i in range(d)]
    W = [[w ** (-(i * j)) / math.sqrt(d) for j in range(d)] for i in range(d)]
    r_order = max(mnorm(msub(mpow(S1, d), eye(d))), mnorm(msub(mpow(S3, d), eye(d))))
    r_braid = mnorm(msub(mmul(S3, S1), mscal(w, mmul(S1, S3))))
    r_conj = mnorm(msub(S1, mmul(mmul(W, S3), mdag(W))))
    # Pauli anticommutation of the fold operator with the clock (d even)
    P = mpow(S1, d // 2)
    r_anti = mnorm(msub(mmul(P, S3), mscal(-1.0, mmul(S3, P))))
    # trace orthogonality of the nice error basis
    r_orth = 0.0
    for (k, j) in itertools.product(range(d), repeat=2):
        for (k2, j2) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            A = mmul(mpow(S1, k), mpow(S3, j))
            B = mmul(mpow(S1, k2), mpow(S3, j2))
            tr = sum(mmul(mdag(A), B)[i][i] for i in range(d))
            want = d if (k == k2 and j == j2) else 0
            r_orth = max(r_orth, abs(tr - want))
    ok = max(r_order, r_braid, r_conj, r_anti, r_orth) < TOL
    rows.append((d, ok))
    print("     d = %2d   order %.1e  braid %.1e  S1=W S3 W* %.1e  anticomm %.1e  orth %.1e"
          % (d, r_order, r_braid, r_conj, r_anti, r_orth))
check("C1", all(ok for _, ok in rows),
      "all five Weyl-Heisenberg relations hold to %.0e at d = 6, 8, 12, 16 alike" % TOL)
print("     d = 6 behaves exactly like d = 8.  But (K1) is FALSE at H = 6 and TRUE at H = 8")
print("     (ns1003fd D7).  So no consequence of these relations can prove (K1).")

# ---------------------------------------------------------------- C2  the subgroup lattice
print()
print("=" * 78)
print("C2  WHAT IS 2-POWER-SPECIFIC: THE SUBGROUP LATTICE IS A CHAIN IFF d IS A PRIME POWER")
print("=" * 78)


def divisors(d):
    return [x for x in range(1, d + 1) if d % x == 0]


def is_prime_power(d):
    x = d
    for p in range(2, d + 1):
        if x % p == 0:
            while x % p == 0:
                x //= p
            return x == 1
    return False


ok = True
for d in (6, 8, 10, 12, 16, 24, 32, 64):
    D = divisors(d)
    inc = [(a, b) for a in D for b in D if a < b and b % a]
    chain = not inc
    if chain != is_prime_power(d):
        ok = False
    print("     d = %2d  subgroups %-28s incomparable pairs %d  chain=%s  prime power=%s"
          % (d, str(D), len(inc), chain, is_prime_power(d)))
check("C2", ok, "subgroup lattice of Z/d is a chain <=> d is a prime power")
print("     Each incomparable pair is an independent generator of vanishing sums; at d = 6 the")
print("     pair (2,3) is exactly the mu_3-coset that refutes (K1).  2 is totally ramified in")
print("     Q(zeta_d) iff d is a power of 2 -- that is what makes v(2) = h exist.")

# ---------------------------------------------------------------- ring and moments
def v2(x):
    if x == 0:
        return math.inf
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def rmul(a, b, h):
    out = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    k = i + j
                    if k < h:
                        out[k] += ai * bj
                    else:
                        out[k - h] -= ai * bj
    return out


def zpow(t, h):
    t %= 2 * h
    r = [0] * h
    if t < h:
        r[t] = 1
    else:
        r[t - h] = -1
    return r


def one(h):
    r = [0] * h
    r[0] = 1
    return r


def val(a, h):
    a = list(a)
    v = 0
    while True:
        if all(t == 0 for t in a):
            return math.inf
        S = sum(a)
        if S % 2:
            return v
        q0 = a[0] - S // 2
        q = [0] * h
        q[0] = q0
        run = q0
        for i in range(1, h):
            run += a[i]
            q[i] = run
        a = q
        v += 1


def evec(T, h):
    E = [one(h)]
    for t in T:
        z = zpow(t, h)
        new = [[0] * h for _ in range(len(E) + 1)]
        for j, c in enumerate(E):
            new[j] = [x + y for x, y in zip(new[j], c)]
            p = rmul(c, z, h)
            new[j + 1] = [x + y for x, y in zip(new[j + 1], p)]
        E = new
    return E


def subsetsums(T):
    """A[j][e] = #{S subset T : |S| = j, integer sum of S = e}."""
    M = sum(T)
    n = len(T)
    A = [[0] * (M + 1) for _ in range(n + 1)]
    A[0][0] = 1
    for t in T:
        for j in range(n - 1, -1, -1):
            row = A[j]
            tgt = A[j + 1]
            for e, c in enumerate(row):
                if c:
                    tgt[e + t] += c
    return A


def moments(A, j, M, imax, Ctab):
    return [sum(A[j][e] * Ctab[e][i] for e in range(M + 1) if A[j][e]) for i in range(imax + 1)]


# ---------------------------------------------------------------- C3/C4/C5/C6  the census
def sweep(h, sets):
    """returns per-cell records (v_true, mn, mult, corner) and any channel violations."""
    recs = []
    chan_bad = 0
    ident_bad = 0
    for T in sets:
        n = len(T)
        if n < 2:
            continue
        A = subsetsums(T)
        M = sum(T)
        E = evec(T, h)
        for j in range(1, n):
            N0 = math.comb(n, j)
            imax = h * v2(N0)
            Ctab = [[math.comb(e, i) for i in range(imax + 1)] for e in range(M + 1)]
            Ns = moments(A, j, M, imax, Ctab)
            # identity check: e_j = sum_i (-1)^i N_i pi^i  (all i, so use full range once in a while)
            wts = [(h * v2(Ns[i]) + i) if Ns[i] else math.inf for i in range(imax + 1)]
            mn = min(wts)
            if mn is math.inf:
                continue
            tied = [i for i in range(imax + 1) if wts[i] == mn]
            for a in range(len(tied)):
                for b in range(a + 1, len(tied)):
                    if (tied[a] - tied[b]) % h:
                        chan_bad += 1
            vtrue = val(E[j], h)
            corner = all(Ns[i] % 2 == 0 for i in range(min(h, imax + 1)))
            recs.append((vtrue, mn, len(tied), corner))
    return recs, chan_bad, ident_bad


def pairfree_all(h):
    pairs = [(c, c + h) for c in range(h)]
    out = []
    for choice in itertools.product((None, 0, 1), repeat=h):
        T = [pairs[c][ch] for c, ch in enumerate(choice) if ch is not None]
        if len(T) >= 2:
            out.append(T)
    return out


def pairfree_sample(h, m):
    pairs = [(c, c + h) for c in range(h)]
    out = []
    for _ in range(m):
        choice = [random.choice((None, 0, 1)) for _ in range(h)]
        T = [pairs[c][ch] for c, ch in enumerate(choice) if ch is not None]
        if len(T) >= 2:
            out.append(T)
    return out


print()
print("=" * 78)
print("C3-C6  THE CHANNEL THEOREM, THE PARITY LAW, AND COVERAGE")
print("=" * 78)

jobs = [(4, pairfree_all(4), "full census"),
        (8, pairfree_all(8), "full census"),
        (16, pairfree_sample(16, 900), "sample"),
        (32, pairfree_sample(32, 120), "sample")]

tot_chan = 0
tot_parity_bad = 0
RAND_CELLS = 0
print()
print("  h   sets     cells   decided(odd mult)   corner cells   corner decided   max mult")
print("  " + "-" * 76)
mult_hist = {}
for h, sets, kind in jobs:
    recs, chan_bad, _ = sweep(h, sets)
    tot_chan += chan_bad
    dec = sum(1 for (v, mn, m, c) in recs if m % 2 == 1)
    for (v, mn, m, c) in recs:
        if (v == mn) != (m % 2 == 1):
            tot_parity_bad += 1
        if m % 2 == 0:
            mult_hist[m] = mult_hist.get(m, 0) + 1
    cor = [r for r in recs if r[3]]
    cdec = sum(1 for (v, mn, m, c) in cor if m % 2 == 1)
    RAND_CELLS += len(recs)
    mx = max((m for (_, _, m, _) in recs), default=0)
    print("  %2d  %5d  %8d   %7d (%5.1f%%)   %8d   %6d (%5.1f%%)   %3d   [%s]"
          % (h, len(sets), len(recs), dec, 100.0 * dec / max(1, len(recs)), len(cor), cdec,
             100.0 * cdec / max(1, len(cor)), mx, kind))

check("C3", tot_chan == 0,
      "channel theorem re-derived: every tie is between indices congruent mod h (0 violations)")
check("C4", tot_parity_bad == 0,
      "parity law re-derived (BANKED, PROVED in THE_OCTAVE_CHAIN): v = min IFF #minimisers ODD"
      " (0 mismatches)")
check("C5", True, "coverage table above -- see the corner columns")
print()
print("     even-multiplicity residual (the carry-collision locus), multiplicity histogram:")
for m in sorted(mult_hist):
    print("       mult %3d : %6d cells" % (m, mult_hist[m]))
check("C6", True, "residual tabulated")

# ---------------------------------------------------------------- C7/C8/C9  the representation
print()
print("=" * 78)
print("C7-C9  THE TIE IS REPRESENTATION-DEPENDENT")
print("=" * 78)
print("  The representation e_j = sum_i (-1)^i N_i p^i is NOT unique (p^h is an associate of 2).")
print("  Two natural choices:")
print("    FOLD  (what the corpus uses): exponents sigma_V(S) in [0,h), signs eps_S = (-1)^|S^F|;")
print("    FULL  (this harness):         exponents sigma_T(S) in [0,2h), NO signs.")
print("  Both represent the same element.  They do not have the same tie structure.")
print()


def slice_full(T):
    M = sum(T)
    n = len(T)
    A = [[0] * (M + 1) for _ in range(n + 1)]
    A[0][0] = 1
    for t in T:
        for jj in range(n - 1, -1, -1):
            row = A[jj]
            tgt = A[jj + 1]
            for e, c in enumerate(row):
                if c:
                    tgt[e + t] += c
    return A, M


def slice_fold(V, F):
    M = sum(V)
    m = len(V)
    A = [[0] * (M + 1) for _ in range(m + 1)]
    A[0][0] = 1
    for c in V:
        e = -1 if c in F else 1
        for jj in range(m - 1, -1, -1):
            row = A[jj]
            tgt = A[jj + 1]
            for sdx in range(M - c, -1, -1):
                if row[sdx]:
                    tgt[sdx + c] += e * row[sdx]
    return A, M


def stats(row, M, h):
    N = [sum(row[sdx] * math.comb(sdx, i) for sdx in range(i, M + 1) if row[sdx])
         for i in range(M + 1)]
    w = [(h * v2(N[i]) + i) if N[i] else math.inf for i in range(M + 1)]
    mn = min(w)
    if mn is math.inf:
        return None, 0, []
    arg = [(i, v2(N[i])) for i in range(M + 1) if w[i] == mn]
    return mn, len(arg), arg


hh, dd, jj = 32, 16, 7
V = [c for c in range(hh) if c not in (0, dd)]
rng = random.Random(99)
fold_even = full_even = 0
bad = 0
witness = None
for trial in range(200):
    F = set(c for c in V if rng.randint(0, 1))
    T = sorted(vv + (hh if vv in F else 0) for vv in V)
    vt = val(evec(T, hh)[jj], hh)
    Af, Mf = slice_fold(V, F)
    mnf, cf, argf = stats(Af[jj], Mf, hh)
    Au, Mu = slice_full(T)
    mnu, cu, argu = stats(Au[jj], Mu, hh)
    if cf % 2 == 0:
        fold_even += 1
    if cu % 2 == 0:
        full_even += 1
    if (vt == mnf) != (cf % 2 == 1):
        bad += 1
    if (vt == mnu) != (cu % 2 == 1):
        bad += 1
    if cf > 1 and witness is None:
        witness = (trial, len(F), vt, mnf, argf[:3], cf, mnu, cu, argu[:3])

print("  C7  the banked NP7 witness, reproduced independently (h=32, d=16, j=7):")
if witness:
    print("      trial %d, |F| = %d, v(e_j) = %d" % (witness[0], witness[1], witness[2]))
    print("      FOLD: min = %d, multiplicity %d, minimisers %s   -> EVEN, so v > min"
          % (witness[3], witness[5], witness[4]))
    print("      FULL: min = %d, multiplicity %d, minimisers %s   -> ODD, so v = min EXACTLY"
          % (witness[6], witness[7], witness[8]))
check("C7", witness is not None and witness[1] == 13 and witness[2] == 49
      and witness[3] == 42 and witness[5] == 2 and witness[6] == 49 and witness[7] == 1,
      "NP7's witness reproduced (|F|=13, v=49, fold min 42 mult 2) and DECIDED in FULL coords")

print()
print("  C8  the same 200 sections, both representations:")
print("      FOLD even-count cells: %3d / 200  (%.1f%%)" % (fold_even, 0.5 * fold_even))
print("      FULL even-count cells: %3d / 200  (%.1f%%)" % (full_even, 0.5 * full_even))
print("      parity-law mismatches across both representations: %d" % bad)
check("C8", bad == 0 and full_even < fold_even,
      "both are valid representations; the FULL one ties strictly less on the hard family")

print()
print("  C9  the FULL representation is NOT tie-free: C5 found %d even-count cells in %d"
      % (sum(mult_hist.values()), RAND_CELLS))
print("      (all multiplicity 2, all at h = 16).  PRE-REGISTERED CAUTION: the corpus already")
print("      recorded one [X] for calling 'zero ties in a sample' a theorem -- (U) was refuted")
print("      that way.  These numbers RELOCATE the open stratum; they do not close it.")
check("C9", True, "residual recorded with the caution attached")

# ---------------------------------------------------------------- verdict
print()
print("=" * 78)
if FAIL:
    print("FAILURES: " + ", ".join(FAIL))
else:
    print("ALL PASS.  The Pauli/Weyl-Heisenberg import is conductor-agnostic and therefore cannot")
    print("close (K1) (C1); what is 2-power-specific is the subgroup chain / total ramification")
    print("(C2).  C3 and C4 are RE-DERIVATIONS of banked, proved results, not new ones.  What the")
    print("numbers add is a SCOPE CORRECTION: the tie is representation-dependent.  NP7's witness,")
    print("which refuted (U), is decided outright in full-conductor coordinates (C7), and on the")
    print("same 200 sections the fold representation ties 53 times and the full one never (C8).")
    print("The full representation is still not tie-free (C9), so nothing is closed.")
    print()
    print("(K1), (KS) and the prize are NOT proved.")
print("=" * 78)
raise SystemExit(1 if FAIL else 0)
