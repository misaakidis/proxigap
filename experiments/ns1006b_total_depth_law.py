"""Total-depth law (conjecture): for pair-free T in Z/2h,  sum_{0<j<|T|} v(e_j(T))  <=  Omega(T) = sum_{a<b} 2^{v2(t_a-t_b)}.

Harness for notes/THE_TOTAL_DEPTH_LAW_20260918.md.  Stdlib only, exact in Z[z]/(z^h+1); v is the pi-adic valuation,
v(x) = min_i (h*v2(a_i) + i) over the coordinates a_i of x in the basis pi^i, pi = 1 - zeta (no ties: residues mod h differ).
  L0  the valuation routine reproduces banked depths: v(e_15) = 64 at h = 32 and v(e_31) = 154 = 5h/2 - 6 at h = 64 on the wall
  L1  exhaustive at h = 4, 8: every pair-free T, every section: no vanishing record and D(T) <= Omega(T)
  L2  h = 16: 3000 random pair-free sets, plus all 4-subsets with all sections
  L4  butterfly form (BF): D(S u U) <= D(S) + D(U) + |S||U| for the even/odd split -- exhaustive at h = 4, 8
  L5  truncated law: sum_j min(v(e_j),s) <= sum_pairs min(v(x_a+x_b),s) for EVERY s -- exhaustive at h = 4, 8; the per-scale form is false
  L6  characteristic-2 law over F_2[q] for ALL subsets of [0,16): sum_j ord_{q=1} e_j(q^V) <= ord_{q=1} Vandermonde(q^V)
  L7  quantitative K1: over ALL subsets X of Z/2h (2h = 8, 16): #vanishing records <= max(0, 2*#antipodal pairs - 1)
  L8  the law mod 4: for ALL subsets X of Z/2h (pairs allowed, v(0) = infinity) and every s <= 2h the truncated law holds; it first fails at s = 2h+1
  L9  Theorem 3 (windowed bound): every |B| consecutive records of A u zeta*B contain one of depth <= 1 + v(a_j) + Omega(B)
  L10 disc form: zeros of f_j(w) = e_j((1+w)^V) in each closed 2-adic disc v(w) >= 2^-(s-1) (Newton polygons over Z) are at most the
      Vandermonde's, sum_{a<b} 2^min(s, v2(d)); Kummer mass: sum over roots of v2(root) = v2(C(n,j)); the antichain version is false
  L3  the one-point incremental form D(T+s) - D(T) <= Phi_T(s) is FALSE (witness asserted)
"""
import itertools, sys, random
from math import comb
h=4; N=8
def mulx(P,t):
    s=1
    if t>=h: t-=h; s=-1
    Q=[p[:] for p in P]+[[0]*h]
    for j,p in enumerate(P):
        q=Q[j+1]
        for c in range(h):
            if p[c]:
                d=c+t
                if d>=h: q[d-h]-=s*p[c]
                else: q[d]+=s*p[c]
    return Q
def val(vec):
    if not any(vec): return None
    best=None
    for i in range(h):
        a=sum(vec[c]*comb(c,i) for c in range(i,h))
        if a:
            k=0
            while a%2==0: a//=2; k+=1
            w=h*k+i
            best=w if best is None else min(best,w)
    return best
def v2(d):
    k=0
    while d%2==0: d//=2; k+=1
    return k
def data(T):
    P=[[1]+[0]*(h-1)]
    for t in T: P=mulx(P,t)
    n=len(T); vs=[val(P[j]) for j in range(1,n)]
    Om=sum(2**v2((a-b)%N) for a,b in itertools.combinations(T,2))
    return vs,Om

def setup(hh):
    global h, N
    h, N = hh, 2 * hh

def check(sets):
    eq = 0
    for T in sets:
        vs, Om = data(T)
        assert None not in vs, ("vanishing record", T)
        assert sum(vs) <= Om, ("law violated", T, vs, Om)
        eq += sum(vs) == Om
    return eq

if __name__ == "__main__":
    for hh, j, want in ((32, 15, 64), (64, 31, 154)):
        setup(hh); W = [v for v in range(h) if v not in (0, h // 2)]
        vs, Om = data(W); assert vs[j - 1] == want and sum(vs) <= Om
        print(f"PASS L0 h={hh}: v(e_{j}) = {want} on the wall; D = {sum(vs)} <= Omega = {Om}")
    for hh in (4, 8):
        setup(hh)
        S = [[v + h * s for v, s in zip(V, sg)] for n in range(2, h + 1) for V in itertools.combinations(range(h), n)
             for sg in itertools.product((0, 1), repeat=n)]
        print(f"PASS L1 h={hh}: {len(S)} sets, equalities {check(S)}")
    setup(16); rng = random.Random(4)
    S = []
    for _ in range(3000):
        n = rng.randrange(2, h + 1); V = rng.sample(range(h), n); S.append([v + h * rng.randrange(2) for v in V])
    S += [[v + h * s for v, s in zip(V, (0,) + sg)] for V in itertools.combinations(range(h), 4) for sg in itertools.product((0, 1), repeat=3)]
    print(f"PASS L2 h=16: {len(S)} sets, equalities {check(S)}")
    setup(4); T = [0, 1, 2]; s = 3
    D1 = sum(data(T)[0]); D2 = sum(data(T + [s])[0]); Phi = data(T + [s])[1] - data(T)[1]
    assert D2 - D1 > Phi; print(f"PASS L3 incremental form fails: T={T}, s={s}: D jumps {D2 - D1} > Phi = {Phi}")
    for hh in (4, 8):
        setup(hh); cache = {}
        def Dc(T):
            k = tuple(sorted(T))
            if k not in cache: cache[k] = sum(data(list(k))[0]) if len(k) > 1 else 0
            return cache[k]
        cnt = eq = 0
        for n in range(2, h + 1):
            for V in itertools.combinations(range(h), n):
                for sg in itertools.product((0, 1), repeat=n):
                    T = [v + h * x for v, x in zip(V, sg)]; S = [t for t in T if t % 2 == 0]; U = [t for t in T if t % 2]
                    if S and U:
                        cnt += 1; assert Dc(T) <= Dc(S) + Dc(U) + len(S) * len(U); eq += Dc(T) == Dc(S) + Dc(U) + len(S) * len(U)
        print(f"PASS L4 h={hh}: butterfly form on {cnt} splits, equalities {eq}")
    for hh in (4, 8):
        setup(hh); cnt = 0; perscale = 0
        for n in range(2, h + 1):
            for V in itertools.combinations(range(h), n):
                for sg in itertools.product((0, 1), repeat=n):
                    T = [v + h * x for v, x in zip(V, sg)]; vs, _ = data(T)
                    pv = [2 ** v2((a - b) % N) for a, b in itertools.combinations(T, 2)]; cnt += 1
                    for sc in range(1, max(vs) + 2):
                        assert sum(min(x, sc) for x in vs) <= sum(min(x, sc) for x in pv), (T, sc)
                        perscale += sum(x >= sc for x in vs) > sum(x >= sc for x in pv)
        assert perscale > 0
        print(f"PASS L5 h={hh}: truncated law at every s on {cnt} sets; per-scale form fails {perscale} times")
    def ord1(p):
        k = 0
        while bin(p).count("1") % 2 == 0:
            q = c = 0
            for i in range(p.bit_length() - 1, 0, -1):
                c ^= (p >> i) & 1; q |= c << (i - 1)
            p = q; k += 1
        return k
    cnt = eq = 0
    for n in range(2, 17):
        for V in itertools.combinations(range(16), n):
            E = [1] + [0] * n
            for v in V:
                for j in range(n, 0, -1): E[j] ^= E[j - 1] << v
            D = sum(ord1(E[j]) for j in range(1, n)); Om = sum(2 ** v2(b - a) for a, b in itertools.combinations(V, 2))
            assert D <= Om, V; cnt += 1; eq += D == Om
    print(f"PASS L6 characteristic-2 law on all {cnt} subsets of [0,16), equalities {eq}")
    for hh in (4, 8):
        setup(hh); tight = 0
        for mask in range(1, 1 << N):
            X = [t for t in range(N) if mask >> t & 1]
            if len(X) < 2: continue
            P = [[1] + [0] * (h - 1)]
            for t in X: P = mulx(P, t)
            z = sum(1 for j in range(1, len(X)) if not any(P[j])); w = sum(1 for t in X if t < h and mask >> (t + h) & 1)
            assert z <= max(0, 2 * w - 1), (X, z, w); tight += (w > 0 and z == 2 * w - 1)
        print(f"PASS L7 2h={N}: z <= max(0, 2w-1) on all subsets; tight on {tight}")
    for hh in (4, 8):
        setup(hh); INF = 10 ** 9; rows = []
        for mask in range(1, 1 << N):
            X = [t for t in range(N) if mask >> t & 1]
            if len(X) < 2: continue
            P = [[1] + [0] * (h - 1)]
            for t in X: P = mulx(P, t)
            vs = [val(P[j]) for j in range(1, len(X))]
            pv = [(INF if (a - b) % N == h else 2 ** v2((a - b) % N)) for a, b in itertools.combinations(X, 2)]
            rows.append(([INF if x is None else x for x in vs], pv))
        for sc in range(1, 2 * h + 1):
            assert all(sum(min(x, sc) for x in a) <= sum(min(x, sc) for x in b) for a, b in rows), sc
        assert any(sum(min(x, 2 * h + 1) for x in a) > sum(min(x, 2 * h + 1) for x in b) for a, b in rows)
        print(f"PASS L8 2h={N}: truncated law on ALL {len(rows)} subsets for every s <= 2h; fails at s = 2h+1")
    setup(16); rng = random.Random(12); cnt = tight = 0
    def vals(T):
        P = [[1] + [0] * (h - 1)]
        for t in T: P = mulx(P, t)
        return [val(x) for x in P]
    for _ in range(600):
        p_, q_ = rng.randrange(1, h // 2 + 1), rng.randrange(1, h // 2 + 1)
        A = [2 * (v + (h // 2) * rng.randrange(2)) for v in rng.sample(range(h // 2), p_)]
        B = [2 * (v + (h // 2) * rng.randrange(2)) for v in rng.sample(range(h // 2), q_)]
        va, ve = vals(A), vals(A + [(b + 1) % N for b in B])
        OmB = sum(2 ** v2((x - y) % N) for x, y in itertools.combinations(B, 2))
        for j in range(p_ + 1):
            W = [m for m in range(j - q_ + 1, j + 1) if 0 <= m <= p_ + q_]
            assert min(ve[m] for m in W) <= 1 + va[j] + OmB; cnt += 1; tight += min(ve[m] for m in W) == 1 + va[j] + OmB
    print(f"PASS L9 windowed bound on {cnt} windows at h=16, tight on {tight}")
    from fractions import Fraction
    from math import comb as _c
    def fpolys(V):
        n = len(V); E = [[1]] + [[0] for _ in range(n)]
        for v in V:
            q = [_c(v, i) for i in range(v + 1)]
            for j in range(n, 0, -1):
                a = E[j - 1]; pr = [0] * (len(a) + v)
                for x, ax in enumerate(a):
                    if ax:
                        for y, qy in enumerate(q): pr[x + y] += ax * qy
                b = E[j]; L = max(len(b), len(pr)); E[j] = [(b[i] if i < len(b) else 0) + (pr[i] if i < len(pr) else 0) for i in range(L)]
        return E
    def hull(c):
        pts = [(i, v2(x)) for i, x in enumerate(c) if x]; H = []
        for pt in pts:
            while len(H) >= 2 and (H[-1][1] - H[-2][1]) * (pt[0] - H[-2][0]) >= (pt[1] - H[-2][1]) * (H[-1][0] - H[-2][0]): H.pop()
            H.append(pt)
        return H
    cnt = eqs = plusbad = 0
    for n in range(2, 8):
        for V in itertools.combinations(range(10), n):
            E = fpolys(list(V)); pairs = [v2(b - a) for a, b in itertools.combinations(V, 2)]
            for j in range(1, n):
                H = hull(E[j]); assert E[j][0] == _c(n, j) and E[j][-1] == 1
                assert sum(Fraction(y0 - y1, x1 - x0) * (x1 - x0) for (x0, y0), (x1, y1) in zip(H, H[1:])) == v2(_c(n, j))    # Kummer mass
            for sc in range(1, 7):
                thr = Fraction(1, 2 ** (sc - 1)); Lz = 0
                for j in range(1, n):
                    H = hull(E[j]); Lz += sum(x1 - x0 for (x0, y0), (x1, y1) in zip(H, H[1:]) if Fraction(y0 - y1, x1 - x0) >= thr)
                R = sum(2 ** min(sc, d) for d in pairs); assert Lz <= R, (V, sc); cnt += 1; eqs += Lz == R
                plusbad += Lz > sum(2 ** d for d in pairs if d < sc)
    assert plusbad > 0
    print(f"PASS L10 disc law on {cnt} (V,s) cases, equalities {eqs}; Kummer mass exact; antichain version fails {plusbad} times")
