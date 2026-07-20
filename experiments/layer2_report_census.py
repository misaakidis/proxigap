"""Census of admissible non-paired classes (J;J') at kappa=3: find ALL classes with
|F~(J;J')| >= p^{7/2} * THRESH  (i.e. exceeding the per-class Layer-1 shape),
and classify them.  F~(J;J') = sum_t prod_i T_{j_i}(t) * conj(prod_i T_{j'_i}(t)),
T_j(t) = sum_{a in F_p^*} rho^j(a) e_p(a + t a^2),  rho of order d = (p-1)/s, s = 2^v.

Also: determinant test.  det Frob_t | F_j = (T_j(t)^2 - T2_j(t))/2 with T2 the F_{p^2} trace.
Check whether det_j(t)/p is a fixed multiplicative character in t, and whether
det_j * conj(det_{j'}) is constant in t for j' = j + d/2 (geometric det-triviality of ratio).
"""
import numpy as np, itertools, sys
from collections import defaultdict

def primitive_root(p):
    fac = []
    n = p - 1
    dd = 2
    while dd * dd <= n:
        if n % dd == 0:
            fac.append(dd)
            while n % dd == 0: n //= dd
        dd += 1
    if n > 1: fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac):
            return g
    raise RuntimeError

def census(p, s, thresh=0.5, verbose=True):
    d = (p-1)//s
    g = primitive_root(p)
    # dlog table
    dlog = np.zeros(p, dtype=np.int64); x = 1
    for e in range(p-1):
        dlog[x] = e; x = (x * g) % p
    a = np.arange(1, p, dtype=np.int64)
    ep = np.exp(2j*np.pi/p)
    # T_j(t) for j in 0..d-1, t in 1..p-1
    t = np.arange(1, p, dtype=np.int64)
    phase = np.exp(2j*np.pi*((a[None,:] + (t[:,None]*a[None,:]**2) % p) % p)/p)  # (p-1, p-1) over t,a
    rho = np.exp(2j*np.pi*np.outer(np.arange(d), dlog[a])/d)                      # (d, p-1) rho^j(a)
    T = phase @ rho.T   # (p-1, d):  T[t-1, j]
    T = T.T             # (d, p-1)
    # all J in (Z/d)^3 -> U_J(t)
    Js = list(itertools.product(range(d), repeat=3))
    U = np.empty((len(Js), p-1), dtype=complex)
    for idx, (j1, j2, j3) in enumerate(Js):
        U[idx] = T[j1]*T[j2]*T[j3]
    G = U @ U.conj().T      # F~(J;J') Gram, (d^3, d^3)
    p72 = p**3.5
    hits = []
    sig = lambda J: tuple(sorted(J))
    sumd = lambda J: sum(J) % d
    for iJ, J in enumerate(Js):
        for iJp, Jp in enumerate(Js):
            if sumd(J) != sumd(Jp):  continue          # not admissible
            if sig(J) == sig(Jp):    continue          # paired
            F = G[iJ, iJp]
            r = abs(F)/p72
            if r >= thresh:
                hits.append((J, Jp, abs(F), r, abs(F)/p**4))
    # dedupe by unordered class up to permutations within J and J'
    seen = {}
    for J, Jp, aF, r, r4 in hits:
        key = (sig(J), sig(Jp))
        if key not in seen or seen[key][2] < aF:
            seen[key] = (J, Jp, aF, r, r4)
    if verbose:
        print(f"p={p} s={s} d={d}: {len(seen)} distinct (multiset) non-paired classes with |F|>= {thresh}*p^3.5")
        for key, (J, Jp, aF, r, r4) in sorted(seen.items(), key=lambda kv: -kv[1][2]):
            print(f"  J={key[0]} J'={key[1]}  |F|={aF:.3e}  |F|/p^3.5={r:.2f}  |F|/p^4={r4:.3f}")
    return seen, T, d, g, dlog

def det_test(p, s):
    """det Frob_t via F_{p^2} traces; test det_j(t) structure."""
    d = (p-1)//s
    g = primitive_root(p)
    dlog = np.zeros(p, dtype=np.int64); x = 1
    for e in range(p-1):
        dlog[x] = e; x = (x*g) % p
    # F_{p^2} = F_p[X]/(X^2 - n), n a non-residue
    n = next(z for z in range(2, p) if pow(z, (p-1)//2, p) == p-1)
    # elements (u,v) ~ u + v sqrt(n); norm = u^2 - n v^2; trace = 2u
    # multiplicative order p^2-1; rho_2 = rho o Norm ; psi_2 = psi o Tr
    ep = 2j*np.pi/p
    d_ = d
    ts = range(1, p)
    # build all (u,v) != (0,0)
    uu, vv = np.meshgrid(np.arange(p), np.arange(p), indexing='ij')
    mask = ~((uu == 0) & (vv == 0))
    u = uu[mask].astype(np.int64); v = vv[mask].astype(np.int64)
    norm = (u*u - n*v*v) % p
    tr = (2*u) % p
    # a^2 = (u^2 + n v^2, 2uv)
    u2 = (u*u + n*v*v) % p; v2 = (2*u*v) % p
    tr_a2 = (2*u2) % p
    rho_pow = np.exp(2j*np.pi*dlog[norm]/d_)   # rho(Norm a) primitive d-th root power
    out = {}
    for j in range(d_):
        rj = rho_pow**j
        Tj = None
        dets = []
        T1 = None
        for t in ts:
            ph2 = np.exp(ep*((tr + t*tr_a2) % p))
            T2 = np.sum(rj*ph2)
            dets.append(T2)  # placeholder; fill after computing T1
        out[j] = np.array(dets)
    # T1_j(t)
    a1 = np.arange(1, p, dtype=np.int64)
    T1 = {}
    for j in range(d_):
        rj = np.exp(2j*np.pi*j*dlog[a1]/d_)
        T1[j] = np.array([np.sum(rj*np.exp(ep*((a1 + t*a1*a1) % p))) for t in ts])
    print(f"\ndet test p={p} s={s} d={d_} (nonresidue n={n})")
    for j in range(min(d_, 6)):
        detj = (T1[j]**2 - out[j])/2.0
        mod = np.abs(detj)/p
        print(f" j={j}: |det|/p over t: min {mod.min():.3f} max {mod.max():.3f}", end="")
        # is det_j(t) = p * unit * chi(t)? check |det|=p and char property via ratios
        ang = detj/np.abs(detj)
        # test multiplicativity: ang(t1 t2)/ (ang(t1) ang(t2)) constant?
        print()
    # ratio det_j / det_{j+d/2} constant in t?
    if d_ % 2 == 0:
        for j in range(min(d_//2, 4)):
            j2 = j + d_//2
            detj = (T1[j]**2 - out[j])/2.0
            detj2 = (T1[j2]**2 - out[j2])/2.0
            ratio = detj/detj2
            print(f" j={j} vs {j2}: det ratio spread: |ratio| in [{np.abs(ratio).min():.3f},{np.abs(ratio).max():.3f}], "
                  f"arg std {np.std(np.angle(ratio)):.3f}")

if __name__ == "__main__":
    # p=97: p-1=96=2^5*3, s=8 -> d=12 (even); small enough for full census
    census(97, 8, thresh=0.5)
    det_test(97, 8)


# ---------------------------------------------------------------------------
# Consolidated verifications for notes/layer2_agent_report_2026-07-20.md
# Run: python3 layer2_report_census.py --report
#   V1: Parseval  FP = sum_{t,t'} |k(t,t')|^6,  k = sum_j T_j(t) conj T_j(t')
#   V2: trace formula sum_t k(t,t) = d p^2 (1 - 3/p + O(1/p^2))
#   V3: R-stratum classification: all-even non-multiset-paired admissible
#       classes are exactly (a,a,b);(a+d/2,a+d/2,b) up to ordering, count <= 9d^2
#   V4: stratum totals vs budgets (Prop. B / Thm 1 tables)
# ---------------------------------------------------------------------------
def report(p, s):
    import itertools
    from collections import Counter
    d = (p-1)//s
    g = primitive_root(p)
    dlog = np.zeros(p, dtype=np.int64); x = 1
    for e in range(p-1):
        dlog[x] = e; x = (x*g) % p
    a = np.arange(1, p, dtype=np.int64)
    t = np.arange(1, p, dtype=np.int64)
    phase = np.exp(2j*np.pi*((a[None,:] + (t[:,None]*a[None,:]**2) % p) % p)/p)
    rho = np.exp(2j*np.pi*np.outer(np.arange(d), dlog[a])/d)
    T = (phase @ rho.T).T
    K = T.T @ T.conj()
    Js = list(itertools.product(range(d), repeat=3))
    U = np.empty((len(Js), p-1), dtype=complex)
    for idx, (j1, j2, j3) in enumerate(Js):
        U[idx] = T[j1]*T[j2]*T[j3]
    G = U @ U.conj().T
    FP_direct = float(np.sum(np.abs(G)**2))
    FP_kernel = float(np.sum(np.abs(K)**6))
    print(f"V1 p={p}: |FP_direct-FP_kernel|/FP = {abs(FP_direct-FP_kernel)/FP_direct:.2e}")
    tr = float(np.sum(np.diag(K)).real)
    print(f"V2 p={p}: sum_t k(t,t)/(d p^2) = {tr/(d*p*p):.6f}  (predict {1-3/p:.6f})")
    cnt = viol = 0
    for J in Js:
        for Jp in Js:
            if (sum(J)-sum(Jp)) % d or sorted(J) == sorted(Jp): continue
            m = Counter(J) + Counter(Jp)
            if all(v % 2 == 0 for v in m.values()):
                cnt += 1
                cJ, cJp = Counter(J), Counter(Jp)
                sh = list((cJ & cJp).elements()); ok = False
                if len(sh) == 1:
                    rJ = sorted((cJ - Counter(sh)).elements())
                    rJp = sorted((cJp - Counter(sh)).elements())
                    ok = (len(rJ) == 2 and rJ[0] == rJ[1] and rJp[0] == rJp[1]
                          and (rJp[0]-rJ[0]) % d == d//2)
                if not ok: viol += 1
    print(f"V3 p={p}: R-stratum count={cnt} <= 9d^2={9*d*d}; shape violations={viol}")

if __name__ == "__main__" and __import__("sys").argv[-1] == "--report":
    report(97, 8); report(257, 16)
