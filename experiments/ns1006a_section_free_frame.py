"""Section-free frame for the general-line problem (B): exact certificate sets on a smooth domain.

Harness for notes/THE_SECTION_FREE_FRAME_20260918.md.  Stdlib + numpy, exact arithmetic in F_p.
  A1  monomial-pair maxima at n=16 (the coordinate sections)
  A2  separation lemma: two piercing sets with distinct certificates and |T u T'| <= N-1 force u,w into W_{T u T'}
  A3  designed lines through pairwise-FAR sets carry exactly the free budget (2N-2)//a, no bonus (a >= 3)
  A5  Theorem 8 (twist pencil): on the horizon line all 23 piercing sets have unpaired points and survive only the twists c = +-1;
      on a line designed through fully paired sets every piercing set survives every twist
  A6  chord pencils, exact mod p: three monic quadratics (x-x_a)(x-x_b) are dependent iff the chords are concurrent; at n = 8, 16 a pencil
      spanned by two disjoint chords contains at most 3 pairwise disjoint chords unless it is the pencil of diameters or a parallel class
  A4  designed lines through CLOSE sets carry bonus certificates, every one a level set of the R-sparse line (u+gw in W_{T n R})
"""
import itertools, numpy as np, sys, random
class Dom:
    def __init__(s,n,p,k,a):
        s.n,s.p,s.k,s.a=n,p,k,a; s.N=n-k; s.t=s.N-a
        g=next(x for x in range(2,p) if pow(x,(p-1)//2,p)!=1 and all(pow(x,(p-1)//q,p)!=1 for q in (3,5,7,11,13) if (p-1)%q==0))
        w=pow(g,(p-1)//n,p); s.pts=[pow(w,i,p) for i in range(n)]
        Ts=list(itertools.combinations(range(n),s.t)); s.Ts=Ts
        E=np.zeros((len(Ts),s.t+1),dtype=np.int64)
        for r,T in enumerate(Ts):
            e=[1]
            for i in T:
                x=s.pts[i]; e=[(e[j] if j<len(e) else 0)+(x*e[j-1] if j>0 else 0) for j in range(len(e)+1)]
                e=[v%p for v in e]
            E[r]=[(-1)**j*e[j]%p for j in range(s.t+1)]
        s.E=E
        s.inv=np.array([0]+[pow(x,p-2,p) for x in range(1,p)],dtype=np.int64)
    def L(s,vec):   # M x a matrix of functionals
        H=np.zeros((s.a,s.t+1),dtype=np.int64)
        for i in range(s.a):
            for j in range(s.t+1): H[i,j]=vec[i+s.t-j]
        return (s.E@H.T)%s.p
    def cert(s,u,w,detail=False):
        p=s.p; Lu=s.L(u); Lw=s.L(w)
        nz=Lw!=0; has=nz.any(axis=1)
        piv=nz.argmax(axis=1); idx=np.arange(len(Lu))
        gam=(-Lu[idx,piv]*s.inv[Lw[idx,piv]])%p
        ok=has & (((Lu+gam[:,None]*Lw)%p)==0).all(axis=1)
        ca=(~has)&((Lu==0).all(axis=1))          # both on T: correlated agreement, not bad
        g=gam[ok]
        if detail: return g, np.nonzero(ok)[0], int(ca.sum())
        return len(set(g.tolist())), int(ok.sum()), int(ca.sum())
def nullspace(A,p):
    A=[r[:] for r in A]; rows=len(A); cols=len(A[0]); piv=[]; r=0
    for c in range(cols):
        pr=next((i for i in range(r,rows) if A[i][c]%p),None)
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]; iv=pow(A[r][c],p-2,p); A[r]=[x*iv%p for x in A[r]]
        for i in range(rows):
            if i!=r and A[i][c]%p:
                f=A[i][c]; A[i]=[(x-f*y)%p for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
        if r==rows: break
    free=[c for c in range(cols) if c not in piv]; basis=[]
    for fc in free:
        v=[0]*cols; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-A[i][fc])%p
        basis.append(v)
    return basis

def design(D, chosen, rng):
    N, t, a, p = D.N, D.t, D.a, D.p
    rows = []
    for T, g in chosen:
        e = D.E[D.Ts.index(tuple(sorted(T)))]
        for r in range(a):
            ru = [0] * N
            for j in range(t + 1): ru[r + t - j] = int(e[j])
            rows.append(ru + [g * x % p for x in ru])
    v = [0] * (2 * N)
    for b in nullspace(rows, p):
        c = rng.randrange(p); v = [(x + c * y) % p for x, y in zip(v, b)]
    return v[:N], v[N:]

def in_span(D, vec, R):
    # vec in W_R  <=>  every multiple of the locator of R of degree < N kills vec
    p = D.p; L = [1]
    for i in R:
        x = D.pts[i]; L = [((L[j - 1] if j > 0 else 0) - x * (L[j] if j < len(L) else 0)) % p for j in range(len(L) + 1)]
    for sh in range(D.N - len(R)):
        if sum(L[j] * vec[j + sh] for j in range(len(L))) % p: return False
    return True

if __name__ == "__main__":
    rng = random.Random(3); p = 12289
    # A1
    for (k, a, want) in ((8, 3, 4), (8, 2, 40)):
        D = Dom(16, p, k, a); N = D.N; best = 0
        for P in range(N):
            for Q in range(N):
                if P != Q:
                    u = [0] * N; w = [0] * N; u[P] = 1; w[Q] = 1
                    best = max(best, D.cert(u, w)[0])
        assert best == want, (k, a, best); print("PASS A1", (16, k, a), "monomial max =", best)
    D = Dom(16, p, 8, 3); N, t, a = D.N, D.t, D.a; m = (2 * N - 2) // a
    # A3
    for _ in range(25):
        ch = []
        while len(ch) < m:
            T = set(rng.sample(range(16), t))
            if all(len(T - S) >= a for S, _ in ch): ch.append((T, rng.randrange(1, p)))
        u, w = design(D, ch, rng); assert D.cert(u, w)[0] == m
    print("PASS A3 far-designed lines carry exactly m =", m)
    # A2 + A4
    bonus = 0
    for _ in range(25):
        T1 = set(rng.sample(range(16), t)); x = rng.choice(sorted(T1)); y = rng.choice([z for z in range(16) if z not in T1])
        T2 = (T1 - {x}) | {y}; ch = [(T1, rng.randrange(1, p)), (T2, rng.randrange(1, p))]
        while len(ch) < m:
            T = set(rng.sample(range(16), t))
            if all(len(T - S) >= a for S, _ in ch): ch.append((T, rng.randrange(1, p)))
        u, w = design(D, ch, rng); R = sorted(T1 | T2)
        assert in_span(D, u, R) and in_span(D, w, R)                       # A2
        g, idx, _ = D.cert(u, w, detail=True)
        far = [set(T) for T, _ in ch[2:]]
        for i, gi in zip(idx, g):
            T = set(D.Ts[i])
            if T in far: continue
            sg = [(x + int(gi) * y) % p for x, y in zip(u, w)]
            assert in_span(D, sg, sorted(T & set(R)))                      # A4: the point is already sparse on T n R
        bonus = max(bonus, len(set(g.tolist())) - m)
    assert bonus > 0
    print("PASS A2 separation lemma; PASS A4 every bonus point is sparse on T n R; max bonus =", bonus)
    # A5
    p2 = 1179649; D = Dom(16, p2, 8, 3); N = D.N; hh = 8; rng = random.Random(1)
    def twist(v, c): return [(x * c) % p2 if i % 2 else x for i, x in enumerate(v)]
    def unpaired(T):
        S = set(T); return sum(1 for x in T if (x + hh) % 16 not in S)
    u = [0] * N; w = [0] * N; u[1] = D.pts[5]; u[6] = 1; w[3] = D.pts[15]; w[4] = D.pts[14]
    for c in [1, p2 - 1] + [rng.randrange(2, p2 - 1) for _ in range(8)]:
        g, idx, _ = D.cert(twist(u, c), twist(w, c), detail=True)
        if c in (1, p2 - 1): assert len(idx) == 23 and all(unpaired(D.Ts[i]) >= 1 for i in idx)
        else: assert len(idx) == 0
    D = Dom(16, p2, 8, 2); N = D.N; t = D.t; ch = []
    for _ in range((2 * N - 2) // 2):
        sites = rng.sample(range(hh), t // 2); ch.append((set(sites) | {x + hh for x in sites}, rng.randrange(1, p2)))
    u, w = design(D, ch, rng); ref = None
    for c in [1] + [rng.randrange(2, p2 - 1) for _ in range(6)]:
        g, idx, _ = D.cert(twist(u, c), twist(w, c), detail=True); cur = sorted((D.Ts[i], int(x)) for i, x in zip(idx, g))
        assert all(unpaired(T) == 0 for T, _ in cur); ref = ref or cur; assert cur == ref
    print("PASS A5 twist pencil: unpaired piercings survive only c = +-1; fully paired piercings (", len(ref), ") survive every twist")
    # A6
    p2 = 1179649
    for nn in (8, 16):
        D = Dom(nn, p2, nn // 2, 2); P = D.pts
        chords = list(itertools.combinations(range(nn), 2)); quad = {c: (1, (-(P[c[0]] + P[c[1]])) % p2, P[c[0]] * P[c[1]] % p2) for c in chords}
        def det3(a, b, c):
            return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) % p2
        worst = 0
        for c1, c2 in itertools.combinations(chords, 2):
            if set(c1) & set(c2): continue
            diam = all((c[1] - c[0]) % nn == nn // 2 for c in (c1, c2)); par = (c1[0] + c1[1]) % nn == (c2[0] + c2[1]) % nn
            if diam or par: continue
            fam = [c for c in chords if det3(quad[c1], quad[c2], quad[c]) == 0]
            # largest pairwise-disjoint subfamily containing c1, c2 (greedy is exact here because the family is tiny)
            sub = [c1, c2]
            for c in fam:
                if all(not (set(c) & set(d)) for d in sub): sub.append(c)
            worst = max(worst, len(sub))
        assert worst == 3, (nn, worst); print(f"PASS A6 n={nn}: a non-central, non-parallel chord pencil carries at most {worst} disjoint chords")
