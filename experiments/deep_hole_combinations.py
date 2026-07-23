#!/usr/bin/env python3
"""deep_hole_combinations.py -- glass-hunt: do TUNED COMBINATIONS of m deep holes
give super-poly in-strip cluster N̄ on mu_n?  (2026-07-23, Track-A adversarial hat,
for notes/deep_hole_combinations.md.)

Single deep holes collapse (the (x-a)-twist -> standard RS_{<k+1}); the m>=2 route
is OPEN (V' non-constant).  This probes middle-m combinations at a WIDE strip
interior (large p so gamma* is small => covered strip ~ [k+1, a_J], several
integers wide -- OUT of the n<=48 / 0-1-wide regime).

STRUCTURAL CLAIM tested (the m-window):
  f2 = sum_i c_i/(x-a_i).  Twist by V=prod_i(x-a_i):  V*f2 = R := sum_i c_i prod_{j!=i}(x-a_j),
  deg R <= m-1.  The line {f1+z f2} bad-z-count  ==  {Vf1 + z R} bad-z-count w.r.t. V*RS_{<k}.
  Augmented D = V*RS_{<k} + <R>  (dim k+1)  SUBSET of STANDARD RS_{<m+k}  (all degs <= m+k-1).
  => bad-count <= |Lambda(RS_{<m+k}, >=a, Vf1)|  = fixed-word list of a STANDARD RS code.
  So combinations collapse to C1-for-RS_{<m+k}: NO new glass mechanism, only the same
  self-averaging at higher dimension.  m-window:
    - covered (T1-poly): augmented code in ITS covered strip  <=>  excess (a-(m+k)) > w* = n*gamma*
    - open: w* > a-(m+k) > 0  (= C1 for RS_{<m+k}, not a new object)
    - vacuous: m+k >= a (augmented capacity)

GLASS SIGNATURE (n<=~128): a tuned combination whose |Gamma| in-strip GROWS super-linearly
and EXCEEDS the random baseline.  If combos never beat baseline => no new glass.

Run: python3 experiments/deep_hole_combinations.py
"""
import sys, os, random
from math import isqrt, log2, comb, sqrt
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_family_gamma import (
    mu_n, find_prime_1modn, gamma_nbar_multi, gamma_nbar_exact, poly_degree,
    cheap_coset_rep, rand_codeword_fast, primefactors, is_prime,
)

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

def poles_outside(dom, p, rnd, count):
    S = set(int(x) for x in dom); out = []
    while len(out) < count:
        a = rnd.randrange(1, p)
        if a not in S and a not in out: out.append(a)
    return out

def dh_sum(dom, p, alist, clist=None):
    """sum_i c_i/(x-a_i)."""
    if clist is None: clist = [1]*len(alist)
    return [sum(clist[i]*pow((x-alist[i])%p, -1, p) for i in range(len(alist))) % p
            for x in dom]

def mth_roots_of(c, m, p):
    """the m-th roots of c in F_p (if they exist and m | p-1); else []."""
    if (p-1) % m != 0: return []
    # find a primitive m-th root of unity and one m-th root of c
    # c^{1/m}: need c a m-th power. brute small: find r with r^m=c
    roots = []
    # one root via: if g generator, c=g^e, need m|e
    for r in range(1, p):
        if pow(r, m, p) == c: roots.append(r); break
    if not roots: return []
    r0 = roots[0]
    # multiply by m-th roots of unity
    z = None
    for a in range(2, p):
        w = pow(a, (p-1)//m, p)
        if pow(w, m, p) == 1 and all(pow(w, m//q, p) != 1 for q in primefactors(m)):
            z = w; break
    if z is None: return [r0]
    return [(r0*pow(z, j, p)) % p for j in range(m)]

def build_combos(dom, k, p, rnd, n):
    """f2 battery: single hole, sums (random poles / tuned residues / roots-of-x^m-c /
    coset-aligned poles), plus random high-degree baseline."""
    bat = []
    A = poles_outside(dom, p, rnd, 40)
    # single deep hole
    bat.append(("m=1 single", 1, "DEEP", cheap_coset_rep(dom, k, p, dh_sum(dom, p, A[:1]))))
    # random-pole sums, unit residues
    for m in (2, 3, 4, 6, 8):
        if m <= len(A):
            bat.append((f"m={m} rand-poles", m, "DEEP",
                        cheap_coset_rep(dom, k, p, dh_sum(dom, p, A[:m]))))
    # tuned residues (random c_i) -- adversarial residue engineering
    for m in (3, 6):
        cl = [rnd.randrange(1, p) for _ in range(m)]
        bat.append((f"m={m} tuned-resid", m, "DEEP",
                    cheap_coset_rep(dom, k, p, dh_sum(dom, p, A[:m], cl))))
    # roots-of-(x^m - c): V=x^m-c => R propto x^{m-1} (monomial resonance)
    for m in (2, 4, 8):
        if (p-1) % m == 0:
            c = rnd.randrange(2, p)
            rts = mth_roots_of(c, m, p)
            rts = [a for a in rts if a not in set(int(x) for x in dom)]
            if len(rts) == m:
                bat.append((f"m={m} roots(x^m-c)", m, "DEEP",
                            cheap_coset_rep(dom, k, p, dh_sum(dom, p, rts))))
    # coset-aligned poles: a_i = fixed*mu_m coset (resonance with mu_n structure)
    for m in (4, 8):
        if (p-1) % m == 0:
            base = mu_n(m, p) if (p-1) % m == 0 else None
            if base:
                fixed = A[20]
                al = [(fixed*int(b)) % p for b in base]
                al = [a for a in al if a not in set(int(x) for x in dom)]
                if len(al) >= 2:
                    bat.append((f"m={len(al)} coset-poles", len(al), "DEEP",
                                cheap_coset_rep(dom, k, p, dh_sum(dom, p, al))))
    # BASELINE: random high-degree coset leaders (generic open family)
    for i in range(3):
        v = [rnd.randrange(p) for _ in range(n)]
        bat.append((f"rand_baseline_{i}", n-1, "BASE", cheap_coset_rep(dom, k, p, v)))
    return bat

def f1_pool(dom, k, p, rnd, n):
    pool = [("f1_rand", [rnd.randrange(p) for _ in range(n)]),
            ("f1_cosetrep", cheap_coset_rep(dom, k, p, [rnd.randrange(p) for _ in range(n)]))]
    return [f1 for _, f1 in pool]

def inphase_prime(n, k, target_bits):
    """prime = 1 mod n, ~2^target_bits (large => small gamma* => wide covered strip)."""
    return find_prime_1modn(n, 1 << target_bits)

def run_cell(n, k, pbits, seed=1):
    rho = k/n
    a_J = isqrt(n*(k-1))
    p = inphase_prime(n, k, pbits)
    gJ = sqrt(rho) - rho
    gstar = (1 + log2(n)) / (2 * log2(p))
    wstar = gstar * n
    rnd = random.Random(seed)
    dom = mu_n(n, p)
    bat = build_combos(dom, k, p, rnd, n)
    f1s = f1_pool(dom, k, p, rnd, n)
    # strip interior in agreement: covered a in (k + wstar, a_J); sweep integers there
    a_lo = max(k+2, int(k + wstar) + 1)
    a_grid = list(range(a_J, a_lo-1, -1))
    pr("#"*100)
    pr(f"# CELL n={n} k={k} rho={rho:.3f} p~2^{log2(p):.1f}  a_J={a_J}  gamma*={gstar:.3f} "
       f"gamma_J={gJ:.3f}  w*={wstar:.1f}")
    pr(f"#   COVERED strip agreement a in ({k+wstar:.1f}, {a_J}]  => integer radii {a_grid}  "
       f"({len(a_grid)} wide)")
    if not a_grid:
        pr("#   (empty covered strip at this p -- raise pbits)"); pr("#"*100); return {}, a_J
    pr("#"*100)
    hdr = "  {:<20} {:>3} {:>4}".format("f2", "m", "deg")
    for a in a_grid: hdr += f"  a={a:>2}"
    pr(hdr)
    worstD = {a: 0 for a in a_grid}; worstB = {a: 0 for a in a_grid}
    for name, m, kind, f2 in bat:
        d2 = poly_degree(dom, f2, p)
        row = "  {:<20} {:>3} {:>4}".format(name, m, d2)
        for a in a_grid:
            res = gamma_nbar_multi(dom, k, a, p, f1s, f2)
            g = max((r['nGamma'] if not (r['blow_tot'] or r['blow_sp']) else -1) for r in res)
            row += f"  {g:>4}"
            if kind == "DEEP": worstD[a] = max(worstD[a], g)
            else: worstB[a] = max(worstB[a], g)
        pr(row + f"   [{kind}]")
    pr("  " + "-"*94)
    pr("  {:<20} {:>3} {:>4}".format("WORST DEEP-COMBO", "", "") +
       "".join(f"  {worstD[a]:>4}" for a in a_grid))
    pr("  {:<20} {:>3} {:>4}".format("WORST BASELINE", "", "") +
       "".join(f"  {worstB[a]:>4}" for a in a_grid))
    pr("  {:<20} {:>3} {:>4}".format("COMBO/BASE ratio", "", "") +
       "".join(f"  {(worstD[a]/max(1,worstB[a])):>4.1f}" for a in a_grid))
    pr("")
    return {a: (worstD[a], worstB[a]) for a in a_grid}, a_J

def verify_reduction(n, k, m, seed=1):
    """Exact check (small n): combination bad-count <= |Lambda(RS_{<m+k}, >=a, Vf1)| and every
    bad-z's codeword c has V*c in RS_{<m+k}."""
    p = find_prime_1modn(n, 1 << 16); dom = mu_n(n, p); rnd = random.Random(seed)
    A = poles_outside(dom, p, rnd, m)
    V = [1]*n
    for a in A:
        V = [(V[x]*((dom[x]-a) % p)) % p for x in range(n)]
    f2 = dh_sum(dom, p, A)
    f1 = [rnd.randrange(p) for _ in range(n)]
    Vf1 = [(V[x]*f1[x]) % p for x in range(n)]
    thr = k + 1
    res = gamma_nbar_exact(dom, k, thr, p, f1, f2, use_obj=False)
    Gc = res['nGamma']; gammas = res['gammas']
    # fixed-word list of RS_{<m+k} around Vf1 at agreement>=thr (enumerate (m+k)-subsets)
    M = m + k
    if comb(n, M) > 300000:
        return dict(n=n, k=k, m=m, Gc=Gc, Laug=None, note=f"C(n,{M}) too big")
    def interp(T, vals):
        cv = [0]*n
        for t in range(n):
            xt = dom[t]; s = 0
            for ai in T:
                xa = dom[ai]; term = vals[ai]; den = 1
                for bi in T:
                    if bi == ai: continue
                    term = term*((xt-dom[bi]) % p) % p; den = den*((xa-dom[bi]) % p) % p
                s = (s + term*pow(den, -1, p)) % p
            cv[t] = s
        return cv
    found = set()
    for T in combinations(range(n), M):
        cv = interp(T, Vf1)
        if sum(1 for t in range(n) if cv[t] == Vf1[t]) >= thr:
            found.add(tuple(cv))
    Laug = len(found)
    ok_deg = True; checked = 0
    if gammas:
        for z in list(gammas)[:200]:
            line = [(f1[x] + z*f2[x]) % p for x in range(n)]
            for T in combinations(range(n), k):
                cv = interp(T, line)
                if sum(1 for t in range(n) if cv[t] == line[t]) >= thr:
                    Vc = [(V[x]*cv[x]) % p for x in range(n)]
                    if poly_degree(dom, Vc, p) > M-1: ok_deg = False
                    checked += 1; break
    return dict(n=n, k=k, m=m, Gc=Gc, Laug=Laug, contain=(Gc <= Laug if Laug else None),
                checked=checked, ok_deg=ok_deg)

def main():
    pr("DEEP-HOLE COMBINATIONS glass-hunt: middle-m sums on mu_n, wide strip interior.\n")
    pr("="*100)
    pr("PART A -- STRUCTURAL REDUCTION CHECK (small n, exact): combo bad-count <= |Lambda(RS_{<m+k})|")
    pr("  and every bad-z codeword c has V*c in RS_{<m+k} (=> combo collapses to STANDARD RS_{<m+k})")
    pr("="*100)
    for (n, k, m) in [(16, 2, 2), (16, 3, 2), (24, 2, 3), (16, 2, 3)]:
        r = verify_reduction(n, k, m)
        if r.get('Laug') is None:
            pr(f"  n={n} k={k} m={m}: |Gamma|_combo={r['Gc']}  ({r.get('note','')})")
        else:
            pr(f"  n={n} k={k} m={m}: |Gamma|_combo={r['Gc']}  <= |Lambda(RS_<{k+m})|={r['Laug']}: "
               f"{r['contain']}   V*c in RS_<{k+m} for all {r['checked']} bad-z: {r['ok_deg']}")
    pr("")
    pr("="*100)
    pr("PART B -- WIDE-STRIP NO-ENHANCEMENT + GROWTH (k=3, large p => covered strip several wide)")
    pr("="*100)
    res = {}
    for n in (64, 96):
        res[n], aJ = run_cell(n, 3, pbits=52)
    pr("="*100)
    pr("GROWTH SIGNATURE: worst DEEP-COMBO vs BASELINE at a mid-strip radius, vs n")
    pr("  (glass <=> combo super-linear AND combo>>baseline; else no new glass)")
    pr("="*100)
    for n in (64, 96):
        if not res.get(n): continue
        ags = sorted(res[n].keys())
        amid = ags[len(ags)//2]
        d, b = res[n][amid]
        pr(f"  n={n:>3} mid-strip a={amid}: DEEP-COMBO |G|={d:>5}  BASELINE |G|={b:>5}  "
           f"ratio={d/max(1,b):>4.1f}  DEEP/n={d/n:.2f}")

if __name__ == "__main__":
    main()
