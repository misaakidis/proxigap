#!/usr/bin/env python3
r"""O026ds -- THE PROGRESSION / GAP DISTINCTION FOR (O2Z): three structures on the record sequence (gap, progression,
palindrome), only two descend under the fold; the structured line is the pencil of deep holes at the square roots of the
folded point; (O2Z) as literally stated fails on it (the dihedral stratum is 1.2 C_1 and most of the bad gammas); and the
exact censuses of both strata by a transfer matrix over the Klein-four orbits, validated at n = 16, 32 and computed to
n = 128   [P] + [T] + [D].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 59.  Runtime ~2 min.

 (a) [P] THREE STRUCTURES.  On the records e_k(S) (= +- the coefficients of P_S, the Fourier coefficients of the chord-product
     wave): a GAP is an interval of zeros; a PROGRESSION is a residue class of zeros (a dark phase = a vanishing isotypic
     component under the deck group mu_M, i.e. a rotation statement on the wave); a PALINDROME is F_{2p-k} = zeta^{c(k-p)} F_k
     (a reflection statement).  Under the fold z -> z^2:  P_{S^2}(w) = (-1)^t P(z) P(-z) = (-1)^t (A(w)^2 - w B(w)^2),
     so progressions refine (phases mod M -> phases mod M/2, section 53.2) and a palindrome about an axis through the folded
     point descends to a palindrome of the horizon, while a gap of length L in P leaves gaps of length ~L/2 in A and B whose
     squares and cross term FILL the interval: gaps do not descend.  Checked: the norm identity on every certificate, and
     the gap length of the folded locator on all 5-sets of mu_16 with a record gap (it shrinks or vanishes).
 (b) [P]/[D] AT D = EMPTY AND IN CHARACTERISTIC ZERO THE GAP CONVERTS TO PROGRESSIONS OCTAVE BY OCTAVE: p_k(T) = 0 for an
     odd k is a vanishing sum of 2-power roots of unity, hence (281-A) T is antipodal -- phase 1 dark -- and then
     p_{2k'}(T) = 2 p_{k'}(T') passes the even conditions to the fold.  A gap [1, a-1] thus forces mu_M-periodicity with
     M = 2^{ceil(log2 a)}: section 99's theorem, in these words.  Verified by enumeration at n = 16 (all t-sets, t = 3..7,
     gaps of length 1..4).  With a head d > 0 the odd conditions read p_k(T) = p_k(Xi) for d virtual points: the STABILITY of
     281-A, which is the window theorem's content (section 192) and is not a vanishing-sum statement.
 (c) [T] THE LINE'S DEEP HOLES.  sigma^u_{2i} = x^i, sigma^u_{2i+1} = -x^i  <=>  S^u(z) = sum_l sigma^u_l z^{-l-1} = (z-1)/(z^2 - x);
     S^w(z) = (z-1)(1 + zeta^{m'} z^{-2m'})/z^2.  The structured line is the pencil of deep holes at +-u (u^2 = x, the square
     roots of the folded point -- not polygon points) and at 0 (the end spikes).  D = {+-u} is invariant under the deck
     involution and under the reflection through x: the two symmetries of section 53.
 (d) [T] (O2Z) AS STATED FAILS HERE.  "An (a-1)-gap in E_T E_D forces T u D periodic of order >= M_h up to a census-free
     defect": on (32,16,3) the non-periodic certificates are 5992 = 1.20 C_1 sets (0 to 4 antipodal pairs, residuals of 6-14
     points), carrying 4241 of the 6271 bad gammas.  The conclusion that holds is the ALTERNATIVE of sections 52-53:
     periodic (progression) or mirror about the antipode of the folded point with an odd number of pairs (palindrome).
 (e) [T] EXACT CENSUSES.  The deck involution and the mirror generate a Klein four-group acting freely on mu_n (n/4 orbits
     {s, -s, -x/s, x/s}); a set of the dihedral family takes from each orbit nothing, one antipodal pair, one mirror pair, or
     the whole orbit.  A transfer matrix over the orbits (points, parity and count of mirror pairs, horizon) gives the
     dihedral census exactly: 12 (n = 16), 5992 (n = 32) -- equal to the certificate sets -- then n = 64: 3335829225 minus
     the p = 1 part, n = 128 as printed.  The pinned periodic stratum (h/2 - 2 pairs with the centroid pin plus two loose
     points) is counted by a second transfer matrix: 90, 39690 (exact), then n = 64, 128.  The dihedral census grows
     with a LARGER exponent than C_1 (six options per four-point orbit against two per pair): the ratio dihedral/C_1 is
     0.57, 1.20, ~12, ~4000 at n = 16, 32, 64, 128.

Nothing here bounds anything at the prize parameters; the dihedral stratum has been seen only at M = 2.  The prize is not proved.
"""
import sys, os, math, itertools, time
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul
from o026dl_mirror_identity import canon

def dihedral_census(n, ep=1):
    h = n // 2; c = (ep + h) % n; mp = n // 4 - 1; pin = (mp + h) % n; size = h - 2
    seen = set(); orbits = []
    for s in range(n):
        if s in seen: continue
        O = [s, (s + h) % n, (c - s) % n, (c - s + h) % n]; seen.update(O); orbits.append(O)
    st = defaultdict(int); st[(0, 0, 0, 0)] = 1     # (points, parity of #mirror pairs, min(#mirror pairs, 3), horizon)
    for O in orbits:
        s, sh, cs, csh = O
        opts = [((), 0), ((s, sh), 0), ((cs, csh), 0), ((s, cs), 1), ((sh, csh), 1), ((s, sh, cs, csh), 0)]
        if 0 in O: opts = [o for o in opts if 0 in o[0]]
        new = defaultdict(int)
        for (pts, par, c3, hor), v in st.items():
            for piece, dm in opts:
                if pts + len(piece) > size: continue
                new[(pts + len(piece), (par + dm) % 2, min(c3 + dm, 3), (hor + sum(piece)) % n)] += v
        st = new
    return sum(v for (pts, par, c3, hor), v in st.items() if pts == size and hor == pin and par == 1 and c3 == 3)

def pinned_census(n, ep=1):
    h = n // 2; mp = n // 4 - 1; npairs = h // 2 - 2
    target = (mp - ep - (h if npairs % 2 else 0)) % n; tsum = (target // 2) % h
    st = defaultdict(int); st[(0, 0, 0, False)] = 1
    for b in range(h):
        new = defaultdict(int)
        for (k, sm, lo, z), v in st.items():
            new[(k, sm, lo, z)] += v
            if k < npairs: new[(k + 1, (sm + b) % h, lo, z or b == 0)] += v
            for pt in (b, b + h):
                if lo < 2: new[(k, sm, lo + 1, z or pt == 0)] += v
        st = new
    return sum(v for (k, sm, lo, z), v in st.items() if k == npairs and sm == tsum and lo == 2 and z)

if __name__ == "__main__":
    t0 = time.time()
    # (a) norm identity and gap loss under the fold
    n = 16; g = ns.order_n_elt(n, Q); lost = Counter()
    for t in (3, 4, 5, 6, 7):
        for T in itertools.combinations(range(n), t):
            P = poly_from_roots(list(T), g); zeros = [k for k in range(1, t) if P[t - k] == 0]
            # longest run of vanishing records starting at 1 (head 0)
            L = 0
            while L + 1 < t and P[t - 1 - L] == 0: L += 1
            if L == 0: continue
            Pm = poly_from_roots([(i + n // 2) % n for i in T], g)            # P(-z) up to sign: roots -s
            prod = polymul(P, Pm)
            fold = poly_from_roots([(2 * i) % n for i in T], g)                 # locator of the folded multiset in w = z^2 ... as polynomial in z^2
            assert all(prod[2 * i] == ((-1) ** t * fold[i]) % Q for i in range(t + 1)) and all(prod[2 * i + 1] == 0 for i in range(t))
            Lf = 0
            while Lf + 1 < t and fold[t - 1 - Lf] == 0: Lf += 1
            lost[(L, Lf)] += 1
    assert all(Lf <= L for (L, Lf) in lost)
    print(f"(a) norm identity P(z)P(-z) = (-1)^t P_(S^2)(z^2) on all gapped sets of mu_16; head-0 gap length before/after the fold: {dict(sorted(lost.items()))}  [{time.time()-t0:.0f}s]")
    # (b) gap -> periodicity at D = empty, n = 16 (characteristic zero facts checked in F_q on exact sums, which is faithful here: sums of <= 16 roots of unity)
    for t in (4, 6, 8):
        for a in (2, 3, 4, 5):
            sets = [T for T in itertools.combinations(range(n), t) if all(sum(pow(g, k * i, Q) for i in T) % Q == 0 for k in range(1, a))]
            M = 2 ** math.ceil(math.log2(a)) if a > 1 else 1
            per = all(all(((i + n // M) % n) in set(T) for i in T) for T in sets)
            assert per, (t, a)
    print("(b) n = 16: every t-set with p_1 = ... = p_(a-1) = 0 is mu_M-periodic with M = 2^ceil(log2 a) (t = 4, 6, 8; a = 2..5)")
    # (c) the deep holes of the line
    n, N, a, M, roots, e = 32, 16, 3, 2, [0], 1; g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e); D = n - N; x = pow(g, e, Q); zm = pow(g, mp, Q)
    assert all(su[2 * i] == pow(x, i, Q) and su[2 * i + 1] == (-pow(x, i, Q)) % Q for i in range(D // 2))
    assert sw[0] == 1 and sw[1] == Q - 1 and sw[2 * mp] == zm and sw[2 * mp + 1] == (-zm) % Q and all(sw[l] == 0 for l in range(D) if l not in (0, 1, 2 * mp, 2 * mp + 1))
    u2 = x   # the poles of S^u are the square roots of x: (z^2 - x) S^u = z - 1 as series -- check the recurrence sigma_{l+2} = x sigma_l
    assert all(su[l + 2] == x * su[l] % Q for l in range(D - 2))
    print("(c) sigma^u satisfies sigma_(l+2) = x sigma_l (poles at +-sqrt(x)); sigma^w is the two end spikes: the line is the pencil of deep holes at +-u and 0")
    # (d) (O2Z) literal failure: the dihedral stratum's size and gamma share
    allS = {frozenset(T | {0}) for T, gm in C if 0 not in T}; nonper = {S for S in allS if len(canon(S, n)[1]) >= 6}
    per_ = lambda S, m: all(((y + n // m) % n) in S for y in S)
    byg = defaultdict(list)
    for T, gm in C: byg[gm].append(T)
    twg = {gm for gm, Ts in byg.items() if not any(per_(T | {0}, 2) for T in Ts)}
    C1 = math.comb(15, 6)
    assert len(nonper) == 5992 and len(twg) == 4241 and nbad == 6271
    print(f"(d) (32,16,3): non-periodic certificates {len(nonper)} = {len(nonper)/C1:.2f} C_1; twist gammas {len(twg)} of {nbad}: not a census-free defect")
    # (e) exact censuses
    assert dihedral_census(16) == 12 and dihedral_census(32) == 5992 and pinned_census(16) == 90 and pinned_census(32) == 39690
    for nn in (16, 32, 64, 128):
        d = dihedral_census(nn); pp = pinned_census(nn); c1 = math.comb(nn // 2 - 1, nn // 4 - 2)
        print(f"(e) n={nn:3d}: dihedral {d} ({math.log2(d):6.2f} bits), pinned periodic {pp} ({math.log2(pp):6.2f} bits), C_1 {c1} ({math.log2(c1):6.2f} bits), dihedral/C_1 = {d/c1:.3f}  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
