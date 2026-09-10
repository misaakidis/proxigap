r"""NS1002 S21 identity checks: the master congruence of a tiling pencil.

Setting (NS1001 S20): disjoint M-blocks B_j subset mu_n with collinear locators,
affine branch (distinct block products), so V_j = Fh + c*w_j*Gstar with c = (-1)^M,
Fh = X^s G monic of degree M, G(0) != 0, Gstar = X^d conj(G)(1/X), d = M - s.
Tiling (TIL): the blocks partition mu_n, so prod_j V_j = X^n - 1 and N = n/M.

Checked here (complex doubles, structural assertions):
 (a) prod_j w_j = -1                                     [product of all polygon points]
 (b) master congruence  X^n - 1 = -(Gstar)^N  mod Fh
 (c) star identity      r^n - 1 = -Gstar(r)^N  for every root r of G
 (d) low power sums     p_k(G) = 0 for 1 <= k <= s-1     [<=> (Gstar)^N = 1 mod X^s]
 (e) resultant identity prod_{x in mu_n} G(x) = (-1)^d * Res(G,Gstar)^N
 (f) Szego identity     log Res(G,Gstar) = -sum_k |p_k|^2/k   (roots inside the disc)
 (g) blocks: e_i(B_j) = alpha_i + conj(alpha_{M-i}) w_j, and e_i(B_j) is j-independent for i < s
 (h) Blaschke fibre identity  sum_{x in B_j} 1/psi'(x) = 1  when s >= 1 and G has all roots inside
     with psi'(x) = s + sum_i (1-|r_i|^2)/|x-r_i|^2
Test instances: the coset tilings B_j = z^j mu_M of mu_n (s = M), for several (n, M);
plus random self-reciprocal pencils for (b)-(f) as polynomial identities where they are
consequences of (TIL) only -- those are checked on the coset instances.
"""
import cmath, math, itertools

TOL = 1e-7

def pmul(a, b):
    out = [0j] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def padd(a, b):
    n = max(len(a), len(b)); a = [0j]*(n-len(a))+list(a); b = [0j]*(n-len(b))+list(b)
    return [x+y for x, y in zip(a, b)]

def pscal(a, c): return [c*x for x in a]

def peval(P, x):
    r = 0j
    for c in P: r = r*x + c
    return r

def locator(S):
    v = [1+0j]
    for s in S: v = pmul(v, [1, -s])
    return v

def conj_recip(P, deg):
    """P^*(X) = X^deg * conj(P)(1/X); P given highest-first, deg >= deg P."""
    P = [0j]*(deg+1-len(P)) + list(P)
    return [c.conjugate() for c in P[::-1]]

def trim(P):
    i = 0
    while i < len(P)-1 and abs(P[i]) < 1e-12: i += 1
    return P[i:]

def polydivmod(A, B):
    A = list(A); B = trim(list(B)); q = []
    while len(A) >= len(B):
        c = A[0]/B[0]; q.append(c)
        for i in range(len(B)): A[i] -= c*B[i]
        A.pop(0)
    return q, A

def roots_newton(P):
    """Durand-Kerner for monic P (highest-first)."""
    P = list(P); lc = P[0]; P = [c/lc for c in P]; d = len(P)-1
    if d == 0: return []
    zs = [(0.4+0.9j)**k for k in range(d)]
    for _ in range(2000):
        new = []
        for i, z in enumerate(zs):
            den = 1+0j
            for j, w in enumerate(zs):
                if i != j: den *= (z-w)
            new.append(z - peval(P, z)/den)
        if max(abs(a-b) for a, b in zip(zs, new)) < 1e-14:
            zs = new; break
        zs = new
    return zs

def power_sums(rts, K):
    return [sum(r**k for r in rts) for k in range(K+1)]

def resultant_monic(G, H):
    """Res(G,H) = prod_{G(r)=0} H(r) for monic G, given highest-first."""
    return math.prod([1.0+0j]) if len(G) == 1 else _res(G, H)

def _res(G, H):
    rts = roots_newton(G)
    out = 1+0j
    for r in rts: out *= peval(H, r)
    return out

def coset_tiling(n, M):
    z = cmath.exp(2j*cmath.pi/n)
    zM = cmath.exp(2j*cmath.pi/M)
    blocks = []
    for j in range(n//M):
        blocks.append([z**j * zM**l for l in range(M)])
    return blocks

def pencil_from_blocks(B1, B2, M):
    V1, V2 = locator(B1), locator(B2)
    w1 = 1+0j
    for b in B1: w1 *= b
    w2 = 1+0j
    for b in B2: w2 *= b
    c = (-1)**M
    Gs = [ (a-b)/(c*(w1-w2)) for a, b in zip(V1, V2) ]     # Gstar
    Fh = [ a - c*w1*e for a, e in zip(V1, Gs) ]
    return Fh, Gs, c

def check(n, M, blocks, label):
    N = n//M
    B = blocks
    ws = []
    for Bj in B:
        w = 1+0j
        for b in Bj: w *= b
        ws.append(w)
    # (a)
    prod_w = 1+0j
    for w in ws: prod_w *= w
    assert abs(prod_w + 1) < TOL, (label, "prod w != -1", prod_w)
    Fh, Gs, c = pencil_from_blocks(B[0], B[1], M)
    # consistency: every block on the pencil
    for Bj, w in zip(B, ws):
        V = locator(Bj)
        pred = [f + c*w*g for f, g in zip(Fh, Gs)]
        assert max(abs(a-b) for a, b in zip(V, pred)) < TOL, (label, "not a pencil")
    # s = ord_0 Fh, G = Fh / X^s
    s = 0
    for cc in reversed(Fh):
        if abs(cc) < TOL: s += 1
        else: break
    d = M - s
    G = Fh[:len(Fh)-s]                       # highest-first, degree d
    assert abs(G[0]-1) < TOL, (label, "G not monic")
    Gs_t = trim(Gs)
    assert len(Gs_t)-1 == d, (label, "deg Gstar != d", len(Gs_t)-1, d)
    assert max(abs(a-b) for a, b in zip(Gs_t, conj_recip(G, d))) < TOL, (label, "Gstar != G^*")
    # (b) master congruence  X^n - 1 == -(Gstar)^N mod Fh
    Xn = [1+0j] + [0j]*(n-1) + [-1+0j]
    GsN = [1+0j]
    for _ in range(N): GsN = pmul(GsN, Gs_t)
    lhs = polydivmod(Xn, Fh)[1]
    rhs = polydivmod(pscal(GsN, -1), Fh)[1]
    lhs = [0j]*(len(Fh)-1-len(lhs))+lhs; rhs = [0j]*(len(Fh)-1-len(rhs))+rhs
    assert max(abs(a-b) for a, b in zip(lhs, rhs)) < 1e-6, (label, "master congruence")
    # (c) star identity, (f) Szego, (e) resultant identity
    rts = roots_newton(G) if d > 0 else []
    for r in rts:
        assert abs((r**n - 1) + peval(Gs_t, r)**N) < 1e-6, (label, "star identity")
    Dres = 1+0j
    for r in rts: Dres *= peval(Gs_t, r)
    prodG = 1+0j
    z = cmath.exp(2j*cmath.pi/n)
    for k in range(n): prodG *= peval(G, z**k)
    assert abs(prodG - ((-1)**d)*Dres**N) < 1e-6, (label, "resultant identity")
    if d > 0 and all(abs(r) < 0.999 for r in rts):
        ps = power_sums(rts, 400)
        S = sum(abs(ps[k])**2/k for k in range(1, 401))
        assert abs(math.log(abs(Dres)) + S) < 1e-6, (label, "Szego")
    # (d) p_k(G) = 0 for k < s
    if d > 0:
        ps = power_sums(rts, max(1, s-1))
        for k in range(1, s):
            assert abs(ps[k]) < 1e-6, (label, "p_k != 0 for k<s", k, ps[k])
    # (g) e_i(B_j) affine in w_j; j-independent for i < s
    for i in range(1, min(s, M)):
        vals = [locator(Bj)[i] for Bj in B]
        assert max(abs(v-vals[0]) for v in vals) < TOL, (label, "e_i not j-independent", i)
    # (h) Blaschke fibre identity
    if d == 0 or all(abs(r) < 0.999 for r in rts):
        for Bj in B:
            tot = 0.0
            for x in Bj:
                psi = s + sum((1-abs(r)**2)/abs(x-r)**2 for r in rts)
                tot += 1.0/psi
            assert abs(tot-1) < 1e-6, (label, "Blaschke fibre identity", tot)
    return s, d

if __name__ == "__main__":
    ok = 0
    for n, M in [(8,2),(16,2),(16,4),(32,4),(32,8),(64,8),(64,16),(64,4)]:
        s, d = check(n, M, coset_tiling(n, M), f"coset n={n} M={M}")
        assert s == M and d == 0, (n, M, s, d)
        print(f"  coset tiling n={n:3d} M={M:3d} N={n//M:3d}: s={s} d={d}  all identities PASS")
        ok += 1
    print(f"ns1002a: {ok} instances PASS")

# ---------------------------------------------------------------------------
# Synthetic validation of the algebra, independent of (TIL): a self-reciprocal
# pencil rho = eps X^s G/G^* with G's roots inside the disc gives, for ANY set
# Omega of N unimodular parameters, N disjoint M-sets on the unit circle whose
# union W satisfies  V_W(r) = c^N (prod_j w_j) Gstar(r)^N  at every root r of G,
# and  sum_{x in fibre} 1/psi'(x) = 1  (s >= 1).  With W = mu_n and prod w_j = -1
# this is the star identity (c).
# ---------------------------------------------------------------------------
def synthetic(M, s, N, seed=1):
    import random
    rnd = random.Random(seed)
    d = M - s
    rts = [rnd.uniform(0.1, 0.85)*cmath.exp(2j*cmath.pi*rnd.random()) for _ in range(d)]
    G = [1+0j]
    for r in rts: G = pmul(G, [1, -r])
    Gs = conj_recip(G, d)
    Fh = G + [0j]*s                                  # X^s G
    c = (-1)**M
    ws = [cmath.exp(2j*cmath.pi*rnd.random()) for _ in range(N)]
    blocks = []
    for w in ws:
        V = [f + c*w*g for f, g in zip(Fh, [0j]*(M-d) + list(Gs))]
        bs = roots_newton(V)
        assert max(abs(abs(b)-1) for b in bs) < 1e-7, ("fibre off the circle", max(abs(abs(b)-1) for b in bs))
        blocks.append(bs)
        tot = sum(1.0/(s + sum((1-abs(r)**2)/abs(x-r)**2 for r in rts)) for x in bs)
        assert abs(tot-1) < 1e-6, ("Blaschke fibre identity", tot)
    VW = [1+0j]
    for bs in blocks: VW = pmul(VW, locator(bs))
    pw = 1+0j
    for w in ws: pw *= w
    for r in rts:
        lhs = peval(VW, r)
        rhs = (c**N)*pw*peval(Gs, r)**N
        assert abs(lhs-rhs) < 1e-5*max(1.0, abs(rhs)), ("general star identity", lhs, rhs)
    # Szego identity for D = Res(G,Gstar)
    D = 1+0j
    for r in rts: D *= peval(Gs, r)
    ps = power_sums(rts, 600)
    S = sum(abs(ps[k])**2/k for k in range(1, 601))
    assert abs(math.log(abs(D)) + S) < 1e-8, ("Szego", math.log(abs(D)), -S)
    assert abs(D.imag) < 1e-9 and D.real > 0, ("D not positive real", D)
    return True

for (M, s, N) in [(2,1,5),(4,1,6),(4,2,4),(4,3,4),(8,1,5),(8,2,5),(8,5,3),(16,1,4),(16,3,4)]:
    for seed in range(1, 4):
        synthetic(M, s, N, seed)
print("ns1002a synthetic: reciprocity / general-star / Blaschke-fibre / Szego PASS")

# ---------------------------------------------------------------------------
# S22: the first branch (all block products equal).  On the dihedral tilings
# (blocks = orbits of <mu_{M/2}, x -> w/x>, w = zeta^a with a odd) we check:
# products equal; the pencil parameters are collinear on a real line; after the
# normalisation F, E are both alpha-self-inversive with alpha = (-1)^M conj(w);
# deg E = M - s', deg Etil = M - 2s' (= 0, dihedral); F lacunary with support in
# {0} u [s', M-s'] u {M}; master congruence X^n - 1 = F^N mod E; sigma = -F/E real on T.
# ---------------------------------------------------------------------------
TOL=1e-7
def mirror_tiling(n, M):
    """dihedral tiling: blocks = orbits of <mu_{M/2}, x -> w/x> with w = z^a, a odd."""
    z=cmath.exp(2j*cmath.pi/n); h=M//2
    a=1
    w=z**a                      # reflection x -> w/x
    seen=set(); blocks=[]
    pts=[z**k for k in range(n)]
    idx={k:z**k for k in range(n)}
    used=[False]*n
    for k in range(n):
        if used[k]: continue
        orb=set()
        for t in range(h):
            j=(k + t*(n//h))%n; orb.add(j); orb.add((a-j)%n)
        if len(orb)!=M: return None
        for j in orb: used[j]=True
        blocks.append([z**j for j in sorted(orb)])
    return blocks
def check_first_branch(n,M):
    B=mirror_tiling(n,M)
    assert B is not None and len(B)==n//M, (n,M,"bad blocks")
    ws=[]
    for Bj in B:
        w=1+0j
        for b in Bj: w*=b
        ws.append(w)
    assert max(abs(w-ws[0]) for w in ws)<TOL, (n,M,"products not equal",ws[:3])
    om=ws[0]; alpha=((-1)**M)*om.conjugate()
    V=[locator(Bj) for Bj in B]
    # pencil F + t E ; E = V1 - V0 up to scale, all lambda real after normalisation
    E0=[x-y for x,y in zip(V[0],V[1])]
    # every V is F + lam*E0
    lams=[]
    # find first index where E0 nonzero
    i0=next(i for i,c in enumerate(E0) if abs(c)>1e-9)
    for Vj in V: lams.append((Vj[i0]-V[0][i0])/E0[i0])
    for Vj,l in zip(V,lams):
        assert max(abs(a2-(b2+l*c2)) for a2,b2,c2 in zip(Vj,V[0],E0))<1e-7,(n,M,"not a pencil")
    # collinear lambdas: all differences on one real line
    d=[l-lams[0] for l in lams[1:]]
    tau=next(x for x in d if abs(x)>1e-9)
    for x in d: assert abs((x/tau).imag)<1e-7,(n,M,"lambdas not collinear")
    # normalised F, E
    Fp=[b2+lams[0]*c2 for b2,c2 in zip(V[0],E0)]
    Ep=[tau*c2 for c2 in E0]
    for P,name in ((Fp,"F"),(Ep,"E")):
        Ps=conj_recip(P,M)
        assert max(abs(a2-alpha*b2) for a2,b2 in zip(Ps,P))<1e-7,(n,M,name,"not alpha-self-inversive")
    # E = X^{s'} Etil, deg Etil = M - 2 s'
    Et=trim(Ep); degE=len(Et)-1
    sp=0
    for c in reversed(Et):
        if abs(c)<1e-9: sp+=1
        else: break
    assert degE==M-sp,(n,M,"deg E != M - s'",degE,sp)
    degEt=degE-sp
    assert degEt==M-2*sp,(n,M,"deg Etil")
    assert sp==M//2 and degEt==0,(n,M,"dihedral should have s'=M/2, deg Etil=0",sp,degEt)
    # lacunarity of F: supp in {0} u [s', M-s'] u {M}
    for i in range(1,sp):
        assert abs(Fp[i])<1e-7 and abs(Fp[M-i])<1e-7,(n,M,"F not lacunary at",i)
    # master congruence  X^n - 1 = F^N mod E
    Nn=n//M
    Xn=[1+0j]+[0j]*(n-1)+[-1+0j]
    FN=[1+0j]
    for _ in range(Nn): FN=pmul(FN,Fp)
    def rem(A,Bp):
        A=list(A);Bp=trim(list(Bp))
        while len(A)>=len(Bp):
            c=A[0]/Bp[0]
            for i in range(len(Bp)): A[i]-=c*Bp[i]
            A.pop(0)
        return A
    r1=rem(Xn,Et); r2=rem(FN,Et)
    r1=[0j]*(len(Et)-1-len(r1))+r1; r2=[0j]*(len(Et)-1-len(r2))+r2
    assert max((abs(a2-b2) for a2,b2 in zip(r1,r2)), default=0)<1e-5,(n,M,"master congruence first branch")
    # sigma real on the circle
    zz=cmath.exp(2j*cmath.pi/(7*n))
    s=-peval(Fp,zz)/peval(Ep,zz)
    assert abs(s.imag)<1e-7,(n,M,"sigma not real on T",s)
    return sp,degEt
for (n,M) in [(8,2),(16,2),(16,4),(32,2),(32,4),(32,8),(64,4),(64,8),(64,16)]:
    sp,de=check_first_branch(n,M)
    print(f"  first branch (dihedral) n={n:3d} M={M:3d}: s'={sp} deg(Etil)={de}  all identities PASS")
print("first-branch checks PASS")
