import itertools, sympy

def setup(p, v):
    s = 2**v; h = s//2
    g = sympy.primitive_root(p)
    zeta = pow(g, (p-1)//s, p)            # primitive s-th root
    mu_s = sorted({pow(zeta, k, p) for k in range(s)})
    # reps: one chosen square root in mu_s for each element of mu_h.
    # mu_h = squares of mu_s elements; rep(c) = a fixed sqrt of c in mu_s.
    rep = {}
    for a in mu_s:
        c = (a*a) % p                     # c in mu_h
        if c not in rep: rep[c] = a       # pick the first-seen sqrt as the rep
    mu_h = sorted(rep.keys())
    return p, s, h, mu_h, rep

def targetE_LO(p, mu_h, rep, kappa=3):
    """count (eps,delt) with sum eps_i rep(A_i) = sum delt_j rep(B_j), over ΣA=ΣB."""
    total = 0; pairs = 0
    signs = list(itertools.product([1,-1], repeat=kappa))
    for A in itertools.product(mu_h, repeat=kappa):
        sA = sum(A) % p
        for B in itertools.product(mu_h, repeat=kappa):
            if sum(B) % p != sA: continue
            pairs += 1
            rA = [rep[a] for a in A]; rB = [rep[b] for b in B]
            for eps in signs:
                le = sum(e*x for e,x in zip(eps,rA)) % p
                for de in signs:
                    if (le - sum(d*y for d,y in zip(de,rB))) % p == 0:
                        total += 1
    return total, pairs

def deltaN(p, mu_h, rep, kappa=3):
    """count delta in {±1}^{2k} with sum delta_j rho_j = 0, over Σc=Σc'."""
    total = 0; pairs = 0
    signs6 = list(itertools.product([1,-1], repeat=2*kappa))
    for c in itertools.product(mu_h, repeat=kappa):
        sc = sum(c) % p
        for cp in itertools.product(mu_h, repeat=kappa):
            if sum(cp) % p != sc: continue
            pairs += 1
            rho = [rep[x] for x in c] + [rep[x] for x in cp]
            for d in signs6:
                if sum(dd*rr for dd,rr in zip(d,rho)) % p == 0:
                    total += 1
    return total, pairs

for (p,v) in [(257,4),(97,3),(193,4)]:
    p,s,h,mu_h,rep = setup(p,v)
    tE,paE = targetE_LO(p, mu_h, rep)
    dN,paN = deltaN(p, mu_h, rep)
    print(f"p={p} s={s} h={h} |mu_h|={len(mu_h)}: targetE_LO={tE} (pairs {paE})  deltaN={dN} (pairs {paN})  EQUAL={tE==dN and paE==paN}")
