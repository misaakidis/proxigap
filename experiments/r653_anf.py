# THE ANF FRAME: operator dictionary + invariants of the collision census.
from itertools import combinations
from collections import Counter
H=32; K=5
def rot(a,k):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def mul(a,b):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=rot(b,i)
    return o
def sig3(a):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=1<<((3*i)%H)
    return o
def digits(f):
    # ANF coefficients: a_k = #{s in supp: k subseteq s} mod 2
    return [sum(1 for s in range(H) if (f>>s)&1 and (s&k)==k)%2 for k in range(H)]
def undig(a):
    # inverse (self-inverse transform over F2: Mobius = zeta here)
    f=0
    for s in range(H):
        if sum(a[k] for k in range(H) if (k&s)==s)%2: f|=1<<s
    return f
# (1) self-inverse sanity + rule dictionary
import random
random.seed(1)
for _ in range(200):
    f=random.getrandbits(H)
    assert undig(digits(f))==f
# trinomial parity: tri(j, m) = [w^m] (1+w+w^2)^j mod 2
tri=[[0]*(2*H) for _ in range(H)]
tw=1
tau=0b111
for j in range(H):
    d=digits(tw)
    for m in range(H): tri[j][m]=d[m] if False else 0
    tw=mul(tw,tau) if j>=0 else tw
# recompute cleanly: tau^j as ring element, then its w-digits
tw=1
TAU=[]
for j in range(H):
    TAU.append(digits(tw))
    tw=mul(tw,tau)
# transfer law: digit_k(sig3 f) = sum_j a_j * digit_{k-j}(tau^j)  -- but careful: w^j tau^j:
# digit_k(w^j tau^j) = digit over the PRODUCT; w^j has digits = [m superset j]... simplest:
# verify digit-matrix directly: T[j][k] = digit_k(sig3(w-basis_j)) where basis_j = element with
# w-digits = delta_j, i.e. the ring element w^j:
wj=1
T=[]
w=0b11
for j in range(H):
    T.append(digits(sig3(wj)))
    wj=mul(wj,w)
ok=True
for _ in range(300):
    f=random.getrandbits(H)
    a=digits(f)
    pred=[sum(a[j]&T[j][k] for j in range(H))%2 for k in range(H)]
    if pred!=digits(sig3(f)): ok=False
print("(1) sigma3 digit-transfer matrix (w^j -> w^j tau^j, trinomial triangle):",ok)
# confirm T[j] = digits of w^j tau^j and its support = j + supp(tau^j-trinomial parities)
wj=1; tw=1; ok2=True
for j in range(H):
    if digits(mul(wj,tw))!=T[j]: ok2=False
    wj=mul(wj,w); tw=mul(tw,tau)
print("    T[j] = digits(w^j tau^j):",ok2)

# (2) ANF invariants over the j=3 census at h=32
def adeg(f):
    d=digits(f)
    return max((bin(k).count('1') for k in range(H) if d[k]),default=-1)
def walsh_profile(f,eps=None):
    # +-1 indicator Walsh over the 5-bit domain? Our domain is Z/32 not (Z/2)^5 for characters;
    # use the ANF-degree + digit-weight profile instead (the deep-side invariants):
    d=digits(f)
    return tuple(sorted(Counter(bin(k).count('1') for k in range(H) if d[k]).items()))
coll=[]
for line in open('/tmp/claude-1000/-home-marios-source-proxigap/099d2a10-05f8-4ae0-8aec-794473b181da/scratchpad/census_hits.txt'):
    hh,f,e=line.split()
    if int(hh)==32 and int(e,16)==0 and bin(int(f,16)).count('1')>=3: coll.append(int(f,16))
degs=Counter(adeg(f) for f in coll)
rand_degs=Counter(adeg(random.getrandbits(H)) for _ in range(2000))
print("(2) algebraic degree of collision indicators:",dict(sorted(degs.items())))
print("    random supports:                        ",dict(sorted(rand_degs.items())))
# ANF digit-weight profiles of the sporadic eigensets vs combs:
full=(1<<16)-1
def fold(f):
    am=bm=0
    for s in range(H):
        if (f>>s)&1:
            if s%2==0: am|=1<<(s//2)
            else: bm|=1<<((s-1)//2)
    return am,bm
bp=[f for f in coll if fold(f)[0] not in (0,full) and fold(f)[1] not in (0,full)]
os_=[f for f in coll if f not in bp]
print("    both-proper degrees:",dict(sorted(Counter(adeg(f) for f in bp).items())),
      " one-sided:",dict(sorted(Counter(adeg(f) for f in os_).items())))
