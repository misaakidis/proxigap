"""R82 (M1) -- constructing the polynomial-threshold forcing argument on the place-2 side,
via the wreath-FFT / Cooley-Tukey chain recursion on Z/2^v.

SETUP.  Over F_2, X^h + 1 = (X+1)^h (h = n/2), so R = F_2[X]/(X^h+1) is a chain ring with
valuation ord = ord_{(X+1)}.  The place-2 content of sepRes is a*phi(n) + ord(c_fold mod 2)
(R69/R75).  The window note's difference-descent forces, rung by rung, Phi_{n/2^r} | f_D,
accumulating ord -- but prices ONE archimedean budget against ceil(w_r/2) forced zeros per
rung, giving a per-rung threshold ~ 2/gamma (LINEAR in 1/gamma).  R79 says the TRUE threshold
is polynomial in 1/gamma.

THE CONSTRUCTION.  Replace the archimedean per-rung estimate with a MOD-2 forcing:
  - the fold map j -> 2j on Z/n descends the syndrome (S_{2j'}(f) = 2 S_{j'}(f_bar), R75),
    which is the Cooley-Tukey even-branch recursion;
  - at each level the band-vanishing mod p CERTIFIES a mod-2 structural fact (ord increment),
    and we PRICE the p-threshold at which that certification fires.

THE MEASUREMENT.  For each level r, the least p at which the level-r forcing fires on ALL
band-killers, as a function of 1/gamma -- to see whether the BINDING level's threshold is
polynomial in 1/gamma (win) or sits at the top level ~2/gamma (lose, = the window note).

Exact F_2 / integer arithmetic.
"""
import itertools, collections, math
from fractions import Fraction

def is_prime(x):
    if x<2: return False
    if x%2==0: return x==2
    d=3
    while d*d<=x:
        if x%d==0: return False
        d+=2
    return True

def proot(n,p):
    for g in range(2,p):
        if pow(g,n,p)==1 and pow(g,n//2,p)!=1: return g
    return None

def ordx_level(gmod2, h):
    """ord_{(X+1)} of g in F_2[X]/(X^h+1), AND the level profile: the largest s with
    (X+1)^{2^s} | g, i.e. (X^{2^s}+1) | g.  Returns (ord, [s: 2^s-periodic?])."""
    v=[x&1 for x in gmod2]
    o=0
    while o<h and not (sum(v)&1):
        d=len(v)-1
        while d>=0 and v[d]==0: d-=1
        if d<0: return h,None
        w=[0]*h; c=0
        for i in range(d,0,-1):
            c=(c+v[i])&1; w[i-1]=c
        v=w; o+=1
    return o,None

def fold_diff(c,n):
    h=n//2
    return [c[y]+c[y+h] for y in range(h)]

def killers(n,q,t,p):
    """all same-fibre differences c = 1_A - 1_B (band-vanishing mod p)."""
    h=n//2; g=proot(n,p)
    pw=[[pow(g,(r*i)%n,p) for i in range(n)] for r in range(1,q+1)]
    fib=collections.defaultdict(list)
    for M in itertools.combinations(range(n),t):
        fib[tuple(sum(pw[r][i] for i in M)%p for r in range(q))].append(M)
    out=[]
    for mem in fib.values():
        if len(mem)<2: continue
        for A,B in itertools.combinations(mem,2):
            c=[0]*n
            for a in A: c[a]+=1
            for b in B: c[b]-=1
            out.append(c)
    return out

def level_ord(c,n):
    """The (X+1)-adic valuation of c_fold mod 2 -- the accumulated forced level."""
    h=n//2
    o,_=ordx_level([x&1 for x in fold_diff(c,n)],h)
    return o

# --- the wreath/chain recursion: descend the DIFFERENCE and record per-level forcing ---

def chain_forcing_profile(n,q,t,p):
    """For band-killers, the distribution of ord (the accumulated place-2 forcing), and the
    fraction reaching each level 2^s.  The 'binding' quantity is the level the WORST killer
    reaches -- if that is forced high at polynomial p, the construction wins."""
    ks=killers(n,q,t,p)
    if not ks: return None
    h=n//2
    ords=[level_ord(c,n) for c in ks]
    return len(ks), min(ords), sum(ords)/len(ords), max(ords), h

if __name__=='__main__':
    print("=== PER-LEVEL FORCING: min ord over ALL killers vs p (the BINDING quantity) ===",flush=True)
    print("  the construction wins iff min-ord -> phi(n) at a p POLYNOMIAL in 1/gamma;",flush=True)
    print("  it reduces to the window note iff that needs p exponential in 1/gamma.",flush=True)
    print("  n   q  t  1/gamma   p      log2p  #kill  min_ord  mean_ord  phi(n)",flush=True)
    for (n,q,t) in [(16,1,4),(16,2,4),(16,3,4),(32,1,2),(32,2,4),(32,3,4)]:
        ig=Fraction(n,q)
        p=n+1; shown=0
        while p< 40000 and shown<4:
            if is_prime(p) and (p-1)%n==0 and proot(n,p):
                r=chain_forcing_profile(n,q,t,p)
                if r:
                    k,mn,mean,mx,h=r
                    print("  %2d  %d  %d  %5s   %5d  %5.2f  %5d   %5d    %6.2f    %d"
                          %(n,q,t,str(ig),p,math.log2(p),k,mn,mean,h),flush=True)
                    shown+=1
            p+=1
        print(flush=True)
