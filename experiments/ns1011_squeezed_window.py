#!/usr/bin/env python3
"""ns1011_squeezed_window.py -- the squeezed-window toy experiment (lane file LANE_C_ARITHMETIC.md, entry C23).

OBJECT (not redefined here): Def. 4.3 of ePrint 2026/680 as audited by the campaign and as counted by
experiments/badgamma_hunt.py and notes/THE_PROOF_CHAIN_20260920.md section 0. For a line u + gamma*w of words on
mu_n, code = polynomials of degree < N, rung a:
    BAD(u,w;a) = #{ gamma in F_q : some t-set T, t = n-N-a, has (phi_u + gamma phi_w)(X^j V_T) = 0 for all j < a,
                   with (phi_u(X^j V_T))_j and (phi_w(X^j V_T))_j not both zero }
(phi = syndrome functional, sigma_i = sum_x f(x) x^{i+1}, i < n-N; V_T the locator). Equivalently u + gamma*w agrees
with a codeword on a set S of size N+a on which u, w are not jointly codewords. Every t-set is enumerated: the count
is exact for the given line. It is NOT a maximum over all lines.

PARAMETERS. n = 2^m <= 32, N = n/2, primes q = 1 mod n. Census unit C_1 = binom(n'-1, k'-2), n' = n/M, k' = N/M,
M = M_h = 2^(ceil(log2 a)-1), critical rungs a = M+1.

EXACT CLAIMS TESTED (each an assert; toy checks, never a proof step):
 T0  the engine equals a brute-force evaluation of Def. 4.3 at (n,N) = (8,4), a in {2,3}, q in {17,41}.
 T1  census: the generic one-carrier one-hole line c(x)U(x^M), c = x - h, has BAD = C_1 = 21 at (16,8,3);
     with --n32 also (32,16,5): rho carrier roots in distinct cliques give binom(n',k'-1) - binom(n'-rho,k'-1)
     = 21, 36, 46 for rho = 1, 2, 3.
 T2  the best structured line found at (16,8,3) (phi_1 = evaluation at an odd point of the 2n'-gon,
     phi_2 = e_0 + zeta^3 e_3, carrier x - 1) has BAD = 26 = 16 (layer 1, after merges) + 10 (twists).
 T3  prime dependence, two-term line (sigma_u, sigma_w) = (e_0, e_2) at (16,8,2): BAD = 40 structural at every
     prime; accident certificates (2x2 minors non-zero in Z[zeta_16], zero mod q) occur exactly at
     q in {17, 97, 113, 193, 353, 577} among q = 1 mod 16, q < 2100, their minors have mass 4 or 6, and no
     accident has mass < q^(4/n) (the norm floor of note section 227 / 241.1).
Families covered and NOT covered: see C23. No global maximum is claimed anywhere.
"""

import os, sys, subprocess, tempfile, itertools, random, math

ENGINE_C = r"""// exact bad-gamma engine. compile: gcc -O2 -DNN=16 -DKD=8 -DA=3 -DQ=97ULL -DG=.. eng.c
// stdin: nlines, dump flag; then per line 2*D residues (sigma_u[0..D-1], sigma_w[0..D-1]), D=NN-KD.
// certificate: t-set T (t=NN-KD-A) with (phi_u+gamma phi_w)(X^j V_T)=0, j<A, vectors not both zero.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define D (NN-KD)
#define TT (D-A)
static u64 pt[NN];
static u64 su[TT+1][D], sw[TT+1][D];
static unsigned char *seen; static u64 nbad, ncert; static int dump; static u64 dumped;
static u64 inv(u64 x){u64 r=1,e=Q-2,b=x%Q; while(e){if(e&1)r=r*b%Q; b=b*b%Q; e>>=1;} return r;}
static void leaf(uint32_t mask){
  u64 *U=su[TT],*W=sw[TT]; int j,j0=-1,zu=1;
  for(j=0;j<A;j++){ if(W[j]) {j0=j;break;} }
  for(j=0;j<A;j++) if(U[j]) zu=0;
  if(j0<0){ return; }
  // proportionality
  for(j=0;j<A;j++){ if(j==j0) continue; if((U[j]*W[j0])%Q != (U[j0]*W[j])%Q) return; }
  u64 g=(Q-U[j0])%Q*inv(W[j0])%Q;
  ncert++; if(!seen[g]){seen[g]=1;nbad++;}
  if(dump && dumped<2000000){printf("C %u %llu\n",mask,(unsigned long long)g);dumped++;}
  (void)zu;
}
static void rec(int depth,int start,uint32_t mask){
  if(depth==TT){leaf(mask);return;}
  int L=A+TT-depth; // current length
  for(int i=start;i<=NN-(TT-depth);i++){
    u64 x=pt[i]; u64 *U=su[depth],*W=sw[depth],*U2=su[depth+1],*W2=sw[depth+1];
    for(int j=0;j<L-1;j++){ U2[j]=(U[j+1]+(Q-x)*U[j])%Q; W2[j]=(W[j+1]+(Q-x)*W[j])%Q; }
    rec(depth+1,i+1,mask|(1u<<i));
  }
}
int main(){
  pt[0]=1; for(int i=1;i<NN;i++) pt[i]=pt[i-1]*(G)%Q;
  int nl; if(scanf("%d %d",&nl,&dump)!=2) return 1;
  seen=malloc(Q);
  for(int l=0;l<nl;l++){
    for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); su[0][j]=v%Q;}
    for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); sw[0][j]=v%Q;}
    memset(seen,0,Q); nbad=0; ncert=0; dumped=0;
    rec(0,0,0);
    printf("L %d %llu %llu\n",l,(unsigned long long)nbad,(unsigned long long)ncert); fflush(stdout);
  }
  return 0;
}
"""
_TMP = tempfile.mkdtemp(prefix="ns1011_")

def order_n_elt(n, q):
    for x in range(2, q):
        g = pow(x, (q - 1) // n, q)
        if pow(g, n // 2, q) == q - 1: return g

def run(n, N, a, q, lines, dump=False, g=None):
    g = g or order_n_elt(n, q); exe = os.path.join(_TMP, "eng_%d_%d_%d_%d_%d" % (n, N, a, q, g))
    if not os.path.exists(exe):
        src = os.path.join(_TMP, "eng.c"); open(src, "w").write(ENGINE_C)
        subprocess.check_call(["gcc", "-O2", "-DNN=%d" % n, "-DKD=%d" % N, "-DA=%d" % a, "-DQ=%dULL" % q, "-DG=%dULL" % g, src, "-o", exe])
    inp = "%d %d\n" % (len(lines), 1 if dump else 0) + "\n".join(" ".join(str(v % q) for v in (su + sw)) for su, sw in lines) + "\n"
    out = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split("\n")
    res, certs, cur = [], [], []
    for ln in out:
        if ln.startswith("C"): _, m, gm = ln.split(); cur.append((int(m), int(gm)))
        elif ln.startswith("L"): _, l, nb, nc = ln.split(); res.append((int(nb), int(nc))); certs.append(cur); cur = []
    return (res, certs) if dump else res

# ---- exact arithmetic in Z[zeta_n] -------------------------------------------------------------------
# exact arithmetic in Z[zeta_n] = Z[x]/(x^h+1), h=n/2; elements = python int lists of length h
def zero(h): return [0]*h
def mono(n,e,c=1):
    h=n//2; e%=n; v=[0]*h
    if e>=h: v[e-h]=-c
    else: v[e]=c
    return v
def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def mul(a,b):
    h=len(a); r=[0]*h
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    k=i+j
                    if k>=h: r[k-h]-=x*y
                    else: r[k]+=x*y
    return r
def mulmono(n,a,e):
    h=n//2; e%=n; r=[0]*h
    for i,x in enumerate(a):
        if x:
            k=(i+e)%n
            if k>=h: r[k-h]-=x
            else: r[k]+=x
    return r
def red(a,g,q):
    return sum(c*pow(g,i,q) for i,c in enumerate(a))%q
def mass(a): return sum(c*c for c in a)
def cert_vectors(n,a_rung,su,sw,Tmask):
    """su,sw: exact syndrome vectors (lists of Z[zeta] elements, length D). returns (U_j),(W_j), j<a, exact."""
    U=list(su); W=list(sw)
    for i in range(n):
        if Tmask>>i&1:
            U=[sub(U[j+1],mulmono(n,U[j],i)) for j in range(len(U)-1)]
            W=[sub(W[j+1],mulmono(n,W[j],i)) for j in range(len(W)-1)]
    return U[:a_rung],W[:a_rung]
def classify(n,a_rung,su,sw,Tmask):
    """returns ('S',None) if all 2x2 minors vanish exactly, else ('A', list of masses of nonzero minors)"""
    U,W=cert_vectors(n,a_rung,su,sw,Tmask); ms=[]
    for i in range(a_rung):
        for j in range(i+1,a_rung):
            m=sub(mul(U[i],W[j]),mul(U[j],W[i]))
            if any(m): ms.append(mass(m))
    return ('S',None) if not ms else ('A',ms)


def exact_line(n, N, M, roots, fU, fW):
    """carrier line c(x)U(x^M), c = prod (x - zeta^r); fU, fW = folded syndrome vectors with entries in Z[zeta_n].
    sigma_{M i + j} = c_{M-1-j} * s_i."""
    D = n - N; Dp = D // M; h = n // 2; c = [mono(n, 0)]
    for r in roots:
        new = [zero(h) for _ in range(len(c) + 1)]
        for k, ck in enumerate(c):
            new[k + 1] = add(new[k + 1], ck); new[k] = sub(new[k], mulmono(n, ck, r))
        c = new
    c = c + [zero(h)] * (M - len(c)); out = []
    for s in (fU, fW):
        sig = [zero(h) for _ in range(D)]
        for i in range(Dp):
            for j in range(M): sig[M * i + j] = mul(c[M - 1 - j], s[i])
        out.append(sig)
    return out
def E(n, Dp, i): return [mono(n, 0) if k == i else zero(n // 2) for k in range(Dp)]
def EV(n, M, Dp, j): return [mono(n, (M // 2) * j * i) for i in range(Dp)]
def INT(n, v): return [[c] + [0] * (n // 2 - 1) for c in v]
def reduce_line(line, g, q): return tuple([red(x, g, q) for x in s] for s in line)

def primes_1modn(n, hi):
    return [q for q in range(n + 1, hi, n) if all(q % p for p in range(2, int(q ** .5) + 1))]

def T0():
    n, N = 8, 4; random.seed(0)
    for q in (17, 41):
        g = order_n_elt(n, q); pts = [pow(g, i, q) for i in range(n)]; D = n - N; ninv = pow(n, q - 2, q)
        for a in (2, 3):
            for _ in range(4):
                su = [random.randrange(q) for _ in range(D)]; sw = [random.randrange(q) for _ in range(D)]
                word = lambda s: [sum(s[i] * ninv * pow(x, n - 1 - i, q) for i in range(D)) % q for x in pts]
                u, w = word(su), word(sw)
                def agrees(f, S):
                    S = list(S); base = S[:N]
                    for x in S[N:]:
                        v = 0
                        for b in base:
                            num = den = 1
                            for c in base:
                                if c != b: num = num * (pts[x] - pts[c]) % q; den = den * (pts[b] - pts[c]) % q
                            v = (v + f[b] * num * pow(den, q - 2, q)) % q
                        if v != f[x]: return False
                    return True
                bad = set()
                for S in itertools.combinations(range(n), N + a):
                    if agrees(u, S) and agrees(w, S): continue
                    for gm in range(q):
                        if agrees([(u[i] + gm * w[i]) % q for i in range(n)], S): bad.add(gm)
                assert run(n, N, a, q, [(su, sw)], g=g)[0][0] == len(bad)
    print("T0 PASS  engine == brute-force Def. 4.3 at (8,4)")

def T1(n32):
    q = 1179649
    for (n, N, a, M, roots, want) in [(16, 8, 3, 2, [0], 21)] + ([(32, 16, 5, 4, [0], 21), (32, 16, 5, 4, [0, 1], 36), (32, 16, 5, 4, [0, 1, 2], 46)] if n32 else []):
        g = order_n_elt(n, q); line = exact_line(n, N, M, roots, INT(n, (1, 3, -2, 5)), INT(n, (2, -1, 4, 1)))
        r = run(n, N, a, q, [reduce_line(line, g, q)], g=g)[0]
        npr, kp, rho = n // M, N // M, len(roots)
        assert want == math.comb(npr, kp - 1) - math.comb(npr - rho, kp - 1) and r[0] == want, (n, a, roots, r)
        print("T1 PASS  (n,N,a)=(%d,%d,%d) carrier roots %s: BAD = %d = binom(n',k'-1) - binom(n'-rho,k'-1); C_1 = 21" % (n, N, a, roots, r[0]))

def T2():
    n, N, a, M, q = 16, 8, 3, 2, 1179649; g = order_n_elt(n, q); Dp = 4
    fW = [add(x, mulmono(n, y, 3)) for x, y in zip(E(n, Dp, 0), E(n, Dp, 3))]
    line = exact_line(n, N, M, [0], EV(n, M, Dp, 1), fW)
    r = run(n, N, a, q, [reduce_line(line, g, q)], g=g)[0]
    assert r == (26, 138), r
    print("T2 PASS  structured line at (16,8,3): BAD = 26 = 1.238 C_1 (138 certificates)")

def T3():
    n, N, a = 16, 8, 2; D = 8
    line = ([mono(n, 0) if i == 0 else zero(8) for i in range(D)], [mono(n, 0) if i == 2 else zero(8) for i in range(D)])
    acc_primes = []
    for q in primes_1modn(n, 2100) + [65537, 1179649]:
        g = order_n_elt(n, q); res, certs = run(n, N, a, q, [reduce_line(line, g, q)], dump=True, g=g)
        S, A, masses = set(), set(), []
        for T, gm in certs[0]:
            kind, ms = classify(n, a, line[0], line[1], T)
            if kind == 'S': S.add(gm)
            else: A.add(gm); masses += ms
        for m in masses: assert m >= q ** (4.0 / n), (q, m)
        assert len(S) == (16 if q == 17 else 40), (q, len(S))
        if masses: acc_primes.append(q); assert set(masses) <= {4, 6}
    assert acc_primes == [17, 97, 113, 193, 353, 577], acc_primes
    print("T3 PASS  two-term line (e_0,e_2) at (16,8,2): 40 structural at every q > 17; accidents exactly at", acc_primes, "masses in {4,6}; none below q^(4/n)")

if __name__ == "__main__":
    T0(); T1("--n32" in sys.argv); T2(); T3()
    print("ALL PASS (toy checks only; the prize is not proved)")
