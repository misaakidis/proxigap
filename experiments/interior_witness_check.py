import itertools, collections
u=16; half=8
def vec(exps):
    v=[0]*half
    for e in exps:
        e%=u
        if e<half: v[e]+=1
        else: v[e-half]-=1
    return tuple(v)
def sig(A,r):
    tot=[0]*half
    for T in itertools.combinations(A,r):
        w=vec([sum(T)])
        for i in range(half): tot[i]+=w[i]
    return tuple(tot)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,b):
    out=[0]*(2*half-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b): out[i+j]+=ai*bj
    for d in range(2*half-2,half-1,-1):
        out[d-half]-=out[d]; out[d]=0
    return tuple(out[:half])
subs=list(itertools.combinations(range(u),6))
Z=tuple([0]*half)
# lifts = unions of 3 antipodal pairs
lifts=set()
for Q in itertools.combinations(range(half),3):
    lifts.add(tuple(sorted([q for j in Q for q in (j,j+half)])))
print("6-subsets:",len(subs)," lifts:",len(lifts))
s1={A:sig(A,1) for A in subs}; s4={A:sig(A,4) for A in subs}; s5={A:sig(A,5) for A in subs}
print("all lifts have sigma_1 = 0:", all(s1[A]==Z for A in lifts))
print("all lifts have sigma_5 = 0:", all(s5[A]==Z for A in lifts))
# support {2,6}: conditions  sigma_4(A) = t   and   sigma_5(A) + t*sigma_1(A) = 0
cnt=collections.Counter(s4[A] for A in lifts)
print("max #lifts sharing a sigma_4 value (char 0):", max(cnt.values()))
best=max(cnt,key=lambda t:cnt[t]); t=best
full=[A for A in subs if s4[A]==t and add(s5[A], mul(t,s1[A]))==Z]
print("CHAR-0 count for that t over ALL 8008 subsets (both conditions):", len(full))
print("  of which lifts:", sum(1 for A in full if A in lifts))

print()
print("WITNESS for reconciliation (support {2,6}, i.e. c_2 and c_6 nonzero, all other c_m = 0):")
print("  the 6 subsets A (exponents in mu_16):")
for A in sorted(full): print("   ",A)
print("  sigma_4(A) = t, as a vector in Z[x]/(x^8+1):", t)
for p in (769,2081):
    w=None
    for g in range(2,p):
        c=pow(g,(p-1)//16,p)
        if pow(c,8,p)!=1 and pow(c,16,p)==1: w=c; break
    red=lambda v: sum(vi*pow(w,i,p) for i,vi in enumerate(v))%p
    tp=red(t)
    print(f"  p={p}: primitive 16th root w={w}, t={tp}, so take c_2=1, c_6={(-tp)%p}  (ratio c_6/c_2 = {(-tp)%p})")
    # sanity: recount mod p over all subsets
    import itertools as it
    cnt=0
    for A in subs:
        if red(s4[A])==tp and (red(s5[A])+tp*red(s1[A]))%p==0: cnt+=1
    print(f"     recount mod p over all 8008 subsets with BOTH conditions: {cnt}")
