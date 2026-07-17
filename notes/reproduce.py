from mpmath import mp, mpf, log, sqrt
mp.dps = 60

def Hq(x, log2q):
    x = mpf(x); lq = mpf(log2q)
    if x <= 0: return mpf(0)
    log2_qm1 = lq + log(1 - mpf(2)**(-lq), 2)
    h2 = -x*log(x,2) - (1-x)*log(1-x,2)
    return (x*log2_qm1 + h2)/lq

def dLDC(rho, log2q):
    target = 1 - mpf(rho)
    lo, hi = mpf('0.01'), mpf('0.999999')
    for _ in range(300):
        mid = (lo+hi)/2
        if Hq(mid, log2q) < target: lo = mid
        else: hi = mid
    return (lo+hi)/2

rhos = [mpf(1)/2, mpf(1)/4, mpf(1)/8, mpf(1)/16]
for l2q in [31, 64, 128, 192, 256]:
    print(f"--- log2 q = {l2q} ---")
    for r in rhos:
        d = dLDC(r, l2q)
        gap = float(1 - r - d); J = float(1 - sqrt(r))
        frac = (float(d) - J)/(float(1-r) - J)
        print(f" rho=1/{int(1/float(r))}: dLDC={float(d):.6f}  gap={gap:.6f}  gap*log2q={gap*l2q:.5f}  window_closed={frac*100:.2f}%")
from mpmath import mp, mpf, log, sqrt, loggamma, exp, e, pi
mp.dps = 60

def log2binom(n, k):
    n=mpf(n); k=mpf(k)
    return (loggamma(n+1)-loggamma(k+1)-loggamma(n-k+1))/log(2)

# exact C(64,32) etc.
import math
print("C(64,32) =", math.comb(64,32), " log2 =", math.log2(math.comb(64,32)))
print("C(96,48) log2 =", math.log2(math.comb(96,48)))
print("C(128,64) log2 =", math.log2(math.comb(128,64)))
print("C(128,32) =", math.comb(128,32), " log2=", math.log2(math.comb(128,32)))
print("asymptotic (s/2 choose s/4) ~ 2^{s/2} * sqrt(4/(pi s)); s=128 ->", float(2**64*(4/(3.14159265*128))**0.5), "vs exact", math.comb(64,32))

# thresholds: smallest s with C(s, floor(s/2)) >= 2^64  (budget for q=2^192, eps*=2^-128)
def thr_central(target_log2):
    s=1
    while math.log2(math.comb(s, s//2)) < target_log2: s+=1
    return s
print("min s with C(s,s/2)>=2^64:", thr_central(64))

# smallest s with C(s, rho*s) >= 2^64 for the four rates (s multiple of 1/rho)
for inv in [2,4,8,16]:
    s = inv
    while math.log2(math.comb(s, s//inv)) < 64: s += inv
    print(f"rho=1/{inv}: min s with C(s, rho s) >= 2^64 : s={s}  (asymptotic 64/h2 = {64/( -(1/inv)*math.log2(1/inv)-(1-1/inv)*math.log2(1-1/inv) ):.1f})")

# E[Lambda] at Johnson radius: n=2^24, log2 q=192, rho=1/2
n = mpf(2)**24
for l2q in [128, 192]:
    for rho, name in [(mpf(1)/2,'1/2')]:
        k = rho*n
        for delta,label in [(1-sqrt(rho), 'Johnson'), (mpf('0.4948'),'~dLDC(192)')]:
            r = delta*n
            # log2 E[Lambda] = (k-n)l2q + log2 Vol(r); Vol ~ sum C(n,i)(q-1)^i, dominated by i=r since q huge
            log2vol = log2binom(n, r) + r*l2q  # (q-1)^r ~ q^r
            print(f"l2q={l2q} rho={name} delta={float(delta):.4f} ({label}): log2 E[Lambda] ~ {float((k-n)*l2q + log2vol):.3e}")

# radius where E[Lambda] = 2^{-128} q vs = 1: shift in delta for n=2^24, l2q=192, rho=1/2
# E[Lambda] ~ 2^{ n l2q (Hq(delta) - (1-rho)) }; set = 2^{l2q-128}: Hq(delta)-(1-rho) = (l2q-128)/(n l2q)
shift = (192-128)/(float(n)*192)
print("relative entropy shift for 128-bit budget:", shift, "-> delta shift ~ same magnitude:", shift)
import numpy as np, math, itertools, sys
from collections import Counter

BB = 2**31 - 2**27 + 1          # BabyBear, 2-adicity 27
GL = 2**64 - 2**32 + 1          # Goldilocks, 2-adicity 32

def find_gen(p, factors):
    for g in range(2, 100):
        if all(pow(g, (p-1)//f, p) != 1 for f in factors):
            return g
    raise RuntimeError

gBB = find_gen(BB, [2,3,5])
gGL = find_gen(GL, [2,3,5,17,257,65537])
print("generators:", gBB, gGL)

def subgroup(p, g, s):
    w = pow(g, (p-1)//s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x); x = x*w % p
    assert len(set(out)) == s
    return out

# ---------- exact additive energy E+(G) = sum_v m_v^2 over pair sums ----------
def energy_int(G, p):
    # python ints, ok up to s ~ 4096 with numpy object-free approach:
    arr = np.array(G, dtype=np.uint64)
    a = arr[:, None] + arr[None, :]          # may wrap mod 2^64 for Goldilocks
    if p == GL:
        wrapped = a < arr[:, None]           # overflow detection
        a = a + wrapped.astype(np.uint64) * np.uint64(2**32 - 1)  # +2^64 mod p, may wrap again but 2^32-1 small -> no
        a = np.where(a >= np.uint64(p), a - np.uint64(p), a)
        a = np.where(a >= np.uint64(p), a - np.uint64(p), a)
    else:
        a = a % np.uint64(p)
    vals, cnt = np.unique(a.ravel(), return_counts=True)
    return int((cnt.astype(object)**2).sum())

print("\n=== additive energy E+(mu_s), exact ===")
print("s      field      E+        3s^2-2s(base)   s^4/p      excess=(E-base)/base")
rng = np.random.default_rng(1)
for p, gname, g in [(BB,'BabyBear',gBB), (GL,'Goldilocks',gGL)]:
    for s in [64, 128, 256, 512, 1024, 2048, 4096]:
        G = subgroup(p, g, s)
        E = energy_int(G, p)
        base = 3*s*s - 2*s   # diagonal 2s^2-s + antipodal-zero-sum s^2-s (G symmetric)
        print(f"{s:5d}  {gname:10s} {E:10d}   {base:10d}   {s**4/p:9.3f}   {(E-base)/base:+.5f}")
    # symmetric random control at s=1024
    s = 1024
    half = rng.choice(p//2, size=s//2, replace=False).astype(object)+1
    C = list(half) + [(p - int(x)) % p for x in half]
    print(f"  control (random symmetric set, s={s}, {gname}): E+ = {energy_int(C,p)}  base = {3*s*s-2*s}")
import numpy as np, math, itertools
from collections import Counter

BB = 2**31 - 2**27 + 1
GL = 2**64 - 2**32 + 1

def subgroup(p, g, s):
    w = pow(g, (p-1)//s, p); out, x = [], 1
    for _ in range(s): out.append(x); x = x*w % p
    return out

print("check: trivial-count formula 3s^2-3s")
for s in [64,128,2048]: print(s, 3*s*s-3*s)

# ---------- weight-3 and weight-4 vanishing subset sums, exact ----------
print("\n=== vanishing subset sums, exact (BabyBear & Goldilocks) ===")
for p, name, g in [(BB,'BabyBear',31),(GL,'Goldilocks',7)]:
    for s in [128, 256]:
        G = subgroup(p,g,s); S = set(G)
        w3 = 0
        for i,j in itertools.combinations(range(s),2):
            c = (-(G[i]+G[j])) % p
            if c in S and c != G[i] and c != G[j]: w3 += 1
        w3 //= 3  # each 3-set counted 3 times as (pair, third)? counted once per pair inside -> C(3,2)=3
        # weight-4: count 4-subsets summing to 0; trivial = unions of two antipodal pairs = C(s/2,2)
        cnt = Counter()
        for i,j in itertools.combinations(range(s),2): cnt[(G[i]+G[j])%p] += 1
        tot_ordpairpairs = sum(cnt[v]*cnt[(-v)%p] for v in cnt)   # ordered pairs of pairs, may overlap
        # overlapping pairs share an element: {a,b},{a,c}: a+b+a+c=0
        overlap = 0
        for a in G:
            seen = Counter()
            for b in G:
                if b!=a: seen[(2*a+b)%p]+=1
            for b in G:
                if b!=a:
                    c = (-(2*a+b))%p
                    if c in S and c!=a and c!=b: overlap += 1
        # same-pair case {a,b}={c,d}: a+b=0 pairs: s/2 of them -> contributes s/2 to tot? cnt[0]=s/2; term v=0: cnt[0]^2 includes identical pairs
        w4_total = (tot_ordpairpairs - overlap - (s//2)) // 2      # unordered distinct disjoint pair-pairs... 
        w4_sets  = w4_total // 3                                   # 3 pairings per 4-subset
        trivial4 = (s//2)*(s//2-1)//2
        print(f"{name} s={s}: weight-3 zero-sums={w3} (trivial=0) ; weight-4 zero-subsets={w4_sets} vs trivial C(s/2,2)={trivial4}")

# ---------- 3-subset sum fiber statistics ----------
print("\n=== fiber max of e1 over 3-subsets (anticoncentration, exact) ===")
for p, name, g in [(BB,'BabyBear',31),(GL,'Goldilocks',7)]:
    for s in [128, 256]:
        G = subgroup(p,g,s)
        c = Counter()
        for T in itertools.combinations(G,3): c[sum(T)%p]+=1
        m = max(c.values()); nz = len(c); tot = math.comb(s,3)
        print(f"{name} s={s}: C(s,3)={tot}, distinct sums={nz}, max fiber={m}, mean={tot/p:.2e}")

# ---------- birthday test: t-subset sums of mu_s, J=1 crux ----------
print("\n=== birthday collision test: sums of t-subsets, BabyBear ===")
rng = np.random.default_rng(7)
def birthday(elems, t, N, p):
    arr = np.array(elems, dtype=np.int64); s=len(arr)
    sums = np.empty(N, dtype=np.int64)
    B = 4096
    for off in range(0, N, B):
        b = min(B, N-off)
        idx = np.argsort(rng.random((b, s)), axis=1)[:, :t]
        sums[off:off+b] = np.asarray(arr[idx], dtype=object).sum(axis=1) % p if p==GL else arr[idx].sum(axis=1) % p
    vals, cnt = np.unique(sums, return_counts=True)
    coll = int((cnt*(cnt-1)//2).sum())
    return coll

N = 2_000_000
exp_uniform = N*(N-1)/2/BB
for s,t in [(128,64),(128,32),(256,64),(64,32)]:
    G = subgroup(BB,31,s)
    coll = birthday(G, t, N, BB)
    print(f"mu_{s}, t={t}: collisions={coll}, uniform-prediction={exp_uniform:.0f}, ratio={coll/exp_uniform:.4f}")
# controls
ctrl_rand = [int(x)+1 for x in rng.choice(BB-1, size=128, replace=False)]
print("control random 128-set, t=64:", birthday(ctrl_rand,64,N,BB), f"(uniform pred {exp_uniform:.0f})")
ctrl_ap = list(range(1,129))
print("control AP {1..128}, t=64:", birthday(ctrl_ap,64,N,BB), "(structured; should explode)")
import numpy as np, math

# Normalized energy identity: E+(mu_s) = s^2 + s*T,
# T = #{(u,v) in (G\{-1})^2 : (1+u)/(1+v) in G}
# Trivial families: u=v (s-1 sols) and v=u^{-1} (s-1 sols), overlap u=1 => T_triv = 2s-3
# => E_triv = s^2 + s(2s-3) = 3s^2 - 3s  (matches all earlier exact data)
# Accidental-solution heuristic: (1+u)/(1+v) ~ uniform => E[T_acc] ~ (s-1)^2 * s/(p-1) ~ s^3/p
# => onset s0(p) ~ p^{1/3}, NOT p^{1/4}: multiplicative invariance removes one birthday factor.

def is_prime(n):
    if n < 2: return False
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n % a == 0: return n == a
    d, r = n-1, 0
    while d % 2 == 0: d//=2; r+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x = x*x%n
            if x == n-1: break
        else: return False
    return True

def find_gen(p):
    f = []
    m = p-1; d = 2
    while d*d <= m:
        if m%d==0:
            f.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: f.append(m)
    for g in range(2,200):
        if all(pow(g,(p-1)//q,p)!=1 for q in f): return g
    raise RuntimeError

def subgroup_arr(p,g,s):
    w = pow(g,(p-1)//s,p)
    out = np.empty(s, dtype=np.uint64); x = 1
    for i in range(s): out[i]=x; x = x*w%p
    return out

def T_count(p, G, return_pairs=False):
    s = len(G); pu = np.uint64(p)
    mask_u = G != np.uint64(p-1)          # exclude u = -1
    A  = (G[mask_u] + np.uint64(1)) % pu  # 1+u
    Ainv = np.array([pow(int(a), p-2, p) for a in A], dtype=np.uint64)
    Gs = np.sort(G)
    M = (A[:,None] * Ainv[None,:]) % pu   # (1+u)(1+v)^{-1}, products < 2^64 for p < 2^32
    idx = np.searchsorted(Gs, M)
    idx[idx==s] = 0
    hit = Gs[idx] == M
    T = int(hit.sum())
    if not return_pairs: return T
    Uv = G[mask_u]
    iu, iv = np.nonzero(hit)
    pairs = [(int(Uv[i]), int(Uv[j]), int(M[i,j])) for i,j in zip(iu,iv)]
    return T, pairs

primes = []
for c in [1,3,5,7,9,11,13,15,25,27,45,63,73,127]:
    for k in range(20, 33):
        pcand = c*2**k+1
        if 2**27 < pcand < 2**33 and is_prime(pcand) and (pcand-1) % 4096 == 0:
            primes.append((c,k,pcand))
primes = sorted(set(primes), key=lambda t:t[2])
print("test primes (c*2^k+1):", [(c,k,p) for c,k,p in primes])

print(f"\n{'p':>12} {'s':>5} {'T_acc':>6} {'orbits=T/4':>10} {'lambda=s^3/(4p)':>16}")
results = []
for c,k,p in primes:
    g = find_gen(p)
    for s in [512, 1024, 2048, 4096]:
        if (p-1) % s: continue
        G = subgroup_arr(p,g,s)
        T = T_count(p, G)
        Tacc = T - (2*s-3)
        lam = s**3/(4*p)
        results.append((p,s,Tacc,lam))
        print(f"{p:>12} {s:>5} {Tacc:>6} {Tacc/4:>10.1f} {lam:>16.2f}")
import numpy as np
from itertools import combinations

def find_gen(p, fac):
    for g in range(2,200):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def subgroup(p,g,s):
    w = pow(g,(p-1)//s,p); out=[]; x=1
    for _ in range(s): out.append(x); x=x*w%p
    return out

def vanishing_4sums(p, s, g):
    """projective nondegenerate vanishing 4-sums of mu_s mod p, normalized: 1 + z2 + z3 + z4 = 0"""
    G = subgroup(p,g,s); Gset = set(G)
    w0 = pow(g,(p-1)//s,p)
    dlog = {x:i for i,x in enumerate(G)}
    found = set()
    # normalize zeta1 = 1: find {z2,z3} with 1+z2+z3 = -z4, -z4 in G  => search pairs
    Ga = np.array(G, dtype=np.uint64)
    for i2 in range(s):
        z2 = G[i2]
        if z2 == p-1: continue           # 1 + (-1) degenerate
        rem = (p - (1+z2)%p) % p         # need z3+z4 = rem, z3,z4 in G, z3 != -z4
        # z3 + z4 = rem: z4 = rem - z3
        z4s = (np.uint64(rem) + np.uint64(p) - Ga) % np.uint64(p)
        for i3 in range(s):
            z3 = G[i3]; z4 = int(z4s[i3])
            if z4 in Gset and z3 != (p - z4) % p and z2 != (p - 1) and 1 != (p - z2)%p:
                quad = [1, z2, z3, z4]
                if any((a + b) % p == 0 for a,b in combinations(quad,2)): continue  # degenerate
                # canonical form: up to scaling by mu_s and permutation
                best = None
                for z in quad:
                    zi = pow(z, p-2, p)
                    scaled = tuple(sorted((x*zi) % p for x in quad))
                    if best is None or scaled < best: best = scaled
                found.add(best)
    return G, dlog, sorted(found)

# BabyBear s=4096
p = 2013265921; fac=[2,3,5]
g = find_gen(p,fac)
G, dlog, quads = vanishing_4sums(p, 4096, g)
print(f"BabyBear s=4096: projective vanishing 4-sums V4 = {len(quads)}  (prediction from T_acc/24 = 3)")
for q in quads:
    exps = sorted(dlog[x] for x in q)
    d = [exps[i+1]-exps[i] for i in range(3)]
    from math import gcd
    gg = 0
    for e in exps: gg = gcd(gg, e)
    print("  exps of g0:", exps, " diffs:", d, " gcd(exps):", gg, " sum check:", sum(q)%p)

# the early-bird prime 27*2^26+1 at s=1024
p2 = 1811939329; fac2=[2,3]
g2 = find_gen(p2,fac2)
G2, dlog2, quads2 = vanishing_4sums(p2, 1024, g2)
print(f"\n27*2^26+1, s=1024: V4 = {len(quads2)} (lambda = {1024**3/(24*p2):.3f} -> big fluctuation or structure?)")
for q in quads2:
    exps = sorted(dlog2[x] for x in q)
    from math import gcd
    gg=0
    for e in exps: gg = gcd(gg,e)
    print("  exps of g0:", exps, " gcd:", gg, " orders:", [1024//gcd(1024,e) if e>0 else 1 for e in exps])
import numpy as np, itertools, math

def find_gen(p, fac):
    for g in range(2,200):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def V6(p, s, g):
    """count projective nondegenerate (antipodal-free, no vanishing 3-subsum) vanishing 6-sums of mu_s mod p"""
    g0 = pow(g,(p-1)//s,p)
    m = s//2
    H = np.array([pow(g0,i,p) for i in range(m)], dtype=np.uint64)   # half-system: mu_s = {+-H}
    combos = np.array(list(itertools.combinations(range(m),3)), dtype=np.int32)  # C(m,3) x 3
    Vals = H[combos]                                                  # C x 3 uint64
    pu = np.uint64(p)
    signs = np.array(list(itertools.product([1,-1],repeat=3)), dtype=np.int64)   # 8 x 3
    allsums, allcid, allsid = [], [], []
    for si, e in enumerate(signs):
        term = np.zeros(len(combos), dtype=np.uint64)
        for j in range(3):
            v = Vals[:,j] if e[j]==1 else (pu - Vals[:,j]) % pu
            term = (term + v) % pu
        allsums.append(term); allcid.append(np.arange(len(combos),dtype=np.int64)); allsid.append(np.full(len(combos), si, dtype=np.int8))
    S = np.concatenate(allsums); CID = np.concatenate(allcid); SID = np.concatenate(allsid)
    assert int((S==0).sum()) == 0, "vanishing 3-sum exists -- handle reducibles"
    order = np.argsort(S, kind='stable')
    S, CID, SID = S[order], CID[order], SID[order]
    # match S[i] with p - S[i]
    target = (pu - S) % pu
    lo = np.searchsorted(S, target, side='left'); hi = np.searchsorted(S, target, side='right')
    sets_found = set()
    idx_all = np.nonzero(hi > lo)[0]
    for i in idx_all:
        for j in range(lo[i], hi[i]):
            if j <= i: continue                       # unordered
            if CID[i] == CID[j]: continue             # self-flip
            a, b = combos[CID[i]], combos[CID[j]]
            if len(set(a.tolist()) | set(b.tolist())) != 6: continue   # disjoint bases
            ea, eb = signs[SID[i]], signs[SID[j]]
            elems = []
            for t in range(3):
                elems.append(int(H[a[t]]) if ea[t]==1 else (p-int(H[a[t]]))%p)
                elems.append(int(H[b[t]]) if eb[t]==1 else (p-int(H[b[t]]))%p)
            if len(set(elems)) != 6: continue
            assert sum(elems) % p == 0
            best = None
            for z in elems:
                zi = pow(z, p-2, p)
                t2 = tuple(sorted(x*zi % p for x in elems))
                if best is None or t2 < best: best = t2
            sets_found.add(best)
    return len(sets_found)

for p, fac, name in [(2013265921,[2,3,5],'BabyBear'), (167772161,[2,3,5],'5*2^25+1'), (2130706433,[2,127],'KoalaBear')]:
    g = find_gen(p,fac)
    for s in [128, 256, 512]:
        lam = s**5/(720*p)
        v6 = V6(p,s,g)
        print(f"{name:>10} s={s:>4}: V6 = {v6:>4}   lambda6 = s^5/(720p) = {lam:9.3f}")
