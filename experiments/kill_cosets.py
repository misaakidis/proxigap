import numpy as np, math
m=128;u=256
ks=np.array([k for k in range(1,u,2)])            # 128 primitive 256th roots
def profile_matrix(positions):
    return np.exp(2j*np.pi*np.outer(ks,positions)/u)  # (128, npos)
# all sign patterns for 16 positions, as (65536,16)
n=16
bits=np.arange(1<<n,dtype=np.uint32)
E=np.zeros((1<<n,n),dtype=np.float64)
for h in range(n): E[:,h]=1-2*((bits>>h)&1).astype(np.int64)
print("2-coset supports 16Z u (a+16Z), affine representatives a in {1,2,4,8}: exhaustive 4 x 65536")
best_overall=(1e18,None,None)
for a in (1,2,4,8):
    pos=np.array([16*h for h in range(8)]+[a+16*h for h in range(8)])
    M=profile_matrix(pos)                          # (128,16)
    # x-profiles for all sign patterns: |M @ e|^2, in chunks
    mins=1e18; argm=None
    for lo in range(0,1<<n,8192):
        chunk=E[lo:lo+8192]                        # (c,16)
        F=chunk@M.T                                # (c,128) complex
        X=(F.real**2+F.imag**2)                    # (c,128)
        V=X.var(axis=1)                            # Delta = variance exactly
        i=int(V.argmin())
        if V[i]<mins: mins=float(V[i]); argm=lo+i
    Dmin=round(mins)
    print(f"  a={a}:  min Delta = {Dmin}   (pattern id {argm})")
    if mins<best_overall[0]: best_overall=(mins,a,argm)
mins,a,argm=best_overall
print(f"\nbest 2-coset: Delta = {round(mins)} at a={a}")
eps=[1-2*((argm>>h)&1) for h in range(16)]
print(f"  signs (coset0 then coset a): {eps[:8]} | {eps[8:]}")

# ---- 4-coset family: 4 cosets of 32Z with offsets (0,a,b,c), signs 2^16, sampled offsets ----
import random
random.seed(3)
print("\n4-coset supports (0,a,b,c)+32Z: sampled offset triples, exhaustive signs each")
seen=set(); results=[]
n4=16
tried=0
for a in range(1,32):
    for b in range(a+1,32):
        for c in range(b+1,32):
            # affine reduction: scale by odd units mod 32, translate: canonical form
            reps=[]
            for s in range(1,32,2):
                t0=tuple(sorted(((0*s)%32,(a*s)%32,(b*s)%32,(c*s)%32)))
                base=t0[0]
                t1=tuple(sorted(((x-base)%32) for x in t0))
                reps.append(t1)
            canon=min(reps)
            if canon in seen: continue
            seen.add(canon); tried+=1
results_list=sorted(seen)
print(f"  affine-inequivalent offset triples: {len(results_list)}")
best4=(1e18,None,None)
for canon in results_list:
    o=list(canon)
    pos=np.array([o[i]+32*h for i in range(4) for h in range(4)])
    M=profile_matrix(pos)
    mins=1e18; argm=None
    for lo in range(0,1<<n4,16384):
        chunk=E[lo:lo+16384]
        F=chunk@M.T
        X=(F.real**2+F.imag**2)
        V=X.var(axis=1)
        i=int(V.argmin())
        if V[i]<mins: mins=float(V[i]); argm=lo+i
    if mins<best4[0]: best4=(mins,canon,argm)
mins4,canon4,arg4=best4
print(f"  best 4-coset: Delta = {round(mins4)} at offsets {canon4}")
print(f"\nOVERALL structured minimum: {round(min(best_overall[0],mins4))}   vs gate 19, annealer 40, subgroup 32")
