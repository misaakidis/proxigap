#!/usr/bin/env python3
"""T_2 at n = 1024: an O(n^3)-time, O(n)-memory h>=3 detector, plus EXACT MOMENTS of R(z).

Two independent things, sharing one primitive.

--------------------------------------------------------------------------------------------
PART 1.  ROTATION NORMALISATION -- how to reach n = 1024.
--------------------------------------------------------------------------------------------
The full census enumerates all M = C(n+2,3) multisets.  At n = 1024 that is 1.8e8 syndromes per
prime, ~1.5 GB of keys to sort; the n = 512 histogram already took 90 minutes.  But we do not need
the histogram, only the predicate "does any fibre have h >= 3".

  LEMMA 6 (rotation normalisation)  [THM].  mu_n acts on multisets by A -> wA (w in mu_n).  This
  maps the fibre over (e_1,e_2) bijectively onto the fibre over (w e_1, w^2 e_2), so h is CONSTANT
  on rotation orbits.  Hence every h >= 3 fibre is rotation-equivalent to one containing a multiset
  that contains 1.  Scanning only the n(n+1)/2 multisets {1, u_b, u_c} therefore detects EVERY
  h >= 3 event, up to rotation.

  Sharper (uses the disjointness lemma).  If h(z) >= 3 with members A_1,A_2,A_3, no two share an
  element, so the rotations x^{-1} (x in A_1 u A_2 u A_3) are pairwise distinct: 9 of them when no
  member is degenerate, 6 at worst.  So an h >= 3 event is visible at >= 6 of the n syndromes in
  its orbit -- the detector is 6-fold redundant, not 1-fold.  Correspondingly the DETECTION
  THRESHOLD is R >= 6, not R >= 9: a degenerate member {x,x,y} puts only 2 elements into mu_n.

  Evaluating h(z) for a single z costs O(n), not O(n^2), by the value trichotomy (Lemma 4):
        h(z) = #{ values of  phi_z(x) = x^3 - e_1 x^2 + e_2 x  that SPLIT over mu_n } ,
  with preimages counted WITH MULTIPLICITY, and R(z) := #{x in mu_n : phi_z(x) in mu_n}.

  With the exact orbit weight n/(d_A + d_B) (d = #distinct elements) this recovers not just the
  h >= 3 PREDICATE but the exact global Sum_z C(h,2) -- the Conj:SA quantity itself.  Validated
  against a direct census at n = 24, 48, 64, 96 (all primes tried, h_max up to 32, including the
  fully rotation-stabilised syndrome (0,0) of Theorem D): EXACT AGREEMENT.  The n = 512 histogram
  that took 90 minutes by direct census takes 0.7 s here.

  Total: n(n+1)/2 syndromes x O(n) = O(n^3)/2 element-ops, fully vectorised, O(n + p) memory.

--------------------------------------------------------------------------------------------
PART 2.  EXACT MOMENTS OF R  --  R is Poisson to second order, unconditionally.
--------------------------------------------------------------------------------------------
Summing over ALL z in F_p^2 (not just syndromes).  For x != 0 the map z=(e_1,e_2) -> phi_z(x) is a
surjective affine map F_p^2 -> F_p (fibres of size p); for x != y the map z -> (phi_z(x), phi_z(y))
is a BIJECTION F_p^2 -> F_p^2, since its linear part has det = xy(y-x) != 0.  Hence

      sum_z R(z)    =  n^2 p                                                        [EXACT]
      sum_z R(z)^2  =  n^2 p  +  n^3 (n-1)                                          [EXACT]
      sum_z R(z)^3  =  n^2 p  +  3 n^3 (n-1)  +  sum_{x,y,w distinct} |Pi_{xyw} n mu_n^3|

where Pi_{xyw} is the affine PLANE that is the image of z -> (phi_z(x),phi_z(y),phi_z(w)), cut out
by the single linear form (lam,mu,nu) = (yw(w-y), wx(x-w), xy(y-x)) (the cross product of (x^2,y^2,w^2)
and (x,y,w)).  So the third moment is EXACTLY a weighted 3-term Kronecker count in mu_n.

Consequences:
  * with lam := n^2/p in (1/4, 1), the first two moments of R agree with Poisson(lam) IDENTICALLY:
    E R = lam, E R^2 = lam + lam^2 -- no error term, no hypothesis.  The FIRST deviation from
    Poisson is at the third moment, and it is precisely the hard object.
  * DIAGNOSIS OF THE FACTOR n.  sum_z 3h(z) = 3M ~ n^3/2 while sum_z R(z) = n^2 p ~ n^4.  So genuine
    multiset mass is a  3M/(n^2 p) = n/(2p) ~ 1/(2n)  fraction of R's mass.  Any argument that uses
    3h <= R POINTWISE and then sums must therefore lose a factor ~n.  That is exactly where the
    n^4 in Lemma 2's  sum C(h,2) <= n^4/36  comes from, and it is not recoverable by sharpening the
    moment input: it is a mass mismatch, not a slack in the inequality.

  * NO-GO FOR THE R-ROUTE.  Suppose R were PERFECTLY Poisson(lam) at every order.  Then
    Sum_{z: R>=6} R = p^2 lam P(X >= 5) = p n^2 P(X >= 5), so 3h <= R would give only
        T_2 / M  ~  2 p P(X >= 5) / n  ~  0.0073 n     (lam = 1),
    which EXCEEDS the trivial T_2 <= M for n >~ 137, and grows.  Using the generic threshold 9
    instead gives 2.04e-5 n -- still growing.  Conj:SA needs T_2/M = O(n^{-2/3}).  So no amount of
    moment or large-deviation information about R alone can work: the inequality 3h <= R throws
    away the SPLITTING condition, and that is precisely the factor n.

Usage:
    python3 experiments/rotation_normalized_h3.py moments [n ...]   # exact-moment check, small n
    python3 experiments/rotation_normalized_h3.py brute n [k]       # validate vs direct census
    python3 experiments/rotation_normalized_h3.py pairs n [k]       # exact Sum C(h,2), h_max, #h>=3
    python3 experiments/rotation_normalized_h3.py scan n [k]        # h>=3 predicate only (faster)
"""
import sys, os, time
from fractions import Fraction
from collections import defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu     # correct primitive root for ANY n


# ----------------------------------------------------------------------------- shared primitive

def h_of_z(U, lut, p, e1, e2):
    """exact h(z) for one syndrome, by the value trichotomy: #{values of phi_z that SPLIT over mu_n}.

    Preimages must be counted WITH MULTIPLICITY, or degenerate multisets {x,x,y} are invisible:
    their value has only two distinct preimages.  x is a multiple root of phi_z(T) - v exactly when
    phi_z'(x) = 3x^2 - 2 e_1 x + e_2 = 0, and a triple root also needs phi_z''(x) = 6x - 2e_1 = 0.
    v splits over mu_n  <=>  sum of multiplicities of its mu_n-preimages = 3.
    """
    # NB the inner reduction is REQUIRED: without it (U-e1)*U*U overflows int64 once p^3 > 2^63,
    # i.e. from p ~ 2.1e6 -- which is n = 1024 onward, silently.  Caught at n = 2048 only because
    # the exact-orbit-weight sum then failed to be an integer (60416/3).
    V = (U * (((U - e1) * U + e2) % p)) % p     # x^3 - e1 x^2 + e2 x  =  x(x(x-e1)+e2)
    m = lut[V]
    W, X = V[m], U[m]
    if W.size == 0:
        return 0, 0, []
    d1 = (3 * X * X - 2 * e1 * X + e2) % p
    d2 = (6 * X - 2 * e1) % p
    w = np.where(d1 == 0, np.where(d2 == 0, 3, 2), 1)          # root multiplicity
    vals, inv = np.unique(W, return_inverse=True)
    tot = np.bincount(inv, weights=w)
    split = tot == 3
    d = np.bincount(inv)[split]                 # distinct mu_n-preimages of each SPLIT value
    one = np.zeros(vals.size, dtype=bool)       # which split value's multiset contains 1
    j = np.nonzero(X == 1)[0]
    if j.size:
        one[inv[j[0]]] = True
    return int(d.size), int(W.size), list(zip(d.tolist(), one[split].tolist()))


# ----------------------------------------------------------------------------- part 1: the scan

def scan(n, p, chunk=256, report=None):
    """detect every h >= 3 fibre up to rotation.  returns (h_max_seen, n_candidates, n_h3)"""
    U = np.asarray(mu(n, p), dtype=np.int64)
    lut = np.zeros(p, dtype=bool)
    lut[U] = True

    # normalised multisets {1, u_b, u_c}, 0 <= b <= c < n
    b, c = np.triu_indices(n)
    ub, uc = U[b], U[c]
    E1 = (1 + ub + uc) % p
    E2 = (ub + uc + ub * uc % p) % p
    Z = np.unique(E1.astype(np.int64) * p + E2.astype(np.int64))     # dedupe: h>=2 shares syndromes
    e1s, e2s = (Z // p).astype(np.int64), (Z % p).astype(np.int64)

    U2 = (U * U) % p
    U3 = (U2 * U) % p
    cand, h3, hmax, Rmax = [], 0, 0, 0
    for s in range(0, Z.size, chunk):
        a1 = e1s[s:s + chunk, None]
        a2 = e2s[s:s + chunk, None]
        V = (U3[None, :] - a1 * U2[None, :] + a2 * U[None, :]) % p
        R = lut[V].sum(axis=1)
        Rmax = max(Rmax, int(R.max()))
        # a split value has >= 2 distinct preimages (3 unless the multiset is degenerate {x,x,y}),
        # and by disjointness the members of a fibre share no element, so h >= 3  =>  R >= 6.
        for i in np.nonzero(R >= 6)[0]:
            hh, _, _ = h_of_z(U, lut, p, int(e1s[s + i]), int(e2s[s + i]))
            hmax = max(hmax, hh)
            if hh >= 3:
                h3 += 1
                cand.append((int(e1s[s + i]), int(e2s[s + i]), hh))
    return hmax, Rmax, Z.size, h3, cand


def do_scan(n, k):
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    if k <= 0:
        k = len(W)
    print(f"n = {n}:  {len(W)} primes in window; scanning the {k} nearest the floor "
          f"(densest for collisions)")
    # NB: 'h|R>=6' is the max h among the R >= 6 CANDIDATES only -- h is not evaluated elsewhere,
    # because R >= 6 is necessary for h >= 3.  It is not the true h_max (which is >= 1 everywhere).
    print(f"{'p':>9} {'p/n^2':>6} {'#norm z':>9} {'max R':>6} {'h|R>=6':>7} {'#h>=3':>7} {'sec':>7}")
    worst = 0
    for p in W[:k]:
        t = time.time()
        hmax, Rmax, nz, h3, cand = scan(n, p)
        worst = max(worst, hmax)
        print(f"{p:9d} {p/n**2:6.3f} {nz:9d} {Rmax:6d} {hmax:6d} {h3:7d} {time.time()-t:7.1f}"
              + ("   " + str(cand[:3]) if cand else ""))
        sys.stdout.flush()
    print(f"\n  n = {n}:  h_max over scanned primes = {worst}"
          f"   ->  T_2 = 0 (no fibre with three multisets)" if worst <= 2 else
          f"\n  n = {n}:  h_max = {worst}  ->  T_2 > 0, TAIL IS NONEMPTY")


# ------------------------------------------------------------------------- part 2: the moments

def moments(n):
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    print(f"{'n':>4} {'p':>7} | {'sum R':>10} {'n^2 p':>10} | {'sum R^2':>11} "
          f"{'n^2p+n^3(n-1)':>13} | {'sum R^3':>12} {'n^2p+3n^3(n-1)':>14} {'hard part':>11} "
          f"| {'lam':>5} {'ER^3/Pois':>9}")
    for p in W[:2]:
        U = np.asarray(mu(n, p), dtype=np.int64)
        lut = np.zeros(p, dtype=bool)
        lut[U] = True
        U2, U3 = (U * U) % p, (U * U % p * U) % p
        s1 = s2 = s3 = 0
        for e1 in range(p):                        # brute force over ALL z in F_p^2
            V = (U3[None, :] - e1 * U2[None, :] + np.arange(p, dtype=np.int64)[:, None] * U[None, :]) % p
            R = lut[V].sum(axis=1).astype(np.int64)
            s1 += int(R.sum()); s2 += int((R * R).sum()); s3 += int((R * R * R).sum())
        m1, m2 = n * n * p, n * n * p + n ** 3 * (n - 1)
        m3lo = n * n * p + 3 * n ** 3 * (n - 1)
        lam = n * n / p
        pois3 = (lam + 3 * lam ** 2 + lam ** 3) * p * p
        print(f"{n:4d} {p:7d} | {s1:10d} {m1:10d} | {s2:11d} {m2:13d} | {s3:12d} {m3lo:14d} "
              f"{s3-m3lo:11d} | {lam:5.3f} {s3/pois3:9.4f}"
              f"   {'OK' if s1 == m1 and s2 == m2 else 'FAIL'}")


def pairs(n, p, chunk=256):
    """exact global Sum_z C(h,2) via the orbit factor n/6.

    A colliding pair {A,B} has 6 elements, all distinct (disjointness lemma), so exactly 6 of the
    n rotations put a 1 into A u B, i.e. the pair is visible at exactly 6 of the n syndromes of its
    rotation orbit.  Hence  Sum_{z in F_p^2} C(h(z),2)  =  (n/6) * Sum_{normalised z} C(h(z),2),
    generically.  A DEGENERATE member {x,x,y} contributes only 2 distinct elements, so the exact
    weight of a pair is n/(d_A + d_B) with d = #distinct elements; that is what is used below.
    Cross-checked against a direct census in mode 'brute'.
    """
    U = np.asarray(mu(n, p), dtype=np.int64)
    lut = np.zeros(p, dtype=bool); lut[U] = True
    b, c = np.triu_indices(n)
    ub, uc = U[b], U[c]
    Z = np.unique(((1 + ub + uc) % p).astype(np.int64) * p + ((ub + uc + ub * uc % p) % p).astype(np.int64))
    e1s, e2s = (Z // p).astype(np.int64), (Z % p).astype(np.int64)
    U2 = (U * U) % p; U3 = (U2 * U) % p
    I, hmax, h3 = 0, 0, 0
    for s in range(0, Z.size, chunk):
        V = (U3[None, :] - e1s[s:s + chunk, None] * U2[None, :] + e2s[s:s + chunk, None] * U[None, :]) % p
        R = lut[V].sum(axis=1)
        for i in np.nonzero(R >= 4)[0]:          # h >= 2 needs two disjoint split fibres
            hh, _, d = h_of_z(U, lut, p, int(e1s[s + i]), int(e2s[s + i]))
            # Count only pairs with a member containing 1 -- at a syndrome with a nontrivial
            # rotation stabiliser (e_1 = 0, or (0,0) where the stabiliser is all of mu_n) the other
            # pairs are NOT sightings of this normalisation.  By disjointness at most one member of
            # a pair contains 1, so there is no double count.
            hmax = max(hmax, hh)
            h3 += hh >= 3
            for a in range(hh):
                if not d[a][1]:
                    continue
                for b in range(hh):
                    if b != a:
                        I += Fraction(n, d[a][0] + d[b][0])
    assert I.denominator == 1, I
    return int(I), hmax, h3


def do_pairs(n, k):
    """calibrate the Poisson model for h on the h>=2 statistic, where we have banked truth"""
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    M = (n + 2) * (n + 1) * n // 6
    if k <= 0:
        k = len(W)
    print(f"n = {n}:  {len(W)} primes in window, scanning {k} from the floor.  "
          f"M = {M}, free term M/2 = {M/2/n**3:.4f} n^3")
    print(f"{'p':>9} {'p/n^2':>6} {'Sum C(h,2)':>11} {'/n^3':>9} {'h_max':>6} {'#h>=3':>7} "
          f"{'Poisson':>10} {'ratio':>6} {'sec':>6}")
    tot = worst = worst3 = 0
    for p in W[:k]:
        t = time.time()
        K, hm, h3 = pairs(n, p)
        pred = M * M / (2 * p * p)
        tot = max(tot, K); worst = max(worst, hm); worst3 += h3
        print(f"{p:9d} {p/n**2:6.3f} {K:11d} {K/n**3:9.6f} {hm:6d} {h3:7d} {pred:10.1f} "
              f"{K/pred:6.2f} {time.time()-t:6.1f}")
        sys.stdout.flush()
    print(f"\n  n = {n}:  sup_p Sum_z C(h,2) = {tot} = {tot/n**3:.6f} n^3 ;  h_max = {worst} ;  "
          f"T_2 {'= 0 (tail empty)' if worst <= 2 else '> 0'} ;  normalised h>=3 sightings {worst3}")


def do_brute(n, k):
    """ground truth: direct census over all C(n+2,3) multisets, for validating 'pairs'"""
    W = [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]
    print(f"{'n':>5} {'p':>9} {'brute Sum C(h,2)':>17} {'rot-normalised':>15} {'h_max':>6}")
    for p in W[:k]:
        U = np.asarray(mu(n, p), dtype=np.int64).tolist()
        d = defaultdict(int)
        for i in range(n):
            for j in range(i, n):
                sij, qij = U[i] + U[j], U[i] ** 2 + U[j] ** 2
                for kk in range(j, n):
                    d[((sij + U[kk]) % p, (qij + U[kk] ** 2) % p)] += 1
        K = sum(v * (v - 1) // 2 for v in d.values())
        K2, hm, _ = pairs(n, p)
        print(f"{n:5d} {p:9d} {K:17d} {K2:15d} {max(d.values()):6d}"
              f"   {'OK' if K == K2 and hm == max(d.values()) else 'FAIL'}")


if __name__ == "__main__":
    if sys.argv[1] == "brute":
        do_brute(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 4)
    elif sys.argv[1] == "pairs":
        do_pairs(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 6)
    elif sys.argv[1] == "moments":
        for n in [int(a) for a in sys.argv[2:]] or [8, 16]:
            moments(n)
    else:
        do_scan(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 8)
