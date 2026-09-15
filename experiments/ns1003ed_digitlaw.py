"""NS1003 -- ROUTE A: SECTION 89'S CANCELLATION RULE, GENERALISED, GIVES THE MIDDLE LAYER EXACTLY.

Runtime approximately 90 s.  Stdlib only.

ns1003ec closed a class of attempts: at the self-dual layer EVERY bipartition of the class set
carries the same complementation involution, so the minimiser count among the TERMS tau_u is always
even and M.parity_dichotomy returns only "v > min".  The remaining move was section 89's cancellation
rule -- go to the NEXT DIGIT.  This file takes it, and it works.

THE RULE, GENERALISED.  Section 89(a) states it in Z[zeta_8], where v(2) = 4.  The same proof runs in
Z[zeta_2h], where v(2) = h.  Every x != 0 has a pi-adic expansion x = sum_k d_k(x) pi^k with digits
d_k in {0,1}, because the residue field is F_2.  For a_1..a_m put

        c_k  =  #{ t : d_k(a_t) = 1 }      (a NON-NEGATIVE INTEGER, not a bit)

so that sum_t a_t = sum_k c_k pi^k and hence

    (E89)   v( sum_t a_t )  =  min_k ( k + h . v_2(c_k) )   when that minimum has ODD multiplicity.

That is the SAME shape as M.binomial_form, with DIGIT COUNTS in place of binomial moments.  And
inside any window of h consecutive k the candidates k + h.v_2(c_k) are pairwise distinct, because
they are pairwise distinct mod h -- so within a window there is NO TIE, and the rule reads

        v = min{ k in [v_min, v_min + h) : c_k ODD }   whenever such a k exists.

Section 89's "carries enter only at position v_min + 4" is exactly the window closing at v_min + h.

WHY THIS ESCAPES ns1003ec's OBSTRUCTION.  The obstruction is that conjugation pairs the terms, so
the count of MINIMAL TERMS is even.  Conjugation does NOT preserve pi-adic digits: conj(pi) =
zeta^{h-1} pi, so conj(sum d_k pi^k) = sum d_k zeta^{(h-1)k} pi^k, and the unit factors perturb every
digit after the leading one.  The pairing therefore survives at k = v_min -- where c_{v_min} = N is
indeed even -- and BREAKS further out.  In digit coordinates the minimiser is UNIQUE.

MEASURED: the minimum of k + h.v_2(c_k) has multiplicity ONE in every cell tested, and the law is
EXACT in every cell -- including the two where the gap v(e_j) - v_min exceeds h and carries are
live (h = 32, a = 4, gap 34; h = 64, a = 5, gap 92).

WHAT IT DOES TO (D).  (D) is v(e_j(T)) <= v(tau_{j'}), t' := v(tau_{j'}).  tau_{j'} is one of the
terms, so d_{t'}(tau_{j'}) = 1 and c_{t'} >= 1.  By (E89), if some k <= t' has c_k ODD then
min_k(k + h v_2(c_k)) <= k <= t' and (D) HOLDS.  Contrapositive:

    (D) FAILS  =>  c_k is EVEN for EVERY k <= t' .

So (D) is now a parity statement about digit counts, on a bounded range of digits, with no
reference to the terms' own valuations.  C4 measures it.  The bookkeeping is exact: writing the
pairs of the involution, c_k = d_k(tau_{j'}) + sum over pairs (d_k(tau_u) + d_k(tau_{u'})), so

        c_k  ==  d_k(tau_{j'})  +  delta_k   (mod 2),    delta_k = #{pairs disagreeing at k} mod 2,

and (D) fails only if delta_k = d_k(tau_{j'}) for every k <= t' -- the pairs must mimic the fixed
term's digits, position by position, all the way up.  C5 measures delta_k.

TESTS
  C1  (E89) on random sums, and the no-tie-inside-a-window claim
  C2  applied to (D)'s terms: the minimiser is UNIQUE -- the obstruction does not transfer
  C3  the law is EXACT: v(e_j) = min_k(k + h.v_2(c_k))
  C4  the (D) criterion: some c_k with k <= t' is odd
  C5  the pair bookkeeping c_k = d_k(tau_{j'}) + delta_k (mod 2)
  C6  the carry-free window, and that the law survives past it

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

def mul1(P, Q, h):
    t = [0] * h
    for x, a in enumerate(P):
        if not a: continue
        for y, b in enumerate(Q):
            if not b: continue
            k = x + y
            if k >= h: t[k - h] -= a * b
            else: t[k] += a * b
    return t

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
    key = (k, h); p = _PP.get(key)
    if p is not None: return p
    o = [0] * h
    for i in range(k + 1):
        c = comb(k, i) * ((-1) ** i)
        j = i % (2 * h); s = 1
        if j >= h: j -= h; s = -1
        o[j] += s * c
    _PP[key] = o
    return o

def digits(x, h, K):
    """the positions k < K where the pi-adic digit of x is 1."""
    out = []; y = list(x)
    while True:
        k = valof(y, h)
        if k == INF or k >= K: break
        out.append(k)
        p = pipow(k, h)
        y = [a - b for a, b in zip(y, p)]
    return out

fails = []

# ---------------------------------------------------------------- C1  the rule itself
n1 = win = 0
for k in (4, 5):
    h = 1 << k
    for _ in range(90):
        A = []
        for _ in range(random.randrange(2, 7)):
            y = [random.randrange(-4, 5) for _ in range(h)]
            for _ in range(random.randrange(0, 5)):
                y = [a - b for a, b in zip(y, rotm(y, 1, h))]
            A.append(y)
        S = [0] * h
        for a in A: S = [u + w for u, w in zip(S, a)]
        fv = [valof(a, h) for a in A]
        if all(x == INF for x in fv): continue
        vm = min(x for x in fv if x != INF)
        K = vm + h
        cnt = {}
        for a in A:
            for kk in digits(a, h, K): cnt[kk] = cnt.get(kk, 0) + 1
        odd = [kk for kk in sorted(cnt) if cnt[kk] % 2]
        n1 += 1
        vs = valof(S, h)
        if odd:
            if vs != odd[0]: fails.append("C1 %d" % k)
            # no tie inside the window
            cand = [kk + h * v2(cnt[kk]) for kk in cnt if cnt[kk] and kk < vm + h]
            if len(cand) != len(set(cand)): fails.append("C1 tie %d" % k)
            win += 1
        elif vs != INF and vs < vm + h: fails.append("C1 win %d" % k)
print("C1  (E89) v(sum) = min{k in [v_min, v_min+h) : c_k odd}, no tie in a window : %d sums, %d"
      " decided in-window : %s" % (n1, win, "PASS" if not any(f.startswith("C1") for f in fails) else "FAIL"))

# ---------------------------------------------------------------- C2-C6  applied to (D)
print("C2-C6  applied to (D)'s terms tau_u = e_u(A).e_{j-u}(B) at the wall pair's middle layer")
print("    %-4s %-3s %-8s %-7s %-6s %-8s %-9s %-10s %-9s %-8s"
      % ("h", "a", "section", "v_min", "N even", "gap", "gap<h", "min mult", "exact", "(D) crit"))
n2 = uniq = exact = crit = past = 0
CELLS = [(4, [2, 3], 3), (5, [2, 3, 4], 2), (6, [2, 3, 5], 1)]
for k, alist, nsec in CELLS:
    h = 1 << k; j = h // 2 - 1; hp = h // 2; jp = hp // 2 - 1
    for a in alist:
        V = [c for c in range(h) if c not in (0, 1 << a)]
        ev = [c for c in V if c % 2 == 0]; od = [c for c in V if c % 2 == 1]
        pool = [("ground", set())]
        for i in range(nsec - 1):
            pool.append(("rand%d" % i, set(c for c in V if random.randint(0, 1))))
        for nm, F in pool:
            A = sec(ev, set(c for c in F if c % 2 == 0), h)
            B = sec(od, set(c for c in F if c % 2 == 1), h)
            taus = {}
            for u in range(len(A)):
                w = j - u
                if 0 <= w < len(B): taus[u] = mul1(A[u], B[w], h)
            fv = {u: valof(t, h) for u, t in taus.items()}
            fin = [x for x in fv.values() if x != INF]
            if not fin or jp not in fv or fv[jp] == INF: continue
            vm = min(fin); tp = fv[jp]
            ve = valof(sec(V, F, h)[j], h)
            K = max(vm + h + 2, ve + 2, tp + 2)
            dig = {u: set(digits(t, h, K)) for u, t in taus.items()}
            cnt = {}
            for u in dig:
                for kk in dig[u]: cnt[kk] = cnt.get(kk, 0) + 1
            n2 += 1
            Ne = (cnt.get(vm, 0) % 2 == 0)
            if not Ne: fails.append("C2 N %d %d" % (k, a))
            cand = [(kk + h * v2(cnt[kk]), kk) for kk in cnt if cnt[kk]]
            mn = min(cand)[0]; mult = sum(1 for c, _ in cand if c == mn)
            if mult == 1: uniq += 1
            else: fails.append("C2 mult %d %d" % (k, a))
            if ve == mn: exact += 1
            else: fails.append("C3 %d %d" % (k, a))
            okc = any(cnt.get(kk, 0) % 2 for kk in range(0, tp + 1))
            if okc: crit += 1
            else: fails.append("C4 %d %d" % (k, a))
            gap = ve - vm
            if gap >= h: past += 1
            # C5 the pair bookkeeping
            for kk in sorted(cnt):
                if kk > tp: break
                dj = 1 if kk in dig[jp] else 0
                delta = 0
                for u in dig:
                    up = hp - 2 - u
                    if u >= up or up not in dig: continue
                    delta ^= ((kk in dig[u]) != (kk in dig[up]))
                if (cnt[kk] % 2) != ((dj + delta) % 2): fails.append("C5 %d %d %d" % (k, a, kk))
            print("    %-4d %-3d %-8s %-7s %-6s %-8s %-9s %-10s %-9s %-8s"
                  % (h, a, nm, vm, Ne, gap, gap < h, "%d(x%d)" % (mn, mult), ve == mn, okc))
print("    %d cells: minimiser UNIQUE in %d, law EXACT in %d, (D) criterion holds in %d,"
      % (n2, uniq, exact, crit))
print("    %d of them past the carry-free window (gap >= h) and the law still exact : %s"
      % (past, "PASS" if not fails else "FAIL"))

print()
if fails:
    print("FAILURES:", sorted(set(fails))[:10]); sys.exit(1)
print("PASS  --  section 89's rule, generalised to v(2) = h, computes the middle layer EXACTLY.")
print("          In digit coordinates the minimiser is unique: the complementation obstruction is")
print("          a fact about term coordinates only.  (D) reduces to a parity of digit counts.")
print("The prize is not proved.")
