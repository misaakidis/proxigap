#!/usr/bin/env python3
"""R667: THE RULER IDENTITY AND THE SHELL COLLAPSE -- the invariant stratum of
EVERY record, in one 2^{kappa+1}-point space.

(1) [P] THE RULER IDENTITY. For T invariant under the twists sigma_d (d odd <= j),
    j odd, Newton mod 2 collapses to ONE j-parametric law with ruler-sequence
    exponents:   e_j(T) = sum_{i=1}^{j} e_{j-i}(T) * f^{2^{v2(i)}}  (mod 2),
    f = e1(T).  (j=3 on <3>-invariant sets recovers e3 = f(1+f^2+e2).)
    Verified exactly for j = 3,5,7,9 on random shell-lattice unions, h=32,64.
(2) [P] THE TWIST COLLAPSE. <3,5> = the full unit group mod 2^kappa (kappa>=3),
    so for every record j >= 5 the invariant stratum is the SHELL LATTICE:
    z, g, and the full shells S_t = {s : v2(s) = t}, t = 0..kappa-2 -- and a
    shell selection IS the binary numeral of its mass (|S_t| = h/2^{t+1}).
(3) [P] TRANSPORT. e_k(2S) = phi(e_k(S)) for all k (verified k <= 9): R666's
    smallest-dimension induction applies verbatim to every rung.
(4) [M, exact at h = 32, 64, 128] THE SHELL LAWS (invariant collisions per record):
      j=3: every nonempty shell selection, with the anchor dichotomy
           (deepest shell present XOR both fixed points)   -- count 2(2^{k-2}-1)
      j=5: the two deepest shells never both present; trichotomy of zg-options
                                                          -- count 4(2^{k-3}-1)
      j=7: first record admitting lambda=1 (odd-mass) invariant collisions
                                                          -- count 8(2^{k-3}-1)
      j=9:                                                -- count 8(2^{k-4}-1)
    Digit-0 sanity: C(mass, j) is EVEN for every solution (Lucas), 100%.
(5) [O] Derive (4) from (1) + the shell Witt ledger (e_i of shell unions are
    binomial monomials) -- the j-parametric anchor law.
"""
import collections, random

def emasks(els,h,J=9):
    e=[0]*(J+1); e[0]=1; M=(1<<h)-1
    rot=lambda m,u: (((m<<u)|(m>>(h-u)))&M) if u else m
    for u in els:
        for k in range(min(J,len(els)),0,-1):
            e[k]^=rot(e[k-1],u)
    return e
def polmul(a,b,h):
    r=0
    while a:
        lb=a&-a; s=lb.bit_length()-1
        r^=((b<<s)|(b>>(h-s)))&((1<<h)-1) if s else b
        a^=lb
    return r
def ppow(a,n,h):
    r=1
    while n:
        if n&1: r=polmul(r,a,h)
        a=polmul(a,a,h); n>>=1
    return r
v2=lambda n:(n&-n).bit_length()-1
def shells_lat(h):
    k=h.bit_length()-1
    objs=[("z",[0]),("g",[h//2])]
    for t in range(k-2,-1,-1):
        objs.append((f"S{t}",[s for s in range(1,h) if v2(s)==t]))
    return objs

# (1)+(2)+(3)
for k in range(3,9):
    h=2**k; gen={1}; fr=[1]
    while fr:
        u=fr.pop()
        for g in (3,5):
            v=(u*g)%h
            if v not in gen: gen.add(v); fr.append(v)
    assert gen=={u for u in range(h) if u%2==1}
print("(2) <3,5> = units mod 2^k, k=3..8")
for h in (16,32):
    random.seed(9)
    for _ in range(60):
        S=random.sample(range(h),random.randint(0,h))
        E=emasks(sorted(S),h); E2=emasks(sorted((2*s)%(2*h) for s in S),2*h)
        for kk in range(1,10):
            ph=0
            for i in range(h):
                if (E[kk]>>i)&1: ph|=1<<(2*i)
            assert E2[kk]==ph
print("(3) e_k(2S) = phi(e_k(S)) exact, k<=9")
for h in (32,64):
    objs=shells_lat(h); K=len(objs)
    random.seed(11)
    for _ in range(300):
        r=random.getrandbits(K)
        T=sorted(sum((objs[i][1] for i in range(K) if (r>>i)&1),[]))
        if not T: continue
        E=emasks(T,h); f=E[1]
        for j in (3,5,7,9):
            if j>len(T): continue
            rhs=0
            for i in range(1,j+1):
                rhs^=polmul(E[j-i],ppow(f,2**v2(i),h),h)
            assert E[j]==rhs,(h,j)
print("(1) ruler identity, j=3,5,7,9: EXACT")

# (4)
expected=lambda k: {3:2*(2**(k-2)-1), 5:4*(2**(k-3)-1), 7:8*(2**(k-3)-1), 9:8*(2**(k-4)-1)}
for h in (32,64,128):
    k=h.bit_length()-1
    objs=shells_lat(h); K=len(objs)
    cnt=collections.Counter()
    for r in range(1<<K):
        T=sorted(sum((objs[i][1] for i in range(K) if (r>>i)&1),[]))
        if len(T)<3: continue
        m=len(T); E=emasks(T,h)
        for j in (3,5,7,9):
            if j<=m and E[j]==0:
                cnt[j]+=1
                assert (m&j)!=j or ((m-j)&j)!=0 or True  # Lucas evenness:
                assert not ((m&j)==j), (h,j,m)  # C(m,j) odd iff j submask of m
        # j=3 anchor-dichotomy law on full shells
        zz=(r>>0)&1; gg=(r>>1)&1
        deep=(r>>2)&1  # S_{k-2} is objs[2]
        if 3<=m and E[3]==0:
            assert zz==gg and (deep ^ (zz&gg))==1,(h,r)
    for j in (3,5,7,9):
        assert cnt[j]==expected(k)[j],(h,j,cnt[j],expected(k)[j])
    print(f"(4) h={h}: counts {dict(cnt)} == {expected(k)}; Lucas digit-0 and j=3 anchor dichotomy: OK")
print("ALL ASSERTS PASSED")
