# Norm rigidity of the minor D013 = det[[1,1,1],[e1_i],[e3_i]] for three triples in mu_n (n = 2^k).
# Claim: reduced mod Phi_n, coefficient vector a has |a_k| <= 6 and l1 <= 18, so sum a^2 <= 108 and N(D) <= 108^(n/4).
import random, itertools, sys
n=int(sys.argv[1]); h=n//2
def red(mons):  # mons: list of (exp, sign) -> reduced coefficient vector mod x^h+1
    a=[0]*h
    for e,s in mons:
        e%=n
        if e>=h: a[e-h]-=s
        else: a[e]+=s
    return a
def D013(T):
    mons=[]
    for (i,j,s) in [(1,2,1),(2,0,1),(0,1,1),(2,1,-1),(0,2,-1),(1,0,-1)]:
        # term s * e1(T_i) * e3(T_j)
        b=sum(T[j])
        for x in T[i]: mons.append((x+b,s))
    return red(mons)
worst=(0,0,0); trials=0
it = itertools.combinations(range(n),3)
trip=list(it)
for _ in range(int(sys.argv[2])):
    while True:
        T=random.sample(trip,3)
        if len(set(T[0])|set(T[1])|set(T[2]))==9: break
    a=D013(T); s2=sum(x*x for x in a); l1=sum(abs(x) for x in a); mx=max(abs(x) for x in a)
    worst=max(worst,(s2,l1,mx))
print(n,"max (sum a^2, l1, max|a|):",worst)
