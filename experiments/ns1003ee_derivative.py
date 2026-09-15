"""NS1003 -- THE EULER (DERIVATIVE) DECOMPOSITION ALSO HAS AN EVEN MINIMISER COUNT.

Runtime approximately 25 s.  Stdlib only.

ns1003ec proved that at the self-dual layer every BIPARTITION of the class set carries the
complementation involution, so the minimiser count among the terms is even and the parity engine
returns only "v > min".  The natural escape is a decomposition that is NOT a bipartition.  The
canonical one is M.balance, the Euler identity

    (EU)    j . e_j(T)  =  sum_{s in T}  s . e_{j-1}(T \\ s) ,      s = eps_s zeta^s, a unit,

whose terms are the ONE-POINT DELETIONS -- the map's derivative.  It is not a bipartition; the
deleted sets have ODD size 2j-1, so they have no self-dual layer of their own, and conjugation
sends layer j-1 of T\\s to layer j of the SAME deleted set, not to another term.  So the
ns1003ec involution does not act on these terms at all.

IT MAKES NO DIFFERENCE.  The minimiser count is even in every cell, and for an INDEPENDENT reason:

E2  the minimum is attained at EXACTLY the odd classes s, all h/2 of them, all at the same
    valuation h/2 - 2, while every even class sits strictly deeper.  That is the octave rigidity
    of the odd part (ns1003dk D2/D3: the odd classes' valuations are section-free and equal), and
    h/2 is even.

So the even-count degeneracy is NOT an artifact of bipartitions.  Two structurally different
decompositions -- one with a forced involution, one with none -- give an even count by two
different mechanisms.  That is evidence the degeneracy belongs to the self-dual layer itself.

WHAT IT DOES NOT DAMAGE.  ns1003ed's digit law is decomposition-agnostic: an even count at the
first digit only means "go to the next digit", and c_k = #{t : d_k(a_t) = 1} is defined for any
family of terms.  E4 runs the digit law on the EULER terms and recovers v(e_j) exactly, just as it
did on the bipartition terms.  The conclusion is that no re-decomposition removes the need for the
digit calculus -- which is the engine to use, whichever decomposition is chosen.

TESTS
  E1  the Euler identity itself, every section
  E2  the minimum is attained exactly at the odd classes, count h/2, even
  E3  so v(e_j) > min in every cell -- the parity engine is silent here too
  E4  but section 89's digit law on the SAME terms gives v(e_j) exactly

The prize is not proved.
"""
import random, sys
from math import comb

random.seed(1003)
INF = float('inf')

def rotm(A, e, h):
    e %= 2 * h; neg = e >= h; e %= h; o = [0] * h
    for i in range(h):
        if not A[i]: continue
        k = i + e; c = A[i]
        if k >= h: k -= h; c = -c
        o[k] += -c if neg else c
    return o

def sec(V, F, h):
    P = [[0] * h]; P[0][0] = 1
    for c in V:
        e = (c + (h if c in F else 0)) % (2 * h)
        Q = [[0] * h for _ in range(len(P) + 1)]
        for i in range(len(P)):
            Q[i] = [x + y for x, y in zip(Q[i], P[i])]
            Q[i + 1] = [x + y for x, y in zip(Q[i + 1], rotm(P[i], e, h))]
        P = Q
    return P

_CB = {}
def tbits(D, h):
    T = _CB.get(h)
    if T is None: T = _CB[h] = [[comb(c, i) & 1 for c in range(h)] for i in range(h)]
    o = 0
    for i in range(h):
        row = T[i]; s = 0
        for c in range(i, h):
            if row[c]: s ^= D[c] & 1
        if s: o |= 1 << i
    return o

def valof(D, h):
    if not any(D): return INF
    r = 0; E = list(D)
    while all(c % 2 == 0 for c in E): E = [c // 2 for c in E]; r += 1
    t = tbits(E, h)
    return r * h + ((t & -t).bit_length() - 1)

def v2(n):
    if n == 0: return INF
    r = 0
    while n % 2 == 0: n //= 2; r += 1
    return r

_PP = {}
def pipow(k, h):
    p = _PP.get((k, h))
    if p is not None: return p
    o = [0] * h
    for i in range(k + 1):
        c = comb(k, i) * ((-1) ** i)
        j = i % (2 * h); s = 1
        if j >= h: j -= h; s = -1
        o[j] += s * c
    _PP[(k, h)] = o
    return o

def digits(x, h, K):
    out = []; y = list(x)
    while True:
        k = valof(y, h)
        if k == INF or k >= K: break
        out.append(k)
        p = pipow(k, h)
        y = [a - b for a, b in zip(y, p)]
    return out

fails = []
print("E1-E4  the Euler decomposition  j.e_j(T) = sum_s s.e_{j-1}(T\\s)")
print("    %-4s %-3s %-8s %-9s %-7s %-7s %-10s %-11s %-11s %-9s"
      % ("h", "a", "section", "identity", "v(e_j)", "min", "count", "argmin=odds", "count even", "digit law"))
n = 0
for k in (4, 5, 6):
    h = 1 << k; j = h // 2 - 1
    for a in range(2, k):
        V = [c for c in range(h) if c not in (0, 1 << a)]
        pool = [("ground", set())]
        if h <= 32: pool.append(("rand", set(c for c in V if random.randint(0, 1))))
        for nm, F in pool:
            ej = sec(V, F, h)[j]
            acc = [0] * h; terms = []; vs = {}
            for s in V:
                W = [c for c in V if c != s]
                r = sec(W, set(c for c in F if c != s), h)
                if j - 1 >= len(r): continue
                t_ = rotm(r[j - 1], (s + (h if s in F else 0)) % (2 * h), h)
                acc = [x + y for x, y in zip(acc, t_)]
                terms.append(t_); vs[s] = valof(t_, h)
            n += 1
            if [j * x for x in ej] != acc: fails.append("E1 %d %d" % (k, a))
            fin = [x for x in vs.values() if x != INF]
            mn = min(fin); arg = sorted(s for s in vs if vs[s] == mn)
            odds = sorted(s for s in V if s % 2)
            cnt = len(arg)
            if arg != odds: fails.append("E2 %d %d" % (k, a))
            if cnt % 2: fails.append("E2 parity %d %d" % (k, a))
            ve = valof(ej, h)
            if ve <= mn: fails.append("E3 %d %d" % (k, a))
            # E4 : the digit law on these same terms
            K = max(mn + h + 2, ve + 2)
            cc = {}
            for t_ in terms:
                for kk in digits(t_, h, K): cc[kk] = cc.get(kk, 0) + 1
            cand = [(kk + h * v2(cc[kk]), kk) for kk in cc if cc[kk]]
            mv = min(cand)[0] if cand else None
            mult = sum(1 for c_, _ in cand if c_ == mv)
            # j is odd, so v(j.e_j) = v(e_j)
            if mv != ve: fails.append("E4 %d %d" % (k, a))
            print("    %-4d %-3d %-8s %-9s %-7s %-7s %-10s %-11s %-11s %-9s"
                  % (h, a, nm, True, ve, mn, "%d = h/2" % cnt, arg == odds, cnt % 2 == 0,
                     "%s(x%d)" % (mv, mult)))
print("    %d cells : %s" % (n, "PASS" if not fails else "FAIL"))
print()
if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  the Euler decomposition has no involution, and its minimiser count is even anyway:")
print("          the odd classes are interchangeable by octave rigidity and there are h/2 of them.")
print("          The digit law recovers v(e_j) exactly on these terms too.")
print("The prize is not proved.")
