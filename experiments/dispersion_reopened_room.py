#!/usr/bin/env python3
"""
dispersion_reopened_room.py
===========================
Partial-C1 / BFI-dispersion probe (Item 3): does restricting the twist family to
an ADDITIVE sub-progression of the sigma = sum(j) mod d stripe sectors REOPEN the
large-sieve room (#sheaves << conductor), as BFI well-factorable moduli do past
x^{1/2}?

Object (grounded: monodromy_layer2_attack.md sec 8, layer2_what_we_know.md):
  T_j(t)   = sum_{a in F_p^*} rho^j(a) * psi(a + t a^2)          (rank-2 twist sheaf trace)
  G_J(t)   = T_{j1}(t) T_{j2}(t) T_{j3}(t)                        (Gauss-pair convolution, kappa=3)
  sigma(J) = (j1+j2+j3) mod d                                    (Q4 selection rule / stripe sector)
  W_sigma  = sum_{J: sigma(J)=sigma} G_J                         (aggregate sheaf H_sigma trace, sec 8.1)
  AGG      = sum_sigma ||W_sigma||^2   (the phase-preserving dispersion square, sec 8.1)
  strict   = sum_J ||G_J||^2           (the incoherent/diagonal value)

Diagnostics:
  (A) within-sector incoherence  R_inc = AGG / strict   (sec 8.2 measured O(1), NOT ~d^2)
  (B) reopened-room test: restrict sigma to a sub-progression S = {sigma == s0 mod (d/2')}
      compare AGG_S/AGG vs |S|/d, and R_inc(restricted) vs R_inc(full).
      If restriction improves the per-class incoherence -> room reopens.
      If R_inc is restriction-INVARIANT -> restriction removes an already-cancelling
      OUTER factor and leaves the per-sector conductor (the wall) untouched.
  (C) #sheaves vs conductor per class (analytic proxies):
      #sectors kept vs per-sector aggregate rank (= (#triples in sector)*8), which is
      independent of WHICH sectors are kept.

Read-only wrt all owned files; this is a NEW experiment.
"""
import numpy as np
import itertools, sys

def primitive_root(p):
    if p == 2: return 1
    fac = []
    x = p-1
    d = 2
    while d*d <= x:
        if x % d == 0:
            fac.append(d)
            while x % d == 0: x //= d
        d += 1
    if x > 1: fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac):
            return g
    raise RuntimeError

def run(p, d, sub_div=2):
    assert (p-1) % d == 0, f"d={d} must divide p-1={p-1}"
    s = (p-1)//d
    g = primitive_root(p)
    # discrete log table ind[a] = k with g^k = a
    ind = [0]*p
    cur = 1
    for k in range(p-1):
        ind[cur] = k
        cur = (cur*g) % p
    zeta_d = np.exp(2j*np.pi/d)
    two_pi_i_p = 2j*np.pi/p
    # psi table
    psi = np.exp(two_pi_i_p*np.arange(p))
    # rho^j(a): zeta_d^{ (j*ind[a]) mod d }, a in 1..p-1
    a_arr = np.arange(1, p)
    inda = np.array([ind[a] for a in a_arr])
    # precompute a + t a^2 mod p for all a,t  -> psi index
    a2 = (a_arr*a_arr) % p
    # T[j, t]
    T = np.zeros((d, p), dtype=complex)
    for j in range(d):
        rho_j = zeta_d**((j*inda) % d)          # (p-1,)
        for t in range(p):
            phase_idx = (a_arr + t*a2) % p
            T[j, t] = np.sum(rho_j * psi[phase_idx])
    # exclude t=0 from norms (Sigma_{t != 0})
    tmask = np.ones(p, dtype=bool); tmask[0] = False
    # G_J(t) for all ordered triples; accumulate W_sigma and strict-diag norm
    sectors = list(range(d))
    W = np.zeros((d, p), dtype=complex)          # W[sigma]
    strict_by_sector = np.zeros(d)               # sum_{J in sector} ||G_J||^2
    ntrip_by_sector = np.zeros(d, dtype=int)
    for j1, j2, j3 in itertools.product(range(d), repeat=3):
        GJ = T[j1]*T[j2]*T[j3]
        sig = (j1+j2+j3) % d
        W[sig] += GJ
        strict_by_sector[sig] += np.sum(np.abs(GJ[tmask])**2)
        ntrip_by_sector[sig] += 1
    normW = np.array([np.sum(np.abs(W[sig][tmask])**2) for sig in sectors])
    AGG = normW.sum()
    strict = strict_by_sector.sum()
    R_inc_full = AGG/strict
    # (B) reopened-room: sub-progression S = {sigma ≡ s0 mod (d//sub_div)}
    step = d//sub_div
    results_sub = []
    for s0 in range(step):
        S = [sig for sig in sectors if sig % step == s0]
        AGG_S = normW[S].sum()
        strict_S = strict_by_sector[S].sum()
        R_inc_S = AGG_S/strict_S
        results_sub.append((s0, len(S), AGG_S/AGG, len(S)/d, R_inc_S))
    # (C) per-sector rank / conductor proxy: rank(H_sigma) = ntrip*8 (rank 2^3)
    rank_per_sector = ntrip_by_sector*8
    return dict(p=p, d=d, s=s, g=g,
                AGG=AGG, strict=strict, R_inc_full=R_inc_full,
                normW=normW, ntrip=ntrip_by_sector, rank_per_sector=rank_per_sector,
                results_sub=results_sub)

def report(r):
    p,d,s = r['p'], r['d'], r['s']
    print(f"\n=== p={p}  d={d}  s=(p-1)/d={s}   (crit d~sqrt(p)={p**0.5:.1f}) ===")
    print(f"  AGG=sum||W_sigma||^2 = {r['AGG']:.4e}   strict=sum||G_J||^2 = {r['strict']:.4e}")
    print(f"  (A) within-sector incoherence  R_inc = AGG/strict = {r['R_inc_full']:.3f}"
          f"   [sec8.2: O(1) if incoherent, ~d^2={d*d} if coherent]")
    # sector uniformity
    nW = r['normW']
    print(f"      ||W_sigma||^2 across sectors: min={nW.min():.3e} max={nW.max():.3e}"
          f" mean={nW.mean():.3e}  spread(max/mean)={nW.max()/nW.mean():.2f}")
    print(f"  (C) per-sector rank(H_sigma)=8*ntrip: {r['rank_per_sector'][0]} (uniform,"
          f" INDEPENDENT of which sectors kept)")
    print(f"  (B) reopened-room test  (sub-progression S = sigma ≡ s0 mod {d//2}, |S|={d//len(range(d//2)) if False else 2} of {d}):")
    print(f"      {'s0':>3} {'|S|':>4} {'AGG_S/AGG':>10} {'|S|/d':>7} {'R_inc(S)':>9}  room?")
    for (s0, lenS, ratio, frac, R_inc_S) in r['results_sub']:
        # room reopens iff restricted incoherence R_inc_S is materially < full R_inc_full
        verdict = "REOPENS" if R_inc_S < 0.8*r['R_inc_full'] else "no (same wall)"
        print(f"      {s0:>3} {lenS:>4} {ratio:>10.4f} {frac:>7.4f} {R_inc_S:>9.3f}  {verdict}")

if __name__ == "__main__":
    # p=257=2^8+1: p-1=2^8, so mu_s is a pure 2-power subgroup and d=2^k cleanly.
    cases = [(97,8),(193,16),(257,16),(257,8)]
    if len(sys.argv) > 1:
        cases = [tuple(int(x) for x in sys.argv[1].split(','))]
    for (p,d) in cases:
        try:
            r = run(p,d)
            report(r)
        except Exception as e:
            print(f"p={p} d={d}: FAILED {e}")
