"""NS1003 -- THE GALERKIN (VARIATIONAL) FORM OF (K1), AND THE ENERGY GATE.

Runtime approximately 50 s.  Stdlib only.

Setting as in ns1003eg_induction.py: T subset Z/2h fold-injective, h = 2^k, zeta = zeta_{2h},
e_j(T) the j-th elementary symmetric function of {zeta^c : c in T} in Z[zeta_{2h}], and (K1) the
claim that e_j(T) != 0 for every layer j.

The Galerkin set-up: the trace form  <x,y> = Tr_{K/Q}(x . conj y)  on K = Q(zeta_{2h}) is a
symmetric POSITIVE DEFINITE bilinear form (it is sum_a |sigma_a(x)|^2), so "e_j(T) != 0" is
literally a coercivity statement, and the cyclotomic tower supplies the hierarchy of test spaces.

H1  THE FORM, AND WHY ITS COERCIVITY IS TRIVIAL.  [P]  In the Z-basis 1, zeta, ..., zeta^{h-1},
    <x,x> = h . ||D||^2 where D is the coefficient vector -- Parseval.  So <e_j,e_j>/h = N_0 - N_h
    (the count of ordered j-subset pairs with equal sums mod 2h, minus those differing by h), and
    the coercivity constant is just the lattice minimum: <x,x> >= h for x != 0, attained at the
    roots of unity.  Nothing is bought by the form alone.  What IS bought is everything below.

H2  THE TOWER IS AN ORTHOGONAL MULTIRESOLUTION -- AND IT DOES NOT CERTIFY (K1).  [P]+[T]
    P_r := Tr_{K/K_r}/[K:K_r] onto K_r = Q(zeta_{2^r}) is the ORTHOGONAL projection for the trace
    form, and Tr_{K/K_r}(zeta^c) = [K:K_r] zeta^c when d_r := 2h/2^r divides c and 0 otherwise, so

        P_r e_j(T)  =  sum over the j-subsets S with d_r | sigma(S)  of  zeta^{sigma(S)}

    -- P_r simply keeps the coefficients at positions divisible by d_r.  Hence the energy splits
    orthogonally, every term non-negative, and section 85's "Z[zeta_8]-component" pi_q is exactly
    P_r for q = d_r: the component grading is the grading of D by v_2 of the POSITION index.  The
    coarsest certifying level is  r_min = k+1 - max{ v_2(y) : D_y != 0 }.

    [NEGATIVE]  r_min is NOT bounded: at every conductor tested some fold-injective layer has
    r_min = k+1, i.e. the full field is needed.  At n = 32 only 41.2 percent of layers are
    certified at r = 1 and 65.4 percent at r <= 2.  So no coarse Galerkin space certifies (K1)
    uniformly, which bounds in advance what the section-85 component method can ever do.

H3  THE ENERGY GATE.  [P]  This is the payoff, and it is Cauchy-Schwarz on the peel identity.
    With T' = T minus {s} and e_J(T) = e_J(T') + zeta^s e_{J-1}(T'), and using ||zeta^s x|| = ||x||,

        ||e_J(T)||^2 = ||e_J(T')||^2 + ||e_{J-1}(T')||^2 + 2 <zeta^s e_{J-1}(T'), e_J(T')>
                    >= ( ||e_J(T')|| - ||e_{J-1}(T')|| )^2 .

    Therefore  e_J(T) = 0  =>  N_J(T') = N_{J-1}(T'),  where N_i := ||e_i||^2/h = sum_y D_y(i)^2 is
    a POSITIVE INTEGER.  Contrapositive: if ANY s in T has N_J(T\\s) != N_{J-1}(T\\s), then
    e_J(T) != 0.  This gate is ARCHIMEDEAN and is logically independent of the valuation gate of
    ns1003eg G2; measured below, it is strictly stronger everywhere they differ.  (The equality
    case of Cauchy-Schwarz is zeta^s e_{J-1}(T') = -e_J(T'), which recovers the associate condition
    (ASSOC) of ns1003eg G1 -- the two routes meet.)

H4  THE TWO GATES CLOSE EVERYTHING EXCEPT THE CENTRAL LAYER OF AN EVEN SET.  [T]  Exhaustively at
    n = 8, 16, 32: "C(t,J) odd" together with the energy gate certifies EVERY layer of EVERY
    fold-injective T except |T| even, J = |T|/2.  Odd sizes are now closed completely -- including
    the 32 768 layers at n = 32, |T| = 5 that survived the valuation gate in ns1003eg G2.

H5  WHY THE GATE IS BLIND EXACTLY THERE, IN CLOSED FORM.  [P]+[T]  The energy has a
    layer-independent Hamming expansion  N_j(T) = sum_r C(t-2r, j-r) Delta_r(T),  with Delta_0 = 1
    and Delta_1 = 0 EQUIVALENT to fold-injectivity.  Hence

      N_J - N_{J-1} = [C(t,J) - C(t,J-1)] + sum_{r>=2} [C(t-2r,J-r) - C(t-2r,J-r-1)] Delta_r ,

    a coercive BALLOT term against a perturbation -- Strang's-lemma shape.  The ballot term
    C(t,J) - C(t,J-1) vanishes if and only if t is odd and J = (t+1)/2, i.e. exactly at the central
    pair of the peeled set.  So the gate's blind spot is forced by the binomial identity, and
    (DUAL) independently proves the blindness is unavoidable: at that pair e_{J} = zeta^sigma
    conj(e_{J-1}), so the two energies are EQUAL, not merely untested.

H6  WHAT (K1) NOW REDUCES TO.  Combining with ns1003eg: (K1) holds for every fold-injective T and
    every layer as soon as it holds for |T| even at J = |T|/2.  The case |T| = 2 is the base case
    and is immediate (e_1 = zeta^a + zeta^b = 0 would need a = b + h).  And ns1003eg G4-G6 turn
    that single remaining layer into the reflection statement (RSC)/(SCC), which has no valuation
    and no energy in it.  (K1) is still NOT proved.

**The prize is not proved.**
"""

from itertools import combinations
from math import comb

INF = float('inf')


def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n


def rotm(A, e, h):
    e %= 2 * h
    neg = e >= h
    e %= h
    o = [0] * h
    for i in range(h):
        if not A[i]:
            continue
        k = i + e
        c = A[i]
        if k >= h:
            k -= h
            c = -c
        o[k] += -c if neg else c
    return o


def conj(x, h):
    c = [0] * h
    c[0] = x[0]
    for i in range(1, h):
        c[h - i] -= x[i]
    return c


_CB = {}


def tbits(D, h):
    T = _CB.get(h)
    if T is None:
        T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]
        s = 0
        for c in range(i, h):
            if row[c]:
                s ^= D[c] & 1
        if s:
            o |= 1 << i
    return o


def valof(D, h):
    if not any(D):
        return INF
    r = 0
    E = list(D)
    while all(c % 2 == 0 for c in E):
        E = [c // 2 for c in E]
        r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)


def sec(V, h):
    P = [[0] * h]
    P[0][0] = 1
    for c in V:
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], c % (2 * h), h))]
        P = Q
    return P


def energy(x):
    """<x,x>/h -- the squared coefficient norm, equal to N_0 - N_h."""
    return sum(c * c for c in x)


def fold_sets(hh, t):
    for base in combinations(range(hh), t):
        for msk in range(1 << t):
            yield tuple(sorted(b + (hh if (msk >> i) & 1 else 0) for i, b in enumerate(base)))


# ---------------------------------------------------------------- H1
print("H1  the trace form is the Galerkin form:  <e_j,e_j>/h = N_0 - N_h = sum_y D_y^2.")
h = 8
for T in ((0, 1, 2, 3), (0, 1, 2, 7), (0, 2, 5, 11), (0, 3, 6, 9, 12)):
    P = sec(list(T), h)
    for j in range(len(T) + 1):
        n0 = sum(1 for S in combinations(T, j) for S2 in combinations(T, j)
                 if (sum(S) - sum(S2)) % (2 * h) == 0)
        nh = sum(1 for S in combinations(T, j) for S2 in combinations(T, j)
                 if (sum(S) - sum(S2)) % (2 * h) == h)
        assert energy(P[j]) == n0 - nh, (T, j)
print("    verified as an identity on every layer of four sets at h = 8.")
print("    coercivity is the lattice minimum <x,x> >= h, attained at the roots of unity -- so the")
print("    form ALONE proves nothing.   PASS H1  [P]")
print()

# ---------------------------------------------------------------- H2
print("H2  P_r = Tr_{K/K_r}/[K:K_r] keeps the coefficients at positions divisible by d_r = 2h/2^r;")
print("    this IS section 85's component pi_q.  r_min = k+1 - max{v_2(y) : D_y != 0}.")
print()
hh = 8
k = 3
for T in ((0, 1, 2, 3), (0, 2, 5, 11)):
    P = sec(list(T), hh)
    for j in range(len(T) + 1):
        for r in range(1, k + 2):
            d = (2 * hh) >> r
            tr = [0] * hh
            for S in combinations(T, j):
                if sum(S) % d:
                    continue
                c = sum(S) % (2 * hh)
                if c >= hh:
                    tr[c - hh] -= 1
                else:
                    tr[c] += 1
            keep = [P[j][y] if y % d == 0 else 0 for y in range(hh)]
            assert tr == keep, (T, j, r)
print("    the congruence-filter description of P_r verified exactly at h = 8.")
print()
print("    %-4s %-5s %-9s %-11s %-11s %-11s" % ("n", "|T|", "layers", "r_min = 1", "r_min <= 2", "max r_min (= k+1)"))
maxr = {}
for m in (3, 4, 5):
    n = 1 << m
    hh = n // 2
    k = m - 1
    for t in range(2, min(hh, 5) + 1):
        tot = c1 = c2 = 0
        mx = 0
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            for j in range(1, t):
                tot += 1
                D = P[j]
                assert any(D)
                best = max((v2(y) if y else 99) for y in range(hh) if D[y])
                r = k + 1 - min(best, k)
                c1 += (r <= 1)
                c2 += (r <= 2)
                mx = max(mx, r)
        maxr[n] = max(maxr.get(n, 0), mx)
        print("    %-4d %-5d %-9d %-11s %-11s %-11d" % (
            n, t, tot, "%.1f%%" % (100.0 * c1 / tot), "%.1f%%" % (100.0 * c2 / tot), mx))
for m in (3, 4, 5):
    assert maxr[1 << m] == m, (m, maxr[1 << m])     # r_min reaches k+1 = m at every conductor
print("    r_min reaches k+1 at n = 8, 16 and 32: NO coarse test space certifies (K1).   PASS H2")
print()

# ---------------------------------------------------------------- H3 / H4
print("H3  the ENERGY GATE  [P]:  e_J(T) = 0  =>  N_J(T\\s) = N_{J-1}(T\\s)  for every s in T.")
print("H4  with the C(t,J)-odd gate it closes every layer but the central layer of an even set.")
print()
print("    %-4s %-5s %-9s %-11s %-11s %-12s %-9s %-16s" % (
    "n", "|T|", "layers", "C(t,J) odd", "val gate", "ENERGY gate", "HARD", "surviving J"))
surv = {}
for m in (3, 4, 5):
    n = 1 << m
    hh = n // 2
    prof = {}
    for t in range(1, min(hh, 5) + 1):
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            prof[T] = ([valof(x, hh) for x in P], [energy(x) for x in P])
    for t in range(2, min(hh, 6) + 1):
        if m == 5 and t > 5:
            continue
        tot = cg = vg = eg = 0
        hardJ = {}
        for T in fold_sets(hh, t):
            subs = [prof[tuple(c for c in T if c != s)] for s in T]
            for J in range(1, t):
                tot += 1
                if comb(t, J) % 2 == 1:
                    cg += 1
                    continue
                if any(vv[J] != vv[J - 1] for vv, _ in subs):
                    vg += 1
                if any(ee[J] != ee[J - 1] for _, ee in subs):
                    eg += 1
                else:
                    hardJ[J] = hardJ.get(J, 0) + 1
        assert set(hardJ) <= {t // 2}, (n, t, sorted(hardJ))       # only the central layer survives
        assert (t % 2 == 1) == (not hardJ), (n, t)                 # odd sizes fully closed
        assert eg >= vg, (n, t, eg, vg)                            # energy dominates valuation
        surv[(n, t)] = sum(hardJ.values())
        print("    %-4d %-5d %-9d %-11d %-11d %-12d %-9d %-16s" % (
            n, t, tot, cg, vg, eg, sum(hardJ.values()),
            str(sorted(hardJ)) if hardJ else "none"))
assert surv[(32, 5)] == 0 and surv[(16, 5)] == 0 and surv[(8, 3)] == 0
assert surv[(32, 4)] == 29120 and surv[(16, 6)] == 1792
print("    odd |T|: nothing survives, at every conductor.  even |T|: only J = |T|/2.   PASS H3 H4")
print()

# ---------------------------------------------------------------- H5
print("H5  the ballot form.  N_j(T) = sum_r C(t-2r, j-r) Delta_r(T), Delta_r layer-independent,")
print("    Delta_0 = 1, Delta_1 = 0 <=> fold-injective; so the gate's margin is")
print("      N_J - N_{J-1} = [C(t,J) - C(t,J-1)]  +  sum_{r>=2} [C(t-2r,J-r) - C(t-2r,J-r-1)] Delta_r")
print("    and the ballot term vanishes IFF t is odd and J = (t+1)/2 -- the central pair.")
print()


def deltas(T, h):
    t = len(T)
    D = [0] * (t // 2 + 1)
    for r in range(t // 2 + 1):
        s = 0
        for A in combinations(T, r):
            rest = [c for c in T if c not in A]
            for B in combinations(rest, r):
                d = (sum(A) - sum(B)) % (2 * h)
                if d == 0:
                    s += 1
                elif d == h:
                    s -= 1
        D[r] = s
    return D


ok = 0
for m in (3, 4):
    n = 1 << m
    hh = n // 2
    for t in range(2, min(hh, 5) + 1):
        for T in fold_sets(hh, t):
            P = sec(list(T), hh)
            D = deltas(T, hh)
            assert D[0] == 1 and D[1] == 0, (T, D)
            for j in range(t + 1):
                pred = sum(comb(t - 2 * r, j - r) * D[r]
                           for r in range(min(j, t // 2) + 1) if 0 <= j - r <= t - 2 * r)
                assert pred == energy(P[j]), (n, T, j, pred, energy(P[j]))
                ok += 1
for t in range(2, 30):
    for J in range(1, t):
        assert (comb(t, J) == comb(t, J - 1)) == (t % 2 == 1 and J == (t + 1) // 2), (t, J)
print("    Hamming expansion exact on all %d layers at n = 8, 16; Delta_0 = 1, Delta_1 = 0 in all;" % ok)
print("    and C(t,J) = C(t,J-1) iff t odd and J = (t+1)/2, checked for t < 30.   PASS H5  [P]+[T]")
print()
print("PASS H1 H2 H3 H4 H5")
print()
print("(K1) now reduces ENTIRELY to: |T| even, J = |T|/2 -- and ns1003eg turns that into (RSC).")
print("The base case |T| = 2 is fold-injectivity itself.  (K1) is not proved.")
print("**The prize is not proved.**")
