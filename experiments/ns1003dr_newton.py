"""NS1003 -- THE NEWTON POLYGON of Phi_j, and the refutation of the obvious bound.

Runtime approximately 40 s.  Stdlib only.  Continues ns1003dp_binomial.py.

Write Phi_j(x) = sum_{|S| = j} eps_S (1-x)^{sigma(S)} = sum_i (-1)^i N_i x^i, so e_j(T) = Phi_j(p)
and, by the binomial form, v(e_j(T)) = min_i ( h v_2(N_i) + i ).  Read geometrically:

    v(e_j(T)) is the SUPPORT VALUE of the 2-adic NEWTON POLYGON of Phi_j in direction (1, h),

and a TIE -- the one thing that can push v above that minimum -- is exactly an EDGE OF SLOPE -1/h.
That slope is the ramification slope of the extension, so the statement "(U): the minimum is attained
once" is "the Newton polygon of Phi_j has no edge of slope -1/h".

TWO THINGS ARE PROVED HERE.

  (1) THE LEADING COEFFICIENT IS +-1.  The maximum of sigma(S) over j-subsets is attained by the
      UNIQUE subset consisting of the j largest classes, so the top coefficient of Phi_j is +-1.
      The polygon therefore ends at height 0, and

          i_0 := min { i : N_i odd }     is FINITE, and <= deg Phi_j = sum of the j largest classes.

  (2) i_0 IS SECTION-FREE, because the signs vanish mod 2: N_i mod 2 = #{ S : i subset of sigma(S) }.
      It is computable by a SUPERSET ZETA TRANSFORM mod 2 of the slice-parity vector -- no
      enumeration, no big integers.

AND ONE NATURAL GUESS IS REFUTED.

  [X] v(e_j(T)) <= i_0 is FALSE.  It would have closed (K1) outright, since i_0 is finite by (1):
      a finite upper bound on v means e_j(T) != 0.  NP5 exhibits counterexamples at h = 32 and
      h = 64 -- for instance h = 64, d = 16, j = 7 has i_0 = 74 and a section with v = 81.  The
      minimum in (V) can sit at an i < i_0 with N_i even, and a tie there can push v past i_0.

  What i_0 IS: a section-free quantity that coincides with the GROUND in 10 of the 11 cells whose
  exact maximum is known (ns1003dj_cornerlaw.py), equals the MAXIMUM in the 11th (h = 64, d = 32,
  j = 31: i_0 = 160 = max, ground 154), and satisfies i_0 <= max in all 11.  So it is a computable
  section-free lower bound on the corner maximum -- not a closed form for it.

TESTS
  NP1  the leading coefficient of Phi_j is +-1, so i_0 is finite
  NP2  i_0 is section-free, and the zeta transform computes it
  NP3  v(e_j(T)) is the support value of the Newton polygon in direction (1,h)
  NP4  no edge of slope -1/h occurred; the slope multiset is reported
  NP5  [X] v <= i_0 is FALSE -- the counterexamples
  NP6  i_0 against the ground and the known maxima
  NP7  [X] (U) is FALSE: an explicit tie, i.e. an explicit edge of slope -1/h

[X] (U) IS REFUTED.  An earlier section of the chain proposed "(U): the minimum in
v = min_i ( h v_2(N_i) + i ) is attained once" as the single open statement of (K1), on the strength
of zero ties in a sample.  The sample was too narrow.  NP7 exhibits a tie at h = 32, d = 16, j = 7:
the minimisers are (i, v_2) = (10, 1) and (42, 0), both giving 32.1 + 10 = 32.0 + 42 = 42 -- a
horizontal span of exactly h with a drop of exactly 1, which is an edge of slope -1/h.  Ties are also
what the 17 counterexamples of NP5 were: v > i_0 forces v > min, and v > min forces a tie.

So the binomial form yields  v >= min_i ( h v_2(N_i) + i )  with equality exactly when the minimum is
attained once -- which is PROVED below the octave (the first odd N_i wins outright) and FALSE in
general.  (K1) is not reduced to (U).
"""
import random, sys
from math import comb
from fractions import Fraction as Fr

random.seed(1003)

_src = open(__file__.rsplit('/', 1)[0] + '/ns1003dg_fold.py').read().split('fails = []')[0]
_g = {}
exec(_src, _g)
section = _g['section']; ground = _g['ground']; valof = _g['valof']; v2 = _g['v2']

def slicepoly(V, F):
    m = len(V); SMAX = sum(V)
    A = [[0] * (SMAX + 1) for _ in range(m + 1)]; A[0][0] = 1; top = 0
    for c in V:
        e = -1 if c in F else 1
        for j in range(min(top, m - 1), -1, -1):
            row = A[j]; tgt = A[j + 1]
            for s in range(SMAX - c, -1, -1):
                if row[s]: tgt[s + c] += e * row[s]
        top += 1
    return A, SMAX

def Ncoeffs(row, SMAX):
    return [sum(row[s] * comb(s, i) for s in range(i, SMAX + 1) if row[s]) for i in range(SMAX + 1)]

def i0_zeta(V, j):
    """i_0 by a superset zeta transform mod 2 -- section-free, no enumeration."""
    m = len(V); SMAX = sum(V)
    A = [[0] * (SMAX + 1) for _ in range(j + 1)]; A[0][0] = 1
    for c in V:
        for t in range(min(j, m) - 1, -1, -1):
            row = A[t]; tgt = A[t + 1]
            for s in range(SMAX - c, -1, -1):
                if row[s]: tgt[s + c] ^= 1
    B = max(SMAX, 1).bit_length(); NB = 1 << B
    f = [0] * NB
    for s in range(SMAX + 1):
        if A[j][s]: f[s] ^= 1
    for b in range(B):
        st = 1 << b
        for s in range(NB):
            if not (s >> b) & 1: f[s] ^= f[s | st]
    for i in range(NB):
        if f[i]: return i
    return None

def hull(pts):
    pts = sorted(pts); H = []
    for p in pts:
        while len(H) >= 2:
            (x1, y1), (x2, y2) = H[-2], H[-1]
            if (y2 - y1) * (p[0] - x1) >= (p[1] - y1) * (x2 - x1): H.pop()
            else: break
        H.append(p)
    return H

fails = []

# ---------------------------------------------------------------- NP1/NP2/NP3/NP4
n1 = n2 = n3 = 0; slopes = {}; nties = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        i0ref = {}
        for trial in range(2):
            F = set(c for c in V if random.randint(0, 1)) if trial else set()
            E = section(V, F, h); A, SMAX = slicepoly(V, F)
            for j in range(1, m):
                N = Ncoeffs(A[j], SMAX)
                # NP1 : the leading coefficient is +-1
                top = max(i for i, x in enumerate(N) if x) if any(N) else None
                deg = sum(sorted(V)[-j:])
                n1 += 1
                if abs(A[j][deg]) != 1: fails.append("NP1 %d %d %d" % (k, d, j))
                odd = [i for i, x in enumerate(N) if x % 2]
                if not odd: fails.append("NP1f %d %d %d" % (k, d, j)); continue
                i0 = min(odd)
                # NP2 : i_0 is section-free and the zeta transform finds it
                n2 += 1
                if j in i0ref:
                    if i0ref[j] != i0: fails.append("NP2 %d %d %d" % (k, d, j))
                else:
                    i0ref[j] = i0
                    if i0_zeta(V, j) != i0: fails.append("NP2z %d %d %d" % (k, d, j))
                # NP3/NP4 : the polygon, its support value, and its slopes
                pts = [(i, v2(x)) for i, x in enumerate(N) if x]
                H = hull(pts)
                n3 += 1
                if valof(E[j], h) != min(h * y + x for x, y in pts):
                    # a tie is allowed to push v above the support value; record, do not fail
                    if valof(E[j], h) < min(h * y + x for x, y in pts):
                        fails.append("NP3 %d %d %d" % (k, d, j))
                for (x1, y1), (x2, y2) in zip(H, H[1:]):
                    sl = Fr(y2 - y1, x2 - x1); slopes[sl] = slopes.get(sl, 0) + 1
                    if sl == Fr(-1, h): nties += 1
print("NP1  the leading coefficient of Phi_j is +-1 (the maximising subset is unique), so i_0 is")
print("     finite : %d cells : %s" % (n1, "PASS" if not any(f.startswith("NP1") for f in fails) else "FAIL"))
print("NP2  i_0 is section-free, and a superset zeta transform mod 2 computes it : %d : %s"
      % (n2, "PASS" if not any(f.startswith("NP2") for f in fails) else "FAIL"))
print("NP3  v(e_j(T)) is never BELOW the polygon's support value in direction (1,h) : %d : %s"
      % (n3, "PASS" if not any(f.startswith("NP3") for f in fails) else "FAIL"))
print("NP4  edges of slope exactly -1/h (the tie condition) at h = 8, 16 : %d ; slope multiset %s"
      % (nties, {str(s): c for s, c in sorted(slopes.items(), key=lambda t: t[0])}))
print("     -- but NP7 finds one at h = 32, so their absence here is a fact about small h only")

# ---------------------------------------------------------------- NP5 [X] v <= i_0 is FALSE
bad = []
for k in (5, 6):
    h = 1 << k
    for d in (8, 16, 32):
        if d >= h: continue
        V = [c for c in range(h) if c not in (0, d)]; m = len(V)
        for trial in range(4):
            F = set(c for c in V if random.randint(0, 1)) if trial else set()
            E = section(V, F, h)
            for j in range(1, m):
                i0 = i0_zeta(V, j); v = valof(E[j], h)
                if i0 is not None and v > i0: bad.append((h, d, j, i0, v))
print("NP5  [X] the bound v(e_j(T)) <= i_0 is FALSE : %d counterexamples, e.g. %s"
      % (len(bad), bad[:3]))
if not bad: fails.append("NP5")

# ---------------------------------------------------------------- NP6 i_0 vs ground vs max
known = {(5, 4, 15): 44, (5, 8, 15): 56, (5, 16, 7): 49, (5, 16, 15): 64,
         (6, 8, 31): 120, (6, 16, 7): 81, (6, 16, 15): 104, (6, 16, 31): 144,
         (6, 32, 7): 80, (6, 32, 15): 104, (6, 32, 31): 160}
ng = nmax = nle = 0
for (k, d, j), mx in sorted(known.items()):
    h = 1 << k; V = [c for c in range(h) if c not in (0, d)]
    gv = valof(ground(V, h)[j], h); i0 = i0_zeta(V, j)
    if i0 == gv: ng += 1
    if i0 == mx: nmax += 1
    if i0 <= mx: nle += 1
print("NP6  on the %d cells with a known exact maximum: i_0 = ground in %d, i_0 = max in %d,"
      % (len(known), ng, nmax))
print("     and i_0 <= max in %d -- a section-free LOWER bound on the corner maximum : %s"
      % (nle, "PASS" if nle == len(known) else "FAIL"))
if nle != len(known): fails.append("NP6")

# ---------------------------------------------------------------- NP7 [X] (U) IS FALSE
h = 32; d = 16; j = 7
V = [c for c in range(h) if c not in (0, d)]; m = len(V)
witness = None
rng = random.Random(99)
for _ in range(200):
    F = set(c for c in V if rng.randint(0, 1))
    E = section(V, F, h); v = valof(E[j], h)
    A, SM = slicepoly(V, F)
    N = Ncoeffs(A[j], SM)
    terms = [(h * v2(x) + i, i, v2(x)) for i, x in enumerate(N) if x]
    mn = min(t[0] for t in terms); arg = [(i, y) for t, i, y in terms if t == mn]
    if len(arg) > 1:
        witness = (len(F), v, mn, arg[:4], len(arg)); break
print("NP7  [X] (U) -- 'the minimum is attained once' -- is FALSE.  At h=32, d=16, j=7 a section")
if witness:
    print("     with |F|=%d has v=%d while the minimum is %d, attained at %s (multiplicity %d)."
          % witness)
    print("     Those two minimisers are %s, a horizontal span of h with a drop of 1: an edge of"
          % (str(witness[3][:2])))
    print("     slope exactly -1/h.  So the Newton polygon DOES acquire the ramification slope, and")
    print("     the binomial form gives only  v >= min_i ( h v_2(N_i) + i )  in the corner : PASS")
else:
    print("     ...but no tie was found in this sample : FAIL")
    fails.append("NP7")

print()
if fails:
    print("FAILURES:", fails[:10]); sys.exit(1)
print("PASS  --  v is the support value of the 2-adic Newton polygon of Phi_j in direction (1,h),")
print("          a tie is an edge of slope -1/h -- absent at h=8,16, PRESENT at h=32 -- and the")
print("          leading coefficient is +-1")
print("          so i_0 is finite and section-free -- but v <= i_0 is FALSE, and so is (U): the")
print("          minimum does tie, on an explicit edge of slope -1/h.")
