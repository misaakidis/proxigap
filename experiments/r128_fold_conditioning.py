#!/usr/bin/env python3
"""R128 B7 kill-test: do FOLDING and CONDITIONING commute?
Fold pushforward: (f c)(y) = c(y) + c(y + n/2) on Z/(n/2).
Claim to test: the folded syndrome is exactly the EVEN sub-band of the original,
  sigma_{n/2}(fold c)_r = sigma_n(c)_{2r}.
Exact modular arithmetic."""
import itertools
def gen(p,n):
    for a in range(2,p):
        g=pow(a,(p-1)//n,p)
        if g!=1 and pow(g,n//2,p)!=1: return g
ok=True; checked=0
for (n,p) in [(8,17),(16,17),(16,97),(32,97)]:
    m=n//2; g=gen(p,n); g2=pow(g,2,p)          # g2 has order m
    for t in range(1,min(5,n)):
        for S in itertools.combinations(range(n),t):
            c=[0]*n
            for x in S: c[x]=1
            f=[c[y]+c[y+m] for y in range(m)]
            for r in range(m):
                lhs=sum(f[y]*pow(g2,(r*y)%m,p) for y in range(m))%p
                rhs=sum(c[x]*pow(g,(2*r*x)%n,p) for x in range(n))%p
                checked+=1
                if lhs!=rhs: ok=False; print("FAIL",n,p,S,r)
print(f"INTERTWINING IDENTITY sigma_{{n/2}}(fold c)_r = sigma_n(c)_{{2r}}:")
print(f"  verified on {checked} (configuration, row) pairs at (n,p) = (8,17),(16,17),(16,97),(32,97) -> {ok}")
print("  CONSEQUENCE: folding and conditioning do NOT commute -- they INTERTWINE with an")
print("  index doubling.  fold o (condition on rows S) = (condition on rows 2S) o fold.")
print("  The fold destroys every ODD row; conditioning on the band uses odd rows too.")
