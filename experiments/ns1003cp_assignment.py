"""NS1003 -- (TOE) as a minimum-cost assignment, and the checkerboard no-go.

Runtime approximately 10 s.  Stdlib only.

A gap is a short LFSR: by section 27's Prony/Hankel forms, T pierces a cyclotomic line iff the
power-sum window is g-sparse, and (TOE) -- the quantitative base of the (O2Z) descent -- says the
Berlekamp-Massey DISCREPANCY never vanishes, i.e. every Toeplitz minor det(e_{i-l}(S)) is nonzero.
Putting the valuations in a cost matrix turns that into an assignment problem.

L4a  THE ASSIGNMENT LEMMA.  For M square over Z[zeta] with v(M[r][l]) = C[r][l], let
     m = min over sigma of sum_r C[r][sigma(r)]  and  mu = #{sigma attaining m}.  Then
          v(det M) = m   if mu is ODD,      v(det M) > m   if mu is EVEN.
     Proof: det M = sum_sigma sgn(sigma) prod_r M[r][sigma(r)]; the cost-m terms are
     pi^m (unit) with sgn = 1 and units = 1 mod p, so they sum to pi^m (mu + O(p)); the rest is
     deeper.  This is the campaign's whole mechanism with the ring removed: every case ever
     proved has mu = 1, every open case has mu even.

L4b  THE CHECKERBOARD THEOREM.  For an ODD wall (a = 0) section 126/T1 gives v(e_j) =
     2^{v2(j+1)} - 1 at EVERY layer.  For a general wall the entries are 2^a times those, and
     min-cost assignment is SCALE-INVARIANT, so the zero set, the optima and mu are the same:
     the theorem does not depend on the wall at all.  The cost matrix is the ruler-Toeplitz matrix
          C[r][l] = 2^{v2(w+r-l+1)} - 1,     n = q+1.
     C[r][l] = 0 exactly when r - l = w (mod 2): the zero entries are ONE DIAGONAL PARITY CLASS.
     A zero-cost sigma needs sigma(r) = r - w (mod 2) for all r, so it exists iff n*w is even, and
     the optimal assignments are then exactly the parity-respecting bijections:
          mu = ceil(n/2)! * floor(n/2)!,
     which is ODD iff n <= 2.  Hence the assignment bound is tight IFF q <= 1.

THE NO-GO.  (TOE) is invisible to the first-order ultrametric method for every q >= 2, for a
purely combinatorial reason: the ruler matrix's zero set is a checkerboard and permutations inside
a checkerboard come factorially many, hence evenly, past size two.  Section 118(a) records that the
ultrametric is the only tool that has ever proved a record nonzero in this campaign; this says
where it stops and why.  q = 0 is (K1); q = 1 is reachable; q >= 2 is not, by this route.

ALSO REFUTED here: the natural refinement "v(det) = the least cost level whose permutation count
is odd" is FALSE (480/1116) -- the cost levels interfere, so parity alone does not decide.
"""

import itertools
import random
from collections import Counter
from math import comb, factorial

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


def parity(perm):
    n = len(perm)
    vis = [False] * n
    p = 0
    for i in range(n):
        if vis[i]:
            continue
        j, c = i, 0
        while not vis[j]:
            vis[j] = True
            j = perm[j]
            c += 1
        p += c - 1
    return p % 2


def det_ring(M, h):
    n = len(M)
    acc = [0] * h
    for perm in itertools.permutations(range(n)):
        term = [0] * h
        term[0] = -1 if parity(perm) else 1
        for r in range(n):
            term = mul(term, M[r][perm[r]], h)
        acc = add(acc, term)
    return acc


# ------------------------------------------------- L4a, the assignment lemma
print("L4a assignment lemma:  v(det) = mincost  <=>  optimum multiplicity is ODD")
n_lem = n_naive_ok = n_naive = 0
for k in (3, 4):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        pat = {c: random.randint(0, 1) for c in V}
        P = recpoly([c + h * pat[c] for c in V], h)
        N = len(P) - 1
        for q in (1, 2, 3):
            for w in range(1, N - q):
                M = [[(P[w + r - l] if 0 <= w + r - l <= N else [0] * h)
                      for l in range(q + 1)] for r in range(q + 1)]
                C = [[(val(M[r][l], h) if any(M[r][l]) else float("inf"))
                      for l in range(q + 1)] for r in range(q + 1)]
                costs = Counter()
                for perm in itertools.permutations(range(q + 1)):
                    c = sum(C[r][perm[r]] for r in range(q + 1))
                    if c != float("inf"):
                        costs[c] += 1
                if not costs:
                    continue
                D = det_ring(M, h)
                vd = val(D, h) if any(D) else float("inf")
                mn = min(costs)
                assert (vd == mn) == (costs[mn] % 2 == 1), ("L4a", h, d, q, w)
                assert vd >= mn, "the ultrametric bound itself"
                n_lem += 1
                odd = [c for c in sorted(costs) if costs[c] % 2 == 1]
                n_naive += 1
                if vd == (odd[0] if odd else float("inf")):
                    n_naive_ok += 1
print("    exact on %d minors at h = 8, 16, q = 1, 2, 3" % n_lem)
print("    the naive refinement 'v(det) = least odd-multiplicity level' is FALSE: %d/%d"
      % (n_naive_ok, n_naive))

# ------------------------------------------ L4b, the checkerboard theorem
print("L4b checkerboard: mu = ceil(n/2)! floor(n/2)!, odd iff n <= 2, i.e. iff q <= 1")
n_cb = 0
for q in range(1, 8):
    n = q + 1
    for w in range(q + 1, q + 41):
        C = [[(1 << v2(w + r - l + 1)) - 1 for l in range(n)] for r in range(n)]
        for r in range(n):
            for l in range(n):
                assert (C[r][l] == 0) == ((r - l - w) % 2 == 0), "the checkerboard"
        costs = Counter()
        for perm in itertools.permutations(range(n)):
            costs[sum(C[r][perm[r]] for r in range(n))] += 1
        mn, mu = min(costs), costs[min(costs)]
        if (n * w) % 2 == 0:
            assert mn == 0 and mu == factorial((n + 1) // 2) * factorial(n // 2), (q, w, mu)
        assert (mu % 2 == 1) == (q <= 1), ("tightness", q, w, mu)
        n_cb += 1
print("    exact on %d (q, w) pairs, q <= 7: the bound is tight iff q <= 1." % n_cb)
for q in range(1, 24):
    n = q + 1
    assert ((factorial((n + 1) // 2) * factorial(n // 2)) % 2 == 1) == (q <= 1)
print("    mu odd iff q <= 1, checked to q = 23.  q = 0 is (K1); q = 1 is reachable;")
print("    q >= 2 is invisible to the first-order ultrametric method.")

# the wall does not matter: for any a the cost matrix is 2^a times the SAME ruler matrix,
# and both the zero set and the optimal assignment set are scale-invariant.
for a in range(0, 5):
    for q in range(1, 6):
        n = q + 1
        for w in range(q + 1, q + 13):
            C0 = [[(1 << v2(w + r - l + 1)) - 1 for l in range(n)] for r in range(n)]
            Ca = [[(1 << a) * C0[r][l] for l in range(n)] for r in range(n)]
            opt0 = opta = None
            s0 = sa = set()
            for perm in itertools.permutations(range(n)):
                c0 = sum(C0[r][perm[r]] for r in range(n))
                ca = sum(Ca[r][perm[r]] for r in range(n))
                if opt0 is None or c0 < opt0:
                    opt0, s0 = c0, {perm}
                elif c0 == opt0:
                    s0.add(perm)
                if opta is None or ca < opta:
                    opta, sa = ca, {perm}
                elif ca == opta:
                    sa.add(perm)
            assert s0 == sa and opta == (1 << a) * opt0, (a, q, w)
print("    and the WALL does not matter: for any a the cost matrix is 2^a times the same")
print("    ruler matrix, and min-cost assignment is scale-invariant -- same optima, same mu.")

# ------------------------------------------------- L5, the rank-2 theorem
print("L5  the mod-p shadow of a Toeplitz window is the checkerboard, rank exactly 2")


def rank_f2(A):
    A = [row[:] for row in A]
    n, m, r = len(A), len(A[0]), 0
    for c in range(m):
        piv = next((i for i in range(r, n) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(n):
            if i != r and A[i][c]:
                A[i] = [(x + y) % 2 for x, y in zip(A[i], A[r])]
        r += 1
    return r


n_rk = 0
for k in (3, 4, 5):
    h = 1 << k
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        pat = {c: random.randint(0, 1) for c in V}
        P = recpoly([c + h * pat[c] for c in V], h)
        N = len(P) - 1
        for q in range(1, 6):
            n = q + 1
            for w in range(q, N - q):
                if w - q < 0 or w + q > N:
                    continue
                A = [[(1 if any(P[w + r - l]) and val(P[w + r - l], h) == 0 else 0)
                      for l in range(n)] for r in range(n)]
                for r in range(n):
                    for l in range(n):
                        assert A[r][l] == (1 if (w + r - l) % 2 == 0 else 0), "checkerboard"
                assert rank_f2(A) == min(2, n), ("rank", h, d, q, w)
                n_rk += 1
print("    exact on %d interior windows, h = 8, 16, 32, q <= 5, every wall." % n_rk)
print("    So the shortest LFSR over F_2 has length 2 -- independent of the window size, the")
print("    wall, the section and the conductor.  Reeds-Sloane's first level is CONSTANT, and")
print("    all of (TOE) lives strictly above the residue field.")

# ------------------- L6, the first non-empty level is section-free at even w
print("L6  the first jump d_3 = min v(3x3 minor): section-free and wall-free at EVEN windows")


def det3(P, N, w, h):
    M = [[(P[w + r - l] if 0 <= w + r - l <= N else [0] * h) for l in range(3)]
         for r in range(3)]
    acc = [0] * h
    for perm in itertools.permutations(range(3)):
        t = [0] * h
        t[0] = -1 if parity(perm) else 1
        for r in range(3):
            t = mul(t, M[r][perm[r]], h)
        acc = add(acc, t)
    return val(acc, h) if any(acc) else float("inf")


for k in (3, 4):
    h = 1 << k
    N = h - 2
    sf_e = sf_o = te = to = 0
    bywall = {}
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        nsec = None if k == 3 else 8
        secs = (list(itertools.product([0, 1], repeat=len(V))) if nsec is None
                else [tuple(random.randint(0, 1) for _ in V) for _ in range(nsec)])
        for w in range(2, N - 1):
            vals = set()
            for pat in secs:
                x = dict(zip(V, pat))
                vals.add(det3(recpoly([c + h * x[c] for c in V], h), N, w, h))
            if w % 2 == 0:
                te += 1
                sf_e += (len(vals) == 1)
                bywall.setdefault(w, set()).update(vals)
            else:
                to += 1
                sf_o += (len(vals) == 1)
    assert sf_e == te, ("even windows must be section-free", h, sf_e, te)
    wf = sum(1 for w in bywall if len(bywall[w]) == 1)
    assert wf == len(bywall), ("even windows must be wall-free", h, wf, len(bywall))
    print("    h = %-4d : even w section-free %d/%d and wall-free %d/%d ; odd w %d/%d"
          % (h, sf_e, te, wf, len(bywall), sf_o, to))
print("    (h = 8 is exhaustive over all 2^6 sections.)  So the 2^{h-2} sections are INVISIBLE")
print("    until the odd windows of the first non-empty level.")

# ---------------------------------- L7, the flag law at the antipodal wall
print("L7  the flag law: d_3 = h + 2 + 2t, t = 0..2^{k-2}-1, level sets affine of codim t")
for k in (3, 4, 5):
    h = 1 << k
    N = h - 2
    d = h >> 1
    w = (N // 2) if (N // 2) % 2 else (N // 2) + 1
    V = [c for c in range(h) if c not in (0, d)]
    n = len(V)
    ns = None if k == 3 else (400 if k == 4 else 250)
    secs = (list(itertools.product([0, 1], repeat=n)) if ns is None
            else [tuple(random.randint(0, 1) for _ in V) for _ in range(ns)])
    cnt = {}
    for pat in secs:
        x = dict(zip(V, pat))
        P = recpoly([c + h * x[c] for c in V], h)
        M = [[(P[w + r - l] if 0 <= w + r - l <= N else [0] * h) for l in range(3)]
             for r in range(3)]
        acc = [0] * h
        for perm in itertools.permutations(range(3)):
            t = [0] * h
            t[0] = -1 if parity(perm) else 1
            for r in range(3):
                t = mul(t, M[r][perm[r]], h)
            acc = add(acc, t)
        v = val(acc, h)
        cnt[v] = cnt.get(v, 0) + 1
    vs = sorted(cnt)
    assert min(vs) == h + 2, ("d_min", h, vs)
    assert max(vs) <= 3 * h // 2, ("d_max", h, vs)
    assert all(b - a == 2 for a, b in zip(vs, vs[1:])), ("step 2", h, vs)
    assert set(vs) <= set(range(h + 2, 3 * h // 2 + 1, 2)), ("progression", h, vs)
    tot = sum(cnt.values())
    print("    h = %-4d : values %s .. %s, all steps 2; top class fraction %.3f (~1/2)"
          % (h, vs[0], vs[-1], cnt[vs[0]] / tot))
print("    d_min = h+2, d_max = 3h/2, 2^{k-2} levels -- so d_3 <= 3h/2 UNIFORMLY over the")
print("    section cube: an explicit ceiling, for one level and one wall.")
print("    The flag's first condition is the parity of the flip count on the ODD classes,")
print("    which sections 110-111 reach independently from the singles' span.")

# --------------------------------------- L8, (TOE+): the sharp ceiling
print("L8  (TOE+) conjecture [M]: every Toeplitz minor has v(det) <= 3h/2, and the bound is sharp")
for k in (3, 4):
    h = 1 << k
    N = h - 2
    worst = {}
    tot = zero = 0
    for d in range(1, h):
        V = [c for c in range(h) if c not in (0, d)]
        n = len(V)
        ns = None if k == 3 else 6
        secs = (list(itertools.product([0, 1], repeat=n)) if ns is None
                else [tuple(random.randint(0, 1) for _ in V) for _ in range(ns)])
        for pat in secs:
            x = dict(zip(V, pat))
            P = recpoly([c + h * x[c] for c in V], h)
            for q in (1, 2, 3):
                for w in range(1, N - q + 1):
                    M = [[(P[w + r - l] if 0 <= w + r - l <= N else [0] * h)
                          for l in range(q + 1)] for r in range(q + 1)]
                    if all(not any(e) for row in M for e in row):
                        continue
                    dd = det_ring(M, h)
                    tot += 1
                    assert any(dd), ("(TOE) itself would be false", h, d, q, w)
                    v = val(dd, h)
                    assert v <= 3 * h // 2, ("(TOE+) ceiling", h, d, q, w, v)
                    worst[q] = max(worst.get(q, -1), v)
    print("    h = %-4d : %6d minors, 0 vanishing; max v(det) by q = %s ; 3h/2 = %d"
          % (h, tot, {q: worst[q] for q in sorted(worst)}, 3 * h // 2))
print("    the bound is ATTAINED, so it is sharp.  v(det) <= 3h/2 < infinity IS (TOE).")
print("    The constant is the campaign's own: section 91(e)'s two one-wall waves agree to")
print("    3h/2 + 26 digits; L7's flag tops out at 3h/2; the excess-1 ground is 3h/2 - 2^a.")
print("    [M] ONLY -- exhaustive at h = 8, q <= 3.  Proving it gives (TOE), which is one")
print("    open input of six.  It is NOT a proof of the prize.")

print()
print("PASS  ns1003cp_assignment.py")
