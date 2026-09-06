r"""NS1001 §17 — the ultrametric localization of 2-adic block profiles and the quarter/half rotation rules (runtime ~5 s).
For x, x' in mu_n with s = v_2(r(x,x')) (x' = x*zeta^r), and any set B not containing x, x':
   P_B(x) - P_B(x') = sum_{b in B ∩ T_x} (2^{v(x,b)} - 2^s) - sum_{b in B ∩ T_x'} (2^{v(x',b)} - 2^s),
where P_B(x) = sum_{b in B} 2^{v_2(r(x,b))} and T_y = y * mu_{n / 2^{s+1}} is the sibling subtree of y at depth s (isosceles rule).
Consequences checked: (i) for x' = i x (s = m-2): P_B(x) - P_B(ix) = 2^{m-2} ([-x in B] - [-ix in B]);
(ii) for a coset partition (blocks = cosets of mu_M) and x, x' in one coset, every other coset has zero profile difference.
Exhaustive at n = 64 over all pairs (x, x') and random sets B; coset check at n = 64, M = 8.
"""
import random, itertools
random.seed(5)
n=64; m=6
def v2(r):
    r%=n
    if r==0: return m
    c=0
    while r%2==0: r//=2; c+=1
    return c
def P(B,x): return sum(2**v2(b-x) for b in B if b!=x)
for x in range(n):
    for xp in range(n):
        if xp==x: continue
        s=v2(xp-x)
        Tx={(x+j*2**(s+1))%n for j in range(n//2**(s+1))}; Txp={(xp+j*2**(s+1))%n for j in range(n//2**(s+1))}
        assert x in Tx and xp in Txp and not (Tx&Txp)
        for _ in range(3):
            B=set(random.sample([b for b in range(n) if b not in (x,xp)],random.randint(1,30)))
            lhs=P(B,x)-P(B,xp)
            rhs=sum(2**v2(b-x)-2**s for b in B&Tx)-sum(2**v2(b-xp)-2**s for b in B&Txp)
            assert lhs==rhs, (x,xp,s)
        if (xp-x)%n==n//4:   # x' = i x
            for _ in range(3):
                B=set(random.sample([b for b in range(n) if b not in (x,xp)],20))
                assert P(B,x)-P(B,xp)==2**(m-2)*(((x+n//2)%n in B)-((xp+n//2)%n in B))
print("ultrametric localization holds for all pairs at n = 64; quarter-rotation rule holds")
M=8; cos=[{(r+j*(n//M))%n for j in range(M)} for r in range(n//M)]
for C in cos:
    for x,xp in itertools.combinations(sorted(C),2):
        for D in cos:
            if D is C: continue
            assert P(D,x)==P(D,xp)
print("coset partition: every other coset has zero profile difference for x, x' in one coset (n = 64, M = 8)")
