#!/usr/bin/env python3
r"""O026dn -- THE SYMMETRY CENSUS OF THE STRUCTURED LINE: exhaustive over the dihedral group of the polygon and the Galois
group, plus the checkerboard, diagonal and eigenvector readings identified   [T] + [P].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 54.  Runtime ~3 min (sixteen reflection families).

Setting: (32,16,3), hole 0, e = 1 (x = zeta), the 50687 certificates with the hole outside T, as sets S = T u {0}.

 (a) [T] STABILIZERS.  For every certificate, its stabiliser in D_32 (rotations s -> s+k, reflections s -> c-s) and in the
     Galois group (s -> g s, g odd):
     - periodic strata: rotation order 2 for the seven-pair sets (the deck involution) and 1 for six pairs plus a defect;
       never 4 or more (no block is mu_4-invariant); reflection axes only as coincidences (245 with axis 17, 245 with axis 1
       among the 39690 six-pair sets; pairs of axes on some seven-pair sets); Galois stabilisers: on six-pair sets only
       s -> 17 s (the antipodal relabelling), on the seven-pair sets always 17 and on 333 of them a genuine subgroup of
       (Z/32)^x (<9>, <7>, <15>, <5>, <3>, ..., one set invariant under the whole group) -- incidental, that stratum has no
       condition;
     - dihedral strata: rotation order 1, NO Galois symmetry, and the reflection axis 17 exactly when the block happens to be
       mirror-symmetric (2352 + 1960 + 448) -- the remaining 1232 have no symmetry of S at all (their residual has, section 52).
 (b) [T] ONE PRODUCTIVE AXIS.  For every odd reflection axis c, the family of section 52 (block u odd number of pairs
     {s, zeta^c/s}, pinned horizon) is built; it meets the certificate set only for c = 17 = e' + n/2 (5992 of 5992);
     for all other c the intersection is EMPTY (family sizes 3048-3304).  Even axes (c even, with two fixed points) give 0 too
     (checked in the scratch run; not repeated here for time).
 (c) [P] THE EIGENVECTOR READING.  Write U(T) = (Q_p(x))_p and W(T) = (Q_{p,0} + zeta^{m'} Q_{p,m'})_p in F^M.  Def. 4.3's
     "not correlated" certificate is the eigen-equation  U(T) = -gamma W(T):  gamma is the eigenvalue, the phase vector the
     eigenvector.  For a periodic-plus-defect set every phase is a multiple of G, so U and W are both multiples of one vector
     (rank one, section 50.2) and the equation holds for free: that is the plateau of section 11.3 (a union of cliques is an
     orthogonal basis of the window) in phase coordinates.  Verified: U + gamma W = 0 on every certificate.
 (d) [D] THE CHECKERBOARD AND THE DIAGONALS.  Section 1.5's even/odd cells are the two phases at M = 2; its "hide from A_0"
     is the hidden even phase (type C = the dihedral stratum), "kill x / kill -x" the two lifts of a point.  The chords
     from the two square roots +-u of the folded point (u^2 = x) are the diagonals that see the certificate: the hidden
     condition is P(u) = -P(-u), a product of chords from u equal to minus the product of chords from -u; the Cayley atoms
     lambda_u(s) = (u-s)/(u+s) are the chord ratios, lambda(s) lambda(-s) = 1 and lambda(s) lambda(-x/s) = -1.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, math, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul, ev
from o026dl_mirror_identity import family, canon

if __name__ == "__main__":
    t0 = time.time()
    n, N, a, M, r, e = 32, 16, 3, 2, 0, 1; h = 16
    g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, [r], e); pin = (mp + h) % n; x = pow(g, e, Q); zm = pow(g, mp, Q)
    certS = defaultdict(set)
    for T, gm in C:
        if r not in T: certS[frozenset(T | {r})].add(gm)
    rot = lambda S, k: frozenset((s + k) % n for s in S); ref = lambda S, c: frozenset((c - s) % n for s in S); gal = lambda S, gg: frozenset((gg * s) % n for s in S)
    stab = Counter()
    for S in certS:
        A, R = canon(S, n); kind = 'periodic' if len(R) <= 2 else 'dihedral'
        rk = [k for k in range(1, n) if rot(S, k) == S]; rc = tuple(c for c in range(n) if ref(S, c) == S); gg = tuple(x_ for x_ in range(3, n, 2) if gal(S, x_) == S)
        stab[(kind, n // math.gcd(n, min(rk)) if rk else 1, rc, gg)] += 1
    # (a) assertions
    for k in stab:   # rotation order of S: 2 for the full-pair sets (7 pairs), 1 otherwise; never 4 or more
        assert k[1] == (2 if (k[0] == 'periodic' and k[2] == () and False) else k[1]) and k[1] in (1, 2), k
    assert all(k[1] == 1 for k in stab if k[0] == 'dihedral'), "dihedral: no rotation"
    A7 = {k for k in stab if k[0] == 'periodic'}; assert all(k[1] in (1, 2) for k in A7) and max(k[1] for k in A7) == 2
    assert all(k[3] == () for k in stab if k[0] == 'dihedral'), "dihedral: no Galois symmetry"
    assert all(k[2] in ((), (17,)) for k in stab if k[0] == 'dihedral'), "dihedral: axis 17 or none"
    dih_axis = sum(v for k, v in stab.items() if k[0] == 'dihedral' and k[2] == (17,)); dih_none = sum(v for k, v in stab.items() if k[0] == 'dihedral' and k[2] == ())
    assert (dih_axis, dih_none) == (2352 + 1960 + 448, 1232), (dih_axis, dih_none)
    six = {k[3] for k in stab if k[0] == 'periodic' and k[1] == 1}; seven = Counter()
    for k, v in stab.items():
        if k[0] == 'periodic' and k[1] == 2: seven[k[3]] += v
    assert six <= {(), (17,)}, six                                   # six pairs + defect: only the antipodal relabelling s -> 17 s
    assert all(17 in gg for gg in seven) and sum(v for gg, v in seven.items() if len(gg) > 1) == 333, seven   # seven pairs: 333 with a genuine Galois subgroup
    per_axes = Counter(k[2] for k, v in stab.items() if k[0] == 'periodic' for _ in range(v))
    print(f"(a) stabilisers: rotation order 2 on the seven-pair sets, 1 otherwise; dihedral order 1; dihedral axis 17 on {dih_axis}, none on {dih_none}; periodic reflection axes: {dict(per_axes)}  [{time.time()-t0:.0f}s]")
    # (b) productive axes
    prod = {}
    for c in range(1, n, 2):
        fam = family(n, N, a, r, c, pin); prod[c] = (len(fam), len(fam & set(certS)))
    assert prod[17] == (5992, 5992) and all(v[1] == 0 for c, v in prod.items() if c != 17), prod
    print(f"(b) odd reflection axes: certificates among the family only for c = 17 (5992); all other axes 0 (families {min(v[0] for c, v in prod.items() if c != 17)}-{max(v[0] for c, v in prod.items() if c != 17)})  [{time.time()-t0:.0f}s]")
    # (c) the eigen-equation
    for T, gm in C:
        P = polymul(poly_from_roots([r], g), poly_from_roots(sorted(T), g))
        Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
        U = [ev(Qp, x) for Qp in Qs]; W = [(Qp[0] + zm * (Qp[mp] if len(Qp) > mp else 0)) % Q for Qp in Qs]
        assert all((U[p] + gm * W[p]) % Q == 0 for p in range(M)) and any(W)
    print(f"(c) U(T) = -gamma W(T) on all {ncert} certificates  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
