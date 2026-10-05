#!/usr/bin/env python3
"""o026gb_mixed_stratum.py -- the mixed stratum of the level-2 structured line and its growth (draft
notes/lanes/drafts/DRAFT_mixed_stratum_20261004.md, UNGATED).

OBJECT. The structured line of experiments/ns1011_squeezed_window.py T2, at every horizon: n = 2n', N = n' (rate 1/2) or any
even N, level M = 2, rung a = 3 = M + 1, carrier x - 1 (hole at the point 1), u = evaluation at the folded point x = zeta (e' = 1),
w = e_0 + zeta^j e_{m'} with the twist condition j = m' e'. Def. 4.3 exactly as in ns1011 (BAD = number of distinct bad gamma).
The reflection s -> c - s, c = n/2 + 1 (the one productive axis, image note 54.2) and the antipode generate a Klein group whose
orbits {s, c-s, s+n/2, c-s+n/2} we call Klein orbits; there are K = n/4 of them, the hole's orbit O0 = {0, c, n/2, 1} among them.
Each other orbit can carry: nothing; a MIRROR PAIR ({s, c-s} or its antipodal image -- 2 sheets); a single ANTIPODAL PAIR
({x, x + n/2}, x in {s, c-s} -- one horizon point, signed offset u = +-(2s-1) from the axis); or the FULL orbit.

CLAIMS (each an assert):
 G1  ground truth reproduced: (16,8,3) BAD 26 on 138 certificates, split 16 + 10; (32,16,3) BAD 6271 on 55310, split 2030 + 4241
     (layer one = gamma attained by an antipodally closed T u {hole}).                                                    [T]
 G2  the mirror family: every set T u {hole} symmetric under s -> c - s is a certificate, and there are exactly C(n'-1, k'+1)
     of them (= C_1 = C(n'-1, k'-2) exactly at rate 1/2), at all even k' for n' = 8, 16.                                 [T]
 G3  Klein reduction: the census restricted to Klein-profiled T reproduces BAD, layer one and twist exactly at
     (16,8), (16,4), (32,16), (32,8), (32,12), (32,20).                                                                  [T]
 G4  pin rule: a Klein-profiled T whose orbits mix mirror pairs and antipodal pairs is a certificate IFF the signed offsets of
     its antipodal pairs satisfy  sum u_i == c(O0) (mod n),  c = 0 when O0 contributes its mirror pair {c} or is full,
     c = 1 when it contributes its antipodal pair or the doubled hole; exhaustive at (32,16), 1500 random sets at (64,32).  [T]
 G5  per-skeleton law: for a mixed skeleton (orbits carrying m mirror pairs, a antipodal pairs, F full),
     #certificates = 2^m * #{eps : pin},  #distinct gamma = 2^m * rho * comp,  rho = 1 (O0 = {c} or doubled hole), 1/2 (O0 =
     {n/2} or full), comp = number of components of the pinned sign vectors under flipping zero-sum blocks;
     exact on every mixed skeleton at (32,16) (skeleton-sum 1144) and on 40 random skeletons at (64,32).                   [T]
 G6  sharing and the twist decomposition: at (32,16) the mixed gamma number 1030 distinct against the skeleton-sum 1144;
     skeletons per gamma histogram 1:940 2:70 3:17 4:2 5:1 (mixed skeletons only); the mirror family has 3814 distinct gamma,
     322 in layer one; the mixed gamma meet layer one in 223 and the mirror family in 129; and (mirror u mixed) minus layer
     one has exactly 4241 elements = the twist count of G1, so every twist gamma is a mirror or a mixed gamma (at (16,8) the
     mixed stratum is empty and the 10 twists are the 16 mirror gamma minus 6 in layer one);
     at (64,32) a seeded sample of 40000 mixed certificates has at most 2 collisions between different skeletons.         [T]
 G7  the lower bound LB(n') = sum over pin-admissible mixed skeletons of 2^m * rho (comp >= 1), in units of C_1:
     0.20 (n'=16), 5.7 (32), ~490 (64), ~1.0e6 (128); log2 LB(128) > 126.857 + 15, i.e. above eps* |F| = 2^126.857 by more
     than 2^15. The skeleton count's generating function is (1 + 3y + y^2)^(K-1) -- growth (5/4)^K against C_1.          [T] for the
     numbers (admissibility sampled with a fixed seed), [C] as a statement about distinct gamma beyond n' = 32 (G5, G6 beyond
     the measured conductors).
Runtime ~3 min (3 min 8 s, one core; longer on a loaded machine). Toy and extrapolation only; the prize is not proved.
"""
import os, sys, math, random, itertools, subprocess, tempfile
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as W

QBIG = 2305843009213689601          # 61-bit prime, = 1 mod 128: certificate tests are characteristic-0 faithful in practice
Q0 = 1179649
_TMP = tempfile.mkdtemp(prefix="o026gb_")

# ---------------------------------------------------------------- the line and the orbits
def line_for(n, N, M=2, e=1):
    D = n - N; Dp = D // M; mp = Dp - 1; j = mp * (M // 2) * e
    fU = W.EV(n, M, Dp, e)
    fW = [W.add(x, W.mulmono(n, y, j)) for x, y in zip(W.E(n, Dp, 0), W.E(n, Dp, mp))]
    return W.exact_line(n, N, M, [0], fU, fW)

def orbits(n):
    h = n // 2; c = h + 1; seen = set(); orbs = []
    for s in range(n):
        if s in seen: continue
        O = [s % n, (c - s) % n, (s + h) % n, (c - s + h) % n]; seen |= set(O); orbs.append(O)
    orbs.sort(key=lambda O: 0 if 0 in O else 1)
    return orbs

def o0_types(n):
    h = n // 2; c = h + 1      # T cap O0, pin constant, rho
    return {'B': ([c], 0, 1.0), 'L': ([h], 1, 0.5), 'A': ([c, h, 1], 0, 0.5), 'X': ([0, c, h], 1, 1.0)}

# ---------------------------------------------------------------- C engines
KLEIN_C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 Q; static int n,KD,A,D,TT,K; static int nopt[64], olen[64][20], opts[64][20][4], okind[64][20], kind[64];
static u64 pt[128]; static u64 (*su)[128], (*sw)[128]; static int cnt[128], remcap[65];
static u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%Q);}
static u64 invm(u64 x){u64 r=1,e=Q-2,b=x%Q; while(e){if(e&1)r=mulm(r,b); b=mulm(b,b); e>>=1;} return r;}
static void leaf(){ u64 *U=su[TT],*W=sw[TT]; int j,j0=-1; for(j=0;j<A;j++) if(W[j]){j0=j;break;} if(j0<0) return;
  for(j=0;j<A;j++){ if(j==j0) continue; if(mulm(U[j],W[j0])!=mulm(U[j0],W[j])) return; }
  u64 g=mulm((Q-U[j0])%Q,invm(W[j0])); int closed=1,h=n/2;
  for(int s=0;s<n;s++){ int in=cnt[s]>0||s==0, ina=cnt[(s+h)%n]>0||((s+h)%n)==0; if(in&&!ina){closed=0;break;} }
  int nm=0,na=0,nf=0; for(int i=1;i<K;i++){ if(kind[i]==1)nm++; else if(kind[i]==2)na++; else if(kind[i]==3)nf++; }
  unsigned long long mk=0; for(int s=0;s<n;s++) if(cnt[s]) mk|=1ULL<<s;
  printf("%llu %d %d %d %d %d %d %llu\n",(unsigned long long)g,closed&&!(cnt[0]>0),cnt[0]>0,kind[0],nm,na,nf,mk); }
static void addpt(int d,int x){int L=A+TT-d; u64 *U=su[d],*W=sw[d],*U2=su[d+1],*W2=sw[d+1]; u64 xv=pt[x];
  for(int j=0;j<L-1;j++){U2[j]=(U[j+1]+mulm(Q-xv,U[j]))%Q; W2[j]=(W[j+1]+mulm(Q-xv,W[j]))%Q;}}
static void rec(int oi,int d){ if(d==TT){ for(int i=oi;i<K;i++) kind[i]=0; leaf(); return; } if(oi==K) return; if(d+remcap[oi]<TT) return;
  for(int o=0;o<nopt[oi];o++){ int L=olen[oi][o]; if(d+L>TT) continue; kind[oi]=okind[oi][o]; int dd=d;
    for(int i=0;i<L;i++){ addpt(dd,opts[oi][o][i]); cnt[opts[oi][o][i]]++; dd++; } rec(oi+1,dd); for(int i=0;i<L;i++) cnt[opts[oi][o][i]]--; } }
int main(){ unsigned long long q,g; if(scanf("%d %d %d %llu %llu",&n,&KD,&A,&q,&g)!=5) return 1; Q=q; D=n-KD; TT=D-A;
  pt[0]=1; for(int i=1;i<n;i++) pt[i]=mulm(pt[i-1],g); scanf("%d",&K);
  for(int i=0;i<K;i++){ scanf("%d",&nopt[i]); for(int o=0;o<nopt[i];o++){ scanf("%d %d",&okind[i][o],&olen[i][o]); for(int k=0;k<olen[i][o];k++) scanf("%d",&opts[i][o][k]); } }
  su=malloc(sizeof(u64)*128*(TT+2)); sw=malloc(sizeof(u64)*128*(TT+2));
  for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); su[0][j]=v%Q;} for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); sw[0][j]=v%Q;}
  remcap[K]=0; for(int i=K-1;i>=0;i--){int m=0; for(int o=0;o<nopt[i];o++) if(olen[i][o]>m) m=olen[i][o]; remcap[i]=remcap[i+1]+m;}
  rec(0,0); return 0; }
"""
SKEL_C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 Q; static int n,KD,A,D,K; static u64 pt[128], su0[128], sw0[128]; static int orb[64][4];
static u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%Q);}
static u64 invm(u64 x){u64 r=1,e=Q-2,b=x%Q; while(e){if(e&1)r=mulm(r,b); b=mulm(b,b); e>>=1;} return r;}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y;}
static u64 U[130][128],Wv[130][128]; static int base[128],nb,mo[64],ao[64],nm,na; static u64 *gam; static long ng;
static void addpt(int d,int x){int L=D-d; u64 xv=pt[x]; for(int j=0;j<L-1;j++){U[d+1][j]=(U[d][j+1]+mulm(Q-xv,U[d][j]))%Q; Wv[d+1][j]=(Wv[d][j+1]+mulm(Q-xv,Wv[d][j]))%Q;}}
static void leaf(int d){ u64 *u=U[d],*w=Wv[d]; int j0=-1; for(int j=0;j<A;j++) if(w[j]){j0=j;break;} if(j0<0) return;
  for(int j=0;j<A;j++){ if(j==j0) continue; if(mulm(u[j],w[j0])!=mulm(u[j0],w[j])) return; } gam[ng++]=mulm((Q-u[j0])%Q,invm(w[j0])); }
static void rec(int i,int d){ if(i==nm+na){ leaf(d); return; } int *O = i<nm ? orb[mo[i]] : orb[ao[i-nm]]; int p0,p1,p2,p3;
  if(i<nm){p0=O[0];p1=O[1];p2=O[2];p3=O[3];} else {p0=O[0];p1=O[2];p2=O[1];p3=O[3];}
  addpt(d,p0); addpt(d+1,p1); rec(i+1,d+2); addpt(d,p2); addpt(d+1,p3); rec(i+1,d+2); }
int main(){ unsigned long long q,g; scanf("%d %d %d %llu %llu %d",&n,&KD,&A,&q,&g,&K); Q=q; D=n-KD;
  pt[0]=1; for(int i=1;i<n;i++) pt[i]=mulm(pt[i-1],g); for(int i=0;i<K;i++) for(int k=0;k<4;k++) scanf("%d",&orb[i][k]);
  for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); su0[j]=v%Q;} for(int j=0;j<D;j++){unsigned long long v; scanf("%llu",&v); sw0[j]=v%Q;}
  gam=malloc(sizeof(u64)*(1<<22)); int ns; scanf("%d",&ns);
  for(int s=0;s<ns;s++){ int n0,nf; scanf("%d",&n0); nb=0; for(int i=0;i<n0;i++) scanf("%d",&base[nb++]);
    scanf("%d",&nf); for(int i=0;i<nf;i++){int o; scanf("%d",&o); for(int k=0;k<4;k++) base[nb++]=orb[o][k];}
    scanf("%d",&nm); for(int i=0;i<nm;i++) scanf("%d",&mo[i]); scanf("%d",&na); for(int i=0;i<na;i++) scanf("%d",&ao[i]);
    for(int j=0;j<D;j++){U[0][j]=su0[j];Wv[0][j]=sw0[j];} for(int i=0;i<nb;i++) addpt(i,base[i]);
    ng=0; rec(0,nb); qsort(gam,ng,sizeof(u64),cmp); long nd=0; for(long i=0;i<ng;i++) if(i==0||gam[i]!=gam[i-1]) nd++;
    printf("%ld %ld\n",ng,nd); }
  return 0; }
"""
def _exe(name, src):
    exe = os.path.join(_TMP, name)
    if not os.path.exists(exe):
        c = exe + ".c"; open(c, "w").write(src); subprocess.check_call(["gcc", "-O2", c, "-o", exe])
    return exe

def klein_census(n, N, q=Q0, A=3):
    g = W.order_n_elt(n, q); orbs = orbits(n); lines = [str(len(orbs))]
    for O in orbs:
        s, ms, sa, msa = O
        if 0 in O: opts = [(i, list(o)) for i, o in enumerate([x for r in range(5) for x in itertools.combinations(O, r)])]
        else: opts = [(0, []), (1, [s, ms]), (1, [sa, msa]), (2, [s, sa]), (2, [ms, msa]), (3, O)]
        lines.append(str(len(opts)) + " " + " ".join("%d %d %s" % (k, len(o), " ".join(map(str, o))) for k, o in opts))
    su, sw = W.reduce_line(line_for(n, N), g, q)
    inp = "%d %d %d %d %d\n" % (n, N, A, q, g) + "\n".join(lines) + "\n" + " ".join(map(str, su + sw)) + "\n"
    out = subprocess.run([_exe("klein", KLEIN_C)], input=inp, capture_output=True, text=True).stdout
    return [tuple(map(int, l.split())) for l in out.split("\n") if l]

def skeleton_counts(n, N, o0, sks, q=QBIG, A=3):
    K = n // 4; g = W.order_n_elt(n, q); orbs = orbits(n); su, sw = W.reduce_line(line_for(n, N), g, q)
    inp = "%d %d %d %d %d %d\n" % (n, N, A, q, g, K) + "\n".join(" ".join(map(str, O)) for O in orbs) + "\n" + " ".join(map(str, su + sw)) + "\n%d\n" % len(sks)
    inp += "\n".join("%d %s %d %s %d %s %d %s" % (len(o0), " ".join(map(str, o0)), len(fo), " ".join(map(str, fo)), len(mo), " ".join(map(str, mo)), len(ao), " ".join(map(str, ao))) for mo, ao, fo in sks) + "\n"
    out = subprocess.run([_exe("skel", SKEL_C)], input=inp, capture_output=True, text=True).stdout.split("\n")
    return [tuple(map(int, l.split())) for l in out[:len(sks)]]

# ---------------------------------------------------------------- python certificate test (for sampling at n = 64)
class Line:
    def __init__(s, n, N, q=QBIG, A=3):
        s.n, s.q, s.A = n, q, A; s.g = W.order_n_elt(n, q); s.pt = [pow(s.g, i, q) for i in range(n)]
        s.su, s.sw = W.reduce_line(line_for(n, N), s.g, q); s.orbs = orbits(n); s.h = n // 2
    def gamma(s, T):
        q = s.q; U = list(s.su); V = list(s.sw)
        for x in T:
            xv = s.pt[x]; U = [(U[j + 1] - xv * U[j]) % q for j in range(len(U) - 1)]; V = [(V[j + 1] - xv * V[j]) % q for j in range(len(V) - 1)]
        U = U[:s.A]; V = V[:s.A]; j0 = next((j for j in range(s.A) if V[j]), None)
        if j0 is None: return None
        if any((U[j] * V[j0] - U[j0] * V[j]) % q for j in range(s.A)): return None
        return (-U[j0]) * pow(V[j0], q - 2, q) % q
    def build(s, o0, mo, mb, ao, ab, fo):
        T = list(o0)
        for i, b in zip(mo, mb): O = s.orbs[i]; T += [O[0], O[1]] if b == 0 else [O[2], O[3]]
        for i, b in zip(ao, ab): O = s.orbs[i]; x = O[0] if b == 0 else O[1]; T += [x, (x + s.h) % s.n]
        for i in fo: T += s.orbs[i]
        return T

def offsets(n):     # per non-hole orbit: the two signed offsets of its antipodal-pair choices
    return [((2 * O[0] - 1) % n, (2 * O[1] - 1) % n) for O in orbits(n)[1:]]

def pin_patterns(n, ao, cc):
    off = offsets(n); out = []
    for bits in itertools.product((0, 1), repeat=len(ao)):
        if sum(off[i - 1][b] for i, b in zip(ao, bits)) % n == cc: out.append(bits)
    return out

def components(n, ao, patterns):
    off = offsets(n); val = set(patterns); comp = {}; a = len(ao); ncomp = 0
    for p in patterns:
        if p in comp: continue
        ncomp += 1; comp[p] = ncomp; stack = [p]
        while stack:
            e = stack.pop(); u = [off[i - 1][b] for i, b in zip(ao, e)]
            for r in range(1, a + 1):
                for B in itertools.combinations(range(a), r):
                    if sum(u[i] for i in B) % n: continue
                    e2 = tuple(1 - e[i] if i in B else e[i] for i in range(a))
                    if e2 in val and e2 not in comp: comp[e2] = ncomp; stack.append(e2)
    return ncomp

def mixed_classes(n, N):
    K = n // 4; t = n - N - 3; out = []
    for key, (o0, cc, rho) in o0_types(n).items():
        r = t - len(o0)
        for F in range(0, r // 4 + 1):
            for m in range(0, (r - 4 * F) // 2 + 1):
                a = (r - 4 * F - 2 * m) // 2
                if 2 * m + 2 * a + 4 * F != r or m + a + F > K - 1 or a < 1: continue
                if (key in 'BX' and m < 2) or (key in 'LA' and m < 3): continue
                out.append((key, o0, cc, rho, m, a, F))
    return out

def law(n, key, cc, rho, mo, ao):
    pats = pin_patterns(n, ao, cc)
    if not pats: return 0, 0
    return (2 ** len(mo)) * len(pats), int((2 ** len(mo)) * rho * components(n, ao, pats))

# ---------------------------------------------------------------- the claims
def G1():
    for (n, N, want, split) in [(16, 8, (26, 138), (16, 10)), (32, 16, (6271, 55310), (2030, 4241))]:
        g = W.order_n_elt(n, Q0); res, certs = W.run(n, N, 3, Q0, [W.reduce_line(line_for(n, N), g, Q0)], dump=True, g=g)
        assert res[0] == want, res
        h = n // 2; L1 = set(); allg = set()
        for mask, gm in certs[0]:
            S = {i for i in range(n) if mask >> i & 1} | {0}; allg.add(gm)
            if not (mask & 1) and all((s + h) % n in S for s in S): L1.add(gm)
        assert (len(L1), len(allg - L1)) == split
    print("G1 PASS  ground truth (16,8,3) 26/138 = 16+10, (32,16,3) 6271/55310 = 2030+4241")

def G2():
    for n in (16, 32):
        for N in range(4, n, 4):
            kp = N // 2; npr = n // 2; h = n // 2; c = h + 1; sym = 0
            for row in klein_census(n, N):
                mk = row[7]
                if mk & 1: continue
                S = {i for i in range(n) if mk >> i & 1} | {0}
                if all((c - s) % n in S for s in S): sym += 1
            assert sym == math.comb(npr - 1, kp + 1), (n, N, sym)
            if kp * 2 == npr: assert sym == math.comb(npr - 1, kp - 2)
    print("G2 PASS  mirror family = C(n'-1, k'+1) at every even k' for n' = 8, 16 (= C_1 at rate 1/2)")

def G3():
    for (n, N) in [(16, 8), (16, 4), (32, 16), (32, 8), (32, 12), (32, 20)]:
        g = W.order_n_elt(n, Q0); bf = W.run(n, N, 3, Q0, [W.reduce_line(line_for(n, N), g, Q0)], g=g)[0][0]
        rows = klein_census(n, N); allg = {r[0] for r in rows}
        assert len(allg) == bf, (n, N, len(allg), bf)
    print("G3 PASS  the Klein-profiled census reproduces BAD exactly at six points")

def G4():
    n, N = 32, 16; h, c = 16, 17; orbs = orbits(n); off = offsets(n)
    cert = {r[7] for r in klein_census(n, N, q=QBIG)}
    t = n - N - 3; checked = 0
    typemap = {tuple(sorted(o0)): (key, cc) for key, (o0, cc, rho) in o0_types(n).items()}
    def rec(i, T, usum, nm, na):
        nonlocal checked
        if len(T) > t: return
        if i == len(orbs) - 1:
            if len(T) != t or nm == 0 or na == 0: return
            key, cc = typemap[o0k]
            if (key in 'BX' and nm < 2) or (key in 'LA' and nm < 3): return
            mk = sum(1 << x for x in T); checked += 1
            assert (mk in cert) == (usum % n == cc), (sorted(T), usum % n, cc)
            return
        s, ms, sa, msa = orbs[i + 1]
        rec(i + 1, T, usum, nm, na)
        for P in ([s, ms], [sa, msa]): rec(i + 1, T + P, usum, nm + 1, na)
        for b, x in enumerate((s, ms)): rec(i + 1, T + [x, (x + h) % n], usum + off[i][b], nm, na + 1)
        rec(i + 1, T + [s, ms, sa, msa], usum, nm, na)
    for o0k, (key, cc) in typemap.items():
        rec(0, list(o0k), 0, 0, 0)
    L = Line(64, 32); rng = random.Random(5); n2 = 64; off2 = offsets(n2); pos = tot = 0
    for _ in range(1500):
        key = rng.choice('BLAX'); o0, cc, rho = o0_types(n2)[key]; r = 29 - len(o0)
        F = rng.randint(0, (r - 4) // 4); m = rng.randint(1, (r - 4 * F) // 2 - 1); a = (r - 4 * F - 2 * m) // 2
        if m + a + F > 15: continue
        idx = list(range(1, 16)); rng.shuffle(idx); mo, ao, fo = idx[:m], idx[m:m + a], idx[m + a:m + a + F]
        ab = [rng.randint(0, 1) for _ in ao]
        for _ in range(500):
            if sum(off2[i - 1][b] for i, b in zip(ao, ab)) % n2 == cc: break
            ab = [rng.randint(0, 1) for _ in ao]
        pin = sum(off2[i - 1][b] for i, b in zip(ao, ab)) % n2 == cc
        isc = L.gamma(L.build(o0, mo, [rng.randint(0, 1) for _ in mo], ao, ab, fo)) is not None
        assert isc == pin; tot += 1; pos += isc
    assert pos > 100
    print("G4 PASS  pin rule: exhaustive on %d mixed Klein sets at (32,16); %d random sets at (64,32) (%d certificates)" % (checked, tot, pos))

def G5():
    n, N = 32, 16; K = 8; csum = dsum = 0
    for key, o0, cc, rho, m, a, F in mixed_classes(n, N):
        sks = []
        for mo in itertools.combinations(range(1, K), m):
            rest = [i for i in range(1, K) if i not in mo]
            for ao in itertools.combinations(rest, a):
                rest2 = [i for i in rest if i not in ao]
                for fo in itertools.combinations(rest2, F): sks.append((list(mo), list(ao), list(fo)))
        for (mo, ao, fo), (rc, rd) in zip(sks, skeleton_counts(n, N, o0, sks)):
            assert (rc, rd) == law(n, key, cc, rho, mo, ao), (key, mo, ao, fo, rc, rd)
            csum += rc; dsum += rd
    assert (csum, dsum) == (1760, 1144), (csum, dsum)
    n, N, K = 64, 32, 16; rng = random.Random(9); tested = 0
    cls = [x for x in mixed_classes(n, N) if x[5] <= 10 and x[4] + x[5] <= 13]
    for key, o0, cc, rho, m, a, F in rng.sample(cls, 10):
        sks = []
        for _ in range(4):
            idx = list(range(1, K)); rng.shuffle(idx); sks.append((sorted(idx[:m]), sorted(idx[m:m + a]), sorted(idx[m + a:m + a + F])))
        for (mo, ao, fo), got in zip(sks, skeleton_counts(n, N, o0, sks)):
            assert got == law(n, key, cc, rho, mo, ao), (key, mo, ao, fo, got); tested += 1
    print("G5 PASS  per-skeleton law exact on every mixed skeleton at (32,16) (certs 1760, skeleton-sum 1144) and on %d at (64,32)" % tested)

def G6():
    n, N = 32, 16; orbs = orbits(n); typemap = {tuple(sorted(o0)): (key, rho) for key, (o0, cc, rho) in o0_types(n).items()}
    gsk = defaultdict(set); L1 = set(); mirror = set()
    for g_, cl, mu, k0, nm, na, nf, mk in klein_census(n, N, q=QBIG):
        if cl: L1.add(g_); continue
        T = {i for i in range(n) if mk >> i & 1}; key = typemap.get(tuple(sorted(T & set(orbs[0]))), (None,))[0]
        if key is None: continue
        if na == 0:
            if key in 'BA': mirror.add(g_)
            continue
        if (key in 'BX' and nm >= 2) or (key in 'LA' and nm >= 3):
            sk = tuple(tuple(sorted(i for i, O in enumerate(orbs[1:], 1) if sorted(O.index(x) for x in O if x in T) in pats))
                       for pats in ([[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 1, 2, 3]]))
            gsk[g_].add((key,) + sk)
    hist = sorted(Counter(len(v) for v in gsk.values()).items())
    assert len(gsk) == 1030 and hist == [(1, 940), (2, 70), (3, 17), (4, 2), (5, 1)], (len(gsk), hist)
    mixed = set(gsk)
    assert (len(mirror), len(mirror & L1), len(mixed & L1), len(mixed & mirror)) == (3814, 322, 223, 129)
    assert len((mirror | mixed) - L1) == 4241                                   # = the twist count of G1: nothing else
    n, K, t = 64, 16, 29; L = Line(n, 32); off = offsets(n); rng = random.Random(11)
    cls = mixed_classes(n, 32); wts = [math.comb(K - 1, m) * math.comb(K - 1 - m, a) * math.comb(K - 1 - m - a, F) * 2 ** m * rho for key, o0, cc, rho, m, a, F in cls]
    def sample_pin(ao, cc):
        d = [off[i - 1] for i in ao]; a = len(d); cnt = [[0] * n for _ in range(a + 1)]
        for x in range(n): cnt[a][x] = 1 if x == cc else 0
        for j in range(a - 1, -1, -1):
            u, v = d[j]
            for x in range(n): cnt[j][x] = cnt[j + 1][(x + u) % n] + cnt[j + 1][(x + v) % n]
        if cnt[0][0] == 0: return None
        x = 0; bits = []
        for j in range(a):
            u, v = d[j]
            if rng.random() < cnt[j + 1][(x + u) % n] / cnt[j][x]: bits.append(0); x = (x + u) % n
            else: bits.append(1); x = (x + v) % n
        return bits
    seen = {}; coll = 0; samples = 0
    while samples < 40000:
        key, o0, cc, rho, m, a, F = rng.choices(cls, wts)[0]
        idx = list(range(1, K)); rng.shuffle(idx); mo, ao, fo = sorted(idx[:m]), sorted(idx[m:m + a]), sorted(idx[m + a:m + a + F])
        bits = sample_pin(ao, cc)
        if bits is None: continue
        g_ = L.gamma(L.build(o0, mo, [rng.randint(0, 1) for _ in mo], ao, bits, fo)); assert g_ is not None
        samples += 1; sk = (key, tuple(mo), tuple(ao), tuple(fo))
        if g_ in seen and seen[g_] != sk: coll += 1
        seen.setdefault(g_, sk)
    assert coll <= 2, coll
    print("G6 PASS  sharing: 1030 mixed gamma vs skeleton-sum 1144 at (32,16), max 5 skeletons per gamma; twists = (3814 mirror u 1030 mixed) - layer one = 4241; %d cross-skeleton collisions in 40000 samples at (64,32)" % coll)

def LB(n, nsamp=1500, seed=3):
    K = n // 4; t = n // 2 - 3; off = offsets(n); rng = random.Random(seed); full = (1 << n) - 1
    rot = lambda X, k: ((X << k) | (X >> (n - k))) & full
    total = 0.0
    for key, o0, cc, rho, m, a, F in mixed_classes(n, n // 2):
        if a % 2 != cc: continue
        nsk = math.comb(K - 1, m) * math.comb(K - 1 - m, a) * math.comb(K - 1 - m - a, F); ns = min(nsamp, nsk); hits = 0
        for _ in range(ns):
            S = 1
            for i in rng.sample(range(K - 1), a): S = rot(S, off[i][0]) | rot(S, off[i][1])
            hits += (S >> cc) & 1
        total += nsk * hits / ns * 2 ** m * rho
    return total

def G7():
    C1 = lambda n: math.comb(n // 2 - 1, n // 4 - 2)
    r = {n: LB(n) / C1(n) for n in (32, 64, 128, 256)}
    assert abs(r[32] - 1012 / 5005) < 1e-9, r[32]
    assert 5.0 < r[64] < 6.5 and 300 < r[128] < 700 and 5e5 < r[256] < 2e6, r
    lb256 = math.log2(r[256] * C1(256)); assert lb256 > 126.857 + 15, lb256
    print("G7 PASS  lower bound in units of C_1: n'=16 %.3f, 32 %.2f, 64 %.0f, 128 %.3g; log2 at n'=128 = %.2f > 126.857 + 15" % (r[32], r[64], r[128], r[256], lb256))

if __name__ == "__main__":
    G1(); G2(); G3(); G4(); G5(); G6(); G7()
    print("ALL PASS (toy census, exact at n' <= 16, sampled at n' = 32, extrapolated beyond; the prize is not proved)")
