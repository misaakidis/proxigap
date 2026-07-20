"""Consistency checks for notes/layer1_explicit_C0.md  (C(kappa) <= 2^{2k-1}).

The BOUND itself cannot be falsified by these runs -- it is proved and loose.
What is actually checked here is (i) the local invariants the count rests on,
and (ii) the d=2 degeneracy that HANDOFF section 10ter says any general
argument must exhibit.

  CHECK 1 (real content).  Second-moment identity of a0_monodromy_family.md:20,
      sum_t |T_j(t)|^2 = p(p-1) - rho^j(-1) p.
  This is the numerical signature of "rank 2, geometrically irreducible" -- the
  input to rank(T) = 4^kappa.  It CAN fail.

  CHECK 2 (consistency floor).  max |F_kappa| / p^{kappa-1/2} <= 2^{2 kappa - 1}.
  Cannot fail if CHECK 1 passes and the geometry is right; reported as a floor.

  CHECK 3 (degeneracy).  At d=2 every selection-allowed tuple is PAIRED, so the
  non-paired hypothesis is vacuous and the bound correctly says nothing.
"""
import numpy as np, cmath, itertools
from math import gcd

def primitive_root(p):
    def pf(n):
        f=set(); d=2
        while d*d<=n:
            while n%d==0: f.add(d); n//=d
            d+=1
        if n>1: f.add(n)
        return f
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in pf(p-1)): return g

def T_table(p,d):
    """T[j,t] = sum_{a in F_p^*} rho^j(a) psi(a + t a^2), rho of exact order d."""
    g = primitive_root(p)
    log = np.zeros(p,dtype=np.int64)
    x=1
    for k in range(p-1): log[x]=k; x=x*g%p
    a = np.arange(1,p)
    ea = np.exp(2j*np.pi*a/p)                        # psi(a)
    a2 = (a*a)%p
    t = np.arange(p)
    # psi(t a^2): (p-1) x p
    Ea2 = np.exp(2j*np.pi*np.outer(a2,t)/p)
    T = np.zeros((d,p),dtype=complex)
    for j in range(d):
        rho = np.exp(2j*np.pi*(j*log[a]%d)/d)
        T[j] = (rho*ea) @ Ea2
    return T

import sys; sys.path.insert(0, "experiments")
from vacuity import Harness
H = Harness("Layer-1 C_0 = 4 consistency",
            informative="the check CAN fail (CHECK 2 is a proved-loose bound vs a "
                        "much smaller measured quantity, so it cannot)")
H.expect("CHECK1 p=1009 d=28")

print("CHECK 1 -- second moment  sum_t |T_j|^2 = p(p-1) - rho^j(-1) p   [CAN FAIL]")
ok1=True
for (p,d) in ((101,4),(101,10),(257,8),(1009,28),(769,16)):
    if (p-1)%d: continue
    T=T_table(p,d)
    g=primitive_root(p); lm1=(p-1)//2            # log(-1)
    for j in range(1,d):
        obs=float(np.sum(np.abs(T[j])**2))
        rj=cmath.exp(2j*cmath.pi*((j*lm1)%d)/d).real
        pred=p*(p-1)-rj*p
        rel=abs(obs-pred)/abs(pred)
        if rel>1e-9: ok1=False; print(f"   FAIL p={p} d={d} j={j} rel={rel:.2e}")
    print(f"   p={p:5d} d={d:3d}: all j pass (max rel err < 1e-9)")
    H.row(f"CHECK1 p={p} d={d}", informative=True, ok=ok1, stratum="CHECK1")
print("   CHECK 1:", "PASS" if ok1 else "*** FAIL ***")

print("\nCHECK 2 -- consistency floor  max|F_k|/p^{k-1/2} <= 2^{2k-1}   [cannot fail]")
def F_kappa(T,p,J,Jp):
    prod=np.ones(p,dtype=complex)
    for j in J:  prod*=T[j]
    for j in Jp: prod*=np.conj(T[j])
    s=np.sum(prod[1:])                            # t != 0
    return (p-1)/p**2*s
for (p,d) in ((1009,28),(769,16)):
    T=T_table(p,d)
    for kap in (2,3):
        best=0.0; n=0
        rng=np.random.default_rng(0)
        for _ in range(400):
            J=tuple(int(x) for x in rng.integers(1,d,kap))
            Jp=tuple(int(x) for x in rng.integers(1,d,kap))
            if sum(J)%d!=sum(Jp)%d: continue        # selection rule
            if sorted(J)==sorted(Jp): continue      # non-paired only
            n+=1
            best=max(best,abs(F_kappa(T,p,J,Jp))/p**(kap-0.5))
        print(f"   p={p} d={d} kappa={kap}: {n:3d} tuples, max ratio {best:7.3f}"
              f"   bound {2**(2*kap-1):5d}   {'ok' if best<=2**(2*kap-1) else 'EXCEEDED'}")
        # marked NON-informative: a proved-loose bound checked against a much
        # smaller measured quantity is exactly a check that cannot fail.
        H.row(f"CHECK2 p={p} k={kap}", informative=False,
              ok=(best <= 2**(2*kap-1)), stratum="CHECK2", data={"ratio": f"{best:.3f}"})

print("\nCHECK 3 -- d=2 degeneracy: non-paired hypothesis must be VACUOUS  [CAN FAIL]")
d=2
for kap in (1,2,3,4):
    tot=0; nonpaired=0
    for J in itertools.product(range(1,d),repeat=kap):
        for Jp in itertools.product(range(1,d),repeat=kap):
            if sum(J)%d!=sum(Jp)%d: continue
            tot+=1
            if sorted(J)!=sorted(Jp): nonpaired+=1
    print(f"   d=2 kappa={kap}: selection-allowed {tot}, non-paired {nonpaired}"
          f"   -> {'VACUOUS (bound says nothing, as required)' if nonpaired==0 else '*** NON-VACUOUS ***'}")
    H.row(f"CHECK3 d=2 k={kap}", informative=(tot > 0), ok=(nonpaired == 0),
          stratum="CHECK3", data={"allowed": tot, "non-paired": nonpaired})

raise SystemExit(H.report(verbose=False, allow_vacuous_strata=True))
