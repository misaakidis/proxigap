#!/usr/bin/env python3
"""jo_h_scaling.py -- h-scaling of the bad-MCA-parameter count (Jo 2026/1432's object)
for the HIGH-DEGREE fold line, on smooth mu_n vs a generic random domain L.
(2026-07-23, Track-A.  For notes/jo_degree_count_route.md.)

Jo 2026/1432 bounds the per-line bad-parameter count |Gamma(E)| = #{gamma : the line
point f1+gamma*f2 has agreement >= n-E with SOME codeword} by O_{r,h}(K^6) at
E = Johnson_budget + h, for ARBITRARY evaluation sets L, at FIXED h (gain O(1/n)).
The C1 fold sector needs h = Theta(n) (constant-width past Johnson).  CRUX:
does the smooth-mu_n arithmetic control the h-scaling of |Gamma| where a general-L
method cannot?  I.e. as h grows (agreement a = a_J - h drops), does |Gamma| on mu_n
grow SLOWER than on a random L (arithmetic helps) or the SAME (no h-advantage:
route joins the dead ones)?

Objects (reusing experiments/open_family_gamma.py core, machine-cross-validated there):
  |Gamma|(a)  = #{gamma : exists c in C, TOTAL agr(c, f1+gamma f2) >= a}   [Jo's bad-count]
  Nbar(a)     = sporadic cluster count  (the moving/self-averaging half)
  Lambda0(a)  = max_gamma per-challenge fixed-word list (the norm-rigidity half, T1)
Sweep h: a = a_J - h, a_J = round(sqrt(n(k-1))) (Johnson agreement), h=0,1,2,...
OPEN family = high-degree high-weight coset leaders (the fold generator r_o; deg~n-1).

HONESTY: n<=64 CANNOT separate poly(n) from exp; this measures the SHAPE of |Gamma|(h)
and the mu_n-vs-randomL CONTRAST at accessible scale, not an asymptotic separation.
Run: python3 experiments/jo_h_scaling.py
"""
import sys, os, random, time
from math import comb, log2, sqrt, isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_family_gamma import (
    mu_n, find_prime_1modn, is_prime, gamma_nbar_multi, poly_degree,
    nearest_codeword, cheap_coset_rep, rand_codeword_fast, primefactors,
)

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

def random_domain(n, p, rnd):
    """n distinct nonzero points of F_p (a GENERIC evaluation set L, non-smooth)."""
    return rnd.sample(range(1, p), n)

def build_open(dom, k, p, rnd, n):
    """OPEN high-degree/high-weight coset leaders (the fold generator family) + controls.
    Domain-agnostic: coset_rep uses Lagrange on `dom`.  Trimmed for pure-python speed."""
    bat = []
    for s in range(2):
        v = [rnd.randrange(p) for _ in range(n)]
        bat.append((f"open_leader_{s}", "OPEN", cheap_coset_rep(dom, k, p, v)))
    wt = int(round(0.6*n))                      # ~2delta* fold weight
    if k < wt <= n-1:
        supp = rnd.sample(range(n), wt); v = [0]*n
        for x in supp: v[x] = rnd.randrange(1, p)
        bat.append((f"open_wt{wt}", "OPEN", cheap_coset_rep(dom, k, p, v)))
    # CONTROLS (the covered [THM] sectors): low-degree generator; near-codeword
    lowdeg = [pow(dom[x], min(k-1, 1), p) for x in range(n)]   # deg<=1 generator (low-degree)
    bat.append(("ctrl_lowdeg", "CTRL", lowdeg))
    cw = rand_codeword_fast(dom, k, p, rnd); nc = list(cw)
    nc[rnd.randrange(n)] = (nc[0]+1) % p
    bat.append(("ctrl_nearcw_w1", "CTRL", cheap_coset_rep(dom, k, p, nc)))
    return bat

def f1_pool(dom, k, p, rnd, n, ntry=1):
    pool = [("f1_cosetrep", cheap_coset_rep(dom, k, p, [rnd.randrange(p) for _ in range(n)]))]
    for i in range(ntry):
        pool.append((f"f1_rand{i}", [rnd.randrange(p) for _ in range(n)]))
    return pool

def h_sweep(dom, k, p, label, n, rnd, hmax):
    a_J = isqrt(n*(k-1))                        # Johnson agreement threshold (floor sqrt(n(k-1)))
    bat = build_open(dom, k, p, rnd, n)
    f1s = [f1 for _, f1 in f1_pool(dom, k, p, rnd, n)]
    # degrees (confirm OPEN high-degree, CTRL low-degree)
    degs = {nm: poly_degree(dom, f2, p) for nm, _, f2 in bat}
    pr(f"\n  --- domain: {label}   n={n} k={k} p=2^{log2(p):.1f}  Johnson a_J=floor sqrt(n(k-1))={a_J}")
    pr(f"      generator degrees: " + ", ".join(f"{nm}={degs[nm]}" for nm,_,_ in bat))
    rows = []
    for h in range(0, hmax+1):
        a = a_J - h
        if a < k+2:      # stop before the TRIVIAL interpolation floor a=k+1 (|Gamma|~C(n,k+1),
            break        # domain-independent combinatorics; slow + uninformative on arithmetic)
        # per f2, best over f1
        openG = openN = openL = 0; open_via = ""
        ctrlG = {}
        for nm, kind, f2 in bat:
            res = gamma_nbar_multi(dom, k, a, p, f1s, f2)
            bG = max(r['nGamma'] for r in res)
            bN = max(r['Nbar'] for r in res)
            bL = max((r['Lambda0'] or 0) for r in res)
            if kind == "OPEN":
                # exclude blowups (secretly near-code); gamma_nbar flags via nGamma==p
                nonblow = [r for r in res if not (r['blow_tot'] or r['blow_sp'])]
                gg = max((r['nGamma'] for r in nonblow), default=0)
                nn = max((r['Nbar'] for r in nonblow), default=0)
                ll = max((r['Lambda0'] or 0 for r in nonblow), default=0)
                if gg > openG: openG, open_via = gg, nm
                openN = max(openN, nn); openL = max(openL, ll)
            else:
                ctrlG[nm] = bG
        rows.append(dict(h=h, a=a, openG=openG, openN=openN, openL=openL,
                         ctrl_lowdeg=ctrlG.get("ctrl_lowdeg", 0),
                         ctrl_nearcw=ctrlG.get("ctrl_nearcw_w1", 0), via=open_via))
    pr(f"      {'h':>2} {'a':>3} | OPEN |Gamma| {'Nbar':>6} {'Lam0':>5} | ratio N/Lam0 | "
       f"CTRL lowdeg  nearcw")
    for r in rows:
        ratio = (r['openN']/r['openL']) if r['openL'] > 0 else 0.0
        pr(f"      {r['h']:>2} {r['a']:>3} | {r['openG']:>10} {r['openN']:>6} {r['openL']:>5} | "
           f"{ratio:>11.2f} | {r['ctrl_lowdeg']:>7} {r['ctrl_nearcw']:>7}   via={r['via']}")
    return rows

def growth_in_h(rows_mu, rows_L, n, k):
    """Compare how fast OPEN |Gamma| grows in h on mu_n vs random L."""
    pr(f"\n  === h-SCALING CONTRAST (n={n} k={k}): OPEN |Gamma| growth per unit h ===")
    pr(f"      {'h':>2} | mu_n |Gamma|  ratio_step | randomL |Gamma|  ratio_step | mu/L")
    for i in range(min(len(rows_mu), len(rows_L))):
        rm, rl = rows_mu[i], rows_L[i]
        sm = (rm['openG']/rows_mu[i-1]['openG']) if i > 0 and rows_mu[i-1]['openG'] > 0 else 0
        sl = (rl['openG']/rows_L[i-1]['openG']) if i > 0 and rows_L[i-1]['openG'] > 0 else 0
        muL = (rm['openG']/rl['openG']) if rl['openG'] > 0 else 0
        pr(f"      {rm['h']:>2} | {rm['openG']:>10}  {sm:>10.2f} | {rl['openG']:>13}  "
           f"{sl:>10.2f} | {muL:>5.2f}")
    pr("      (mu/L < 1 sustained & falling => arithmetic SLOWS the h-growth = route-live signal;")
    pr("       mu/L ~ 1 => smoothness gives NO h-advantage = same wall.  n<=64: SHAPE only.)")

def cell(n, k, seed=1, hmax=99, pbits=20):
    # in-phase prime (large enough that the fixed-word list is condensate-controlled);
    # hmax defaults to the full valid window [k+1, a_J].
    p = find_prime_1modn(n, max(4*n, 2**pbits))
    a_J = isqrt(n*(k-1))
    win = a_J - (k+1)      # number of intermediate h-steps available
    pr("#"*100)
    pr(f"# CELL n={n} k={k}  (rho={k/n:.3f})  p={p}~2^{log2(p):.1f}   "
       f"a_J={a_J}  valid-h-window=[0..{win}]  ({win+1} steps)")
    pr("#"*100)
    dom_mu = mu_n(n, p)
    rows_mu = h_sweep(dom_mu, k, p, "SMOOTH mu_n", n, random.Random(seed), min(hmax, win))
    dom_L = random_domain(n, p, random.Random(seed+100))
    rows_L = h_sweep(dom_L, k, p, "GENERIC random L", n, random.Random(seed), min(hmax, win))
    growth_in_h(rows_mu, rows_L, n, k)
    return rows_mu, rows_L

if __name__ == "__main__":
    t0 = time.time()
    pr("JO DEGREE-COUNT ROUTE: h-scaling of the bad-parameter count |Gamma|,")
    pr("smooth mu_n vs generic random L, for the HIGH-DEGREE fold family.")
    pr("Low rate (k=2) at growing n gives a WIDE valid h-window [k+1, a_J=sqrt(n(k-1))].\n")
    # Cells sized to finish in pure python (~2 min total). WINDOW-COMPRESSION CAVEAT:
    # the valid a-window [k+1, a_J=sqrt(n(k-1))] is only ~a_J-k integers wide at these n,
    # so |Gamma| is ~0 near Johnson and jumps near a=k+1 (interpolation floor); the
    # INTERMEDIATE h-curve is barely resolved. The load-bearing readout is the mu_n-vs-L
    # CONTRAST (mu/L) at the transition and the Lam0-fraction, both robust across cells.
    cell(16, 2, pbits=14)    # rho=1/8
    cell(16, 4, pbits=14)    # rho=1/4 (deployed-ish)
    cell(32, 3, pbits=16)    # rho~0.09
    cell(64, 2, pbits=20)    # a_J=8, widest reach here
    pr(f"\n[total wall time {time.time()-t0:.1f}s]")
