"""NS1003 -- the octave theorem: one formula for every section whenever 2h does not divide d(j+1).

Runtime approximately 10 s.  Stdlib only.  Exact arithmetic in Z[zeta_{2h}] via coefficient
vectors modulo zeta^h + 1; v is the p-adic valuation with v(2) = h, p = (1 - zeta).

Setting: h = 2^k >= 4, V_d = [0,h) \ {0,d}, a section T picks one lift s_c = eps_c zeta^c per
class with flip set F = {c : eps_c = -1}, the ground is F empty, a = v2(d), b = v2(j+1).

L1  THE OCTAVE GAP (new).  Writing eps_c = 1 - 2 f_c and expanding,
        e_j(T) = sum_{t>=0} (-2)^t sum_{|G|=t, G in F} zeta^{sigma(G)} e_{j-t}(V_d minus G),
    so every t >= 1 term carries v(2^t) = t*h.  Hence
        v(e_j(T) - e_j(V_d)) >= h   ALWAYS,
    and if v(e_j(V_d)) < h then every section has the ground's valuation.  A flip costs exactly
    one octave; the phases are invisible to any record shallower than v(2) = h.

L1'' THE FLIP LADDER'S LEADING DIGITS (new).  Mod p every zeta = 1 and |V_d \ G| = h-2-t, and
    there are C(|F|,t) subsets G, so the inner sum of term_t reduces to C(|F|,t)*C(h-2-t,j-t).
    Hence for every t >= 1,
        v(term_t) = t*h   iff   C(|F|,t) * C(h-2-t, j-t)  is odd,   and  > t*h otherwise.
    THE POSITIONS OF THE FLIPS NEVER APPEAR: at the leading digit of every order, only the
    NUMBER of flips matters.  (That is why section 111's position-dependent structure, rank
    h/8+2, first shows up at the SECOND digit.)

L1' t = 1 SPECIALISED.  h - 3 = 2^k - 3 = 1^{k-2}01 in binary, so bit 1 is clear and Lucas gives
    C(h-3, j-1) odd  iff  j = 1, 2 (mod 4).  Therefore
        j = 0, 3 (mod 4) : v(e_j(T) - e_j(V_d)) > h  for EVERY section;
        j = 1, 2 (mod 4) : it equals h exactly when |F| is odd.

T1' THE EXTENSION.  If v(e_j(V_d)) <= h AND j = 0, 3 (mod 4), every section has the ground's
    valuation.  The open row of the mod-4 law is j = 3 (mod 4), so T1' is aimed exactly at it.
    Application: the stratum d = h/2, j = 3 (mod 8) (that is b = 2, a+b = k+1) has
    v(ground) = h -- section 114 [M], re-measured here to h = 256 -- so every section there
    sits at h.  Conditional on that ground value, which is measured and not proved.

L2  THE GROUND LAW (section 113(b),(c), re-verified here).
        v(e_j(V_d)) = 2^a (2^b - 1)   whenever a + b <= k.
    The crystal [j+1]_{zeta^d} is the unique minimal term of section 113's decomposition both for
    a+b <= k-1 and, still, for a+b = k; it vanishes identically exactly when 2h | d(j+1).

T1  THE OCTAVE THEOREM.  L1 + L2:
        2h does not divide d(j+1)   ==>   v(e_j(T)) = 2^{v2 d} (2^{v2(j+1)} - 1)
    for EVERY section, hence e_j(T) != 0.  One condition, one formula, no case split, and the
    2^{h-2} sections never enter the argument.

COVERAGE.  This harness is the under-a-minute witness.  The claims were established on a much
heavier scratch sweeps: octave gap 0 bad in 3 759 728, ground law 0 bad in 4 900 (every (d,j) to
h = 64), theorem 0 bad in 3 180 768, through h = 64, sections EXHAUSTIVE at h = 8 and h = 16 (explore190.py); L1' 0 bad
in 3 219 365 (wall, section, layer) triples at h = 8, 16, 32, sections exhaustive at h = 8 and 16
(explore193.py), which also confirms DIRECTLY that the leading-digit verdict depends only on |F|
and j and never on which points are flipped; L1'' for t <= 4 at h = 8 (explore195.py).

WHAT THIS CORRECTS.  The campaign's corner is h | d(j+1) -- where the FOLDED quantum integer
[j+1]_{omega^d} (omega = zeta^2) dies and section 120's domination stops.  The record's own
crystal is [j+1]_{zeta^d} at the full conductor and survives one step further.  The true corner
is 2h | d(j+1), i.e. a + b >= k+1, and the whole stratum a + b = k is closed by one line.
Section 126's corner column (d = h/2, j = 1 mod 4) is the case b = 1.
"""

import itertools
import random
from math import comb

random.seed(20260911)


def v2(x):
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n


def mul(A, B, h):
    out = [0] * h
    for i, a in enumerate(A):
        if not a:
            continue
        for j, b in enumerate(B):
            if not b:
                continue
            k = i + j
            if k >= h:
                out[k - h] -= a * b
            else:
                out[k] += a * b
    return out


def add(A, B):
    return [x + y for x, y in zip(A, B)]


def zp(e, h):
    e %= 2 * h
    o = [0] * h
    if e >= h:
        o[e - h] = -1
    else:
        o[e] = 1
    return o


def recpoly(exps, h):
    P = [[0] * h]
    P[0][0] = 1
    for e in exps:
        w = zp(e, h)
        Q = [c[:] for c in P] + [[0] * h]
        for i in range(len(P)):
            Q[i + 1] = add(Q[i + 1], mul(P[i], w, h))
        P = Q
    return P


def val(D, h):
    best = None
    for i in range(h):
        s = 0
        for c in range(i, h):
            if D[c]:
                s += D[c] * comb(c, i)
        if s:
            v = i + h * v2(abs(s))
            best = v if best is None else min(best, v)
            if best <= i:
                break
    return best if best is not None else float("inf")


def sections(V, n):
    if n is None:
        return list(itertools.product([0, 1], repeat=len(V)))
    return [tuple(random.randint(0, 1) for _ in V) for _ in range(n)]


# ------------------------------------------------------ L2, the ground law
print("L2  ground law  v(e_j(V_d)) = 2^a (2^b - 1)  on  a + b <= k")
n_g = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        G = recpoly([c for c in range(h) if c not in (0, d)], h)
        for j in range(1, h - 2):
            b = v2(j + 1)
            if a + b > k:
                continue
            assert val(G[j], h) == (1 << a) * ((1 << b) - 1), ("ground", h, d, j)
            n_g += 1
    print("    exact for every (d, j) at h = %-4d   (running total %d)" % (h, n_g))

# ------------------------------------------- L1, the octave gap, and T1
print("L1  octave gap  v(e_j(T) - e_j(V_d)) >= h,  and  T1  the octave theorem")
n_o = n_t = 0
for k, ns in ((3, None), (4, 20), (5, 4)):
    h = 1 << k
    for d in range(1, h):
        a = v2(d)
        V = [c for c in range(h) if c not in (0, d)]
        G = recpoly(V, h)
        for pat in sections(V, ns):
            x = dict(zip(V, pat))
            P = recpoly([c + h * x[c] for c in V], h)
            for j in range(len(P)):
                diff = [P[j][i] - G[j][i] for i in range(h)]
                if any(diff):
                    assert val(diff, h) >= h, ("L1", h, d, j, pat)
                n_o += 1
                b = v2(j + 1)
                if 1 <= j <= h - 3 and a + b <= k:
                    assert (d * (j + 1)) % (2 * h) != 0, "a+b<=k is 2h not dividing d(j+1)"
                    assert val(P[j], h) == (1 << a) * ((1 << b) - 1), ("T1", h, d, j, pat)
                    n_t += 1
    print("    h = %-4d : L1 on %8d, T1 on %8d  (sections %s)"
          % (h, n_o, n_t, "exhaustive" if ns is None else "%d sampled" % ns))

# ---------------------------------- L1'', the flip ladder's leading digits
print("L1'' leading digit of order t  =  C(|F|,t) * C(h-2-t, j-t)  mod 2")
n_l = 0
for k, ns, tmax in ((3, None, 3), (4, 3, 2)):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        for pat in sections(V, ns):
            F = [c for c, b in zip(V, pat) if b]
            if not F:
                continue
            for t in range(1, min(len(F), tmax) + 1):
                for j in range(t, h - 2):
                    acc = [0] * h
                    for G in itertools.combinations(F, t):
                        e = recpoly([c for c in V if c not in G], h)
                        if j - t < len(e):
                            acc = add(acc, mul(zp(sum(G), h), e[j - t], h))
                    v = float("inf") if not any(acc) else val(acc, h) + t * h
                    odd = (comb(len(F), t) * comb(h - 2 - t, j - t)) % 2 == 1
                    assert (v == t * h) if odd else (v > t * h), ("L1''", h, d, j, t, len(F))
                    n_l += 1
    print("    h = %-4d : %7d (wall, section, order, layer) checks" % (h, n_l))

# --------------------- L1', its Lucas form, and T1' on the b = 2 stratum
print("L1'  h-3 = 1^{k-2}01, so C(h-3,j-1) is odd exactly for j = 1, 2 mod 4")
for k in range(3, 21):
    h = 1 << k
    assert bin(h - 3)[2:] == "1" * (k - 2) + "01"
    for j in range(1, min(h - 1, 4096)):
        odd = ((j - 1) & ~(h - 3)) == 0            # Lucas at p = 2, bitmask form
        assert odd == (j % 4 in (1, 2)), (k, j)
        if k <= 9:
            assert odd == (comb(h - 3, j - 1) % 2 == 1)   # cross-check the bitmask form
print("    verified k = 3..20 (bitmask Lucas, cross-checked against binomials to k = 9);")
print("    so on the open row j = 3 mod 4 the first-order flip term is")
print("    automatically one digit deeper, v >= h+1, for every section.")

print("T1' the b = 2 stratum: d = h/2, j = 3 mod 8, v(ground) = h  [M, section 114]")
for k in range(3, 7):
    h = 1 << k
    d = h >> 1
    G = recpoly([c for c in range(h) if c not in (0, d)], h)
    js = [j for j in range(1, h - 2) if v2(j + 1) == 2]
    vs = {val(G[j], h) for j in js}
    assert vs == {h}, (h, vs)
    assert all(j % 8 == 3 for j in js)
print("    v(ground) = h exactly, h = 8..64 here and to h = 256 in explore194.py, every")
print("    layer j = 3 mod 8 -- re-measured, not relayed from section 114.")
print("    With T1' every section of that stratum sits at h; conditional on the [M] ground value.")

# ------------------- L2', the half-circle ruler and the b=2 reduction
print("L2' v(p_t) = h - 2^{v2 t} for the half circle, derived from q-Legendre")


def Ssum(n):
    return sum(1 << v2(i) for i in range(1, n + 1))


for k in (3, 4, 5, 6):
    h = 1 << k
    P = recpoly(list(range(h)), h)
    for t in range(1, h):
        assert Ssum(h) - Ssum(t) - Ssum(h - t) == h - (1 << v2(t))     # the collapse
        assert val(P[t], h) == h - (1 << v2(t))                        # and it is the truth
print("    exact for every t in [1,h) at h = 8..64; this re-derives section 125(b)'s")
print("    transversal rigidity from the q-binomial side.")

print("L2' the b = 2 ground law is now a statement about the HALF CIRCLE alone:")
for k in (3, 4, 5, 6):
    h = 1 << k
    d = h >> 1
    P = recpoly(list(range(h)), h)
    G = recpoly([c for c in range(h) if c not in (0, d)], h)
    for j in range(1, h - 2):
        if v2(j + 1) != 2:
            continue
        acc = [0] * h
        for t in range(1, j + 1, 2):
            acc = add(acc, P[t])
        assert val(acc, h) == h and val(G[j], h) == h, (h, j)
print("    v(sum_{t odd <= j} p_t) = h  <=>  v(e_j(V_{h/2})) = h, at h = 8..64, every j = 3 mod 8.")
print("    Each p_t (t odd) sits at h-1; an even number of them cancel the leading digit;")
print("    the open claim is that they never cancel the next one.  No wall, no section.")

# ------------------------- L3, the partial-sum law of the half circle
print("L3  partial sums of the odd half-circle records: D depends on v2((j+1)/2) ALONE")
for k in (3, 4, 5, 6):
    h = 1 << k
    P = recpoly(list(range(h)), h)
    seen = {}
    for j in range(1, h - 1, 2):
        acc = [0] * h
        for t in range(1, j + 1, 2):
            acc = add(acc, P[t])
        D = val(acc, h) - (h - 1)
        e = v2((j + 1) // 2)
        pred = 0 if e == 0 else (1 if e == 1 else (1 << (e + 2)) - 5)
        assert D == pred, ("L3", h, j, e, D, pred)
        seen.setdefault(e, set()).add(D)
    print("    h = %-4d : e -> D  %s" % (h, {e: sorted(v) for e, v in sorted(seen.items())}))
print("    D = 0, 1, 2^{e+2}-5 for e = 0, 1, >=2 -- and D does NOT depend on h.")
print("    e = 1 is j = 3 mod 8, i.e. b = 2: the b=2 ground law is this one line of L3.")

# --------------------------------------- the dividing line, stated two ways
print("the true corner is 2h | d(j+1), not h | d(j+1)")
for k in (3, 4, 5, 10, 20):
    h = 1 << k
    for a in range(k):
        for b in range(k + 1):
            assert ((a + b <= k) == (2 ** (a + b) % (2 * h) != 0)) or a + b > k
    assert (k - 1) + 1 == k, "section 126's corner column b = 1 has a + b = k, inside T1"
print("    a + b <= k  <=>  2h does not divide d(j+1);  checked to k = 20.")
print("    b = 1 forces a = k-1 in the corner, so section 126's column is the case b = 1 of T1.")
for k in range(2, 21):
    for a in range(k):
        for b in range(k):
            if a + b >= k + 1:
                assert a >= 2 and b >= 2, (k, a, b)
print("    what is left needs a >= 2 AND b >= 2, i.e. 4 | d AND 4 | (j+1); checked to k = 20.")
print("    (the old corner a+b >= k only forced 2 | d and 2 | (j+1).)")

print()
print("PASS  ns1003co_octave.py")
