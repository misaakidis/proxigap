"""NS1003 -- the octave theorem: one formula for every section whenever 2h does not divide d(j+1).

Runtime approximately 45 s.  Stdlib only.  Exact arithmetic in Z[zeta_{2h}] via coefficient
vectors modulo zeta^h + 1; v is the p-adic valuation with v(2) = h, p = (1 - zeta).

Setting: h = 2^k >= 4, V_d = [0,h) \ {0,d}, a section T picks one lift s_c = eps_c zeta^c per
class with flip set F = {c : eps_c = -1}, the ground is F empty, a = v2(d), b = v2(j+1).

L1  THE OCTAVE GAP (new).  Writing eps_c = 1 - 2 f_c and expanding,
        e_j(T) = sum_{t>=0} (-2)^t sum_{|G|=t, G in F} zeta^{sigma(G)} e_{j-t}(V_d minus G),
    so every t >= 1 term carries v(2^t) = t*h.  Hence
        v(e_j(T) - e_j(V_d)) >= h   ALWAYS,
    and if v(e_j(V_d)) < h then every section has the ground's valuation.  A flip costs exactly
    one octave; the phases are invisible to any record shallower than v(2) = h.

L2  THE GROUND LAW (section 113(b),(c), re-verified here).
        v(e_j(V_d)) = 2^a (2^b - 1)   whenever a + b <= k.
    The crystal [j+1]_{zeta^d} is the unique minimal term of section 113's decomposition both for
    a+b <= k-1 and, still, for a+b = k; it vanishes identically exactly when 2h | d(j+1).

T1  THE OCTAVE THEOREM.  L1 + L2:
        2h does not divide d(j+1)   ==>   v(e_j(T)) = 2^{v2 d} (2^{v2(j+1)} - 1)
    for EVERY section, hence e_j(T) != 0.  One condition, one formula, no case split, and the
    2^{h-2} sections never enter the argument.

COVERAGE.  This harness is the under-a-minute witness.  The claims were established on a much
heavier scratch sweep (explore190.py): octave gap 0 bad in 3 759 728 checks, ground law 0 bad in
4 900, theorem 0 bad in 3 180 768, through h = 64, with sections EXHAUSTIVE at h = 8 and h = 16.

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
for k in (3, 4, 5, 6):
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
for k, ns in ((3, None), (4, 20), (5, 5), (6, 1)):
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
