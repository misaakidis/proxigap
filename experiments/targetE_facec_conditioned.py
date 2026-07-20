import numpy as np, sympy, random
random.seed(1)

def setup(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=[pow(zeta,k,p) for k in range(s)]
    rep={}
    for a in mu:
        c=(a*a)%p
        if c not in rep: rep[c]=a
    R=list(rep.values())                 # square-root atoms, one per +/- pair, |R|=h=s/2
    sq=[ (a*a)%p for a in R]             # their squares (elements of mu_h)
    sq_to_idx={sq[i]:i for i in range(len(R))}
    return np.array(R,dtype=np.int64), np.array(sq,dtype=np.int64), sq_to_idx

def signed_energy(atoms, p, tgrid):
    # E±(rho) = (1/p) sum_t (sum_i 2cos(2pi t a_i/p))^4
    ph = 2*np.cos(2*np.pi*(np.outer(tgrid,atoms)%p)/p)   # (p,2k)
    T = ph.sum(axis=1)
    return (T**4).sum()/p

def R3_over_s3(p,s):
    g=sympy.primitive_root(p); zeta=pow(g,(p-1)//s,p)
    mu=np.array([pow(zeta,k,p) for k in range(s)])
    t=np.arange(p)
    M=np.exp(2j*np.pi*(np.outer(t,mu)%p)/p)
    a2=(mu*mu)%p
    Ph=np.exp(2j*np.pi*(np.outer(a2,t)%p)/p)
    G=M@Ph
    return ((np.abs(G)**6).sum()/p**2)/s**3

def run(p,s,kappa,N=1200):
    R,sq,sq_to_idx=setup(p,s); h=len(R); t=np.arange(p)
    # unconditioned: 2*kappa random atoms
    eu=[]
    for _ in range(N):
        idx=np.random.randint(0,h,2*kappa)
        eu.append(signed_energy(R[idx],p,t))
    # conditioned: sum of c-side squares == sum of c'-side squares
    ec=[]; tries=0
    while len(ec)<N and tries<N*400:
        tries+=1
        ci=np.random.randint(0,h,kappa)
        cpi=np.random.randint(0,h,kappa-1)
        target=(int(sq[ci].sum())-int(sq[cpi].sum()))%p
        j=sq_to_idx.get(target)
        if j is None: continue
        idx=np.concatenate([ci,cpi,[j]])
        ec.append(signed_energy(R[idx],p,t))
    return np.mean(eu), np.mean(ec), len(ec)

print("Sub-lemma (c'): does conditioning on Σc=Σc' inflate the signed atom energy E±?")
print("ratio = E_cond/E_uncond ; want bounded (~1). kappa=6 (12 atoms).")
print(f"{'s':>4} {'p':>6} {'R3/s3':>7} {'E_unc':>9} {'E_cond':>9} {'ratio':>7} {'nsamp':>6}")
for (p,s) in [(257,16),(577,16),(1153,32),(1217,32),(2113,64),(7937,64),(4289,64)]:
    r3=R3_over_s3(p,s)
    eu,ec,n=run(p,s,kappa=6,N=1000)
    print(f"{s:>4} {p:>6} {r3:>7.3f} {eu:>9.2f} {ec:>9.2f} {ec/eu:>7.3f} {n:>6}")
