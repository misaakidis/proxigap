#!/usr/bin/env python3
"""middle_m_sweep_partA.py -- RESONANT MIDDLE-m STRIP-INTERIOR SWEEP.

Ranked item #3 (PART A) of notes/c1_directions_review_and_brainstorm.md 5.  Hunts the
one genuinely-open counterexample object: the BLOCK-FREE super-polynomial fibre at generic
middle m ~ sqrt(nk) -- the window between "fixed-m combinations embed in RS_{<m+k} (frozen)"
(deep_hole_combinations.md) and "m >= w vacuous".  A super-poly spike in |Gamma| or N-bar
(exceeding the poly baseline Lambda0 = C(B, floor(B/2))) would be a C1 COUNTEREXAMPLE CANDIDATE.

CORRECTED PARAMETERS (review 3/5, honored here):
  - Johnson agreement radius a_J = round(sqrt(n*k))  (NOT sqrt(n*(k-1)); the old
    deep_hole_combinations.py used isqrt(n*(k-1)) which under-reads by ~3 at n=128,k=3:
    sqrt(128*3)=19.6 vs sqrt(128*2)=16).  This module recomputes a_J = sqrt(nk).
  - Explicit WIDTH CHECK of the covered strip-interior agreement window
    [ceil(k + w*)+1 , a_J], w* = n*gamma* = n(1+log2 n)/(2 log2 p), reported BEFORE the sweep.
    We size p so the interior is >= 3 integers wide, and DROP/adjust cells that are vacuous.

OBJECTS (verbatim from open_family_gamma.py / LineDecoding.lean; NO |Gamma|=N-bar conflation --
the review flags that as an error to avoid, so BOTH are reported separately):
  |Gamma| = #{g : exists c in RS_{<k}, TOTAL agr(c, f1+g f2) >= a}      (live challenges)
  N-bar   = #{c in RS_{<k} : exists g, SPORADIC agr (off Z(f2)) >= a}   (moving cluster)
  Lambda0 = max over live g of #distinct total-agr codewords at g       (measured frozen list)
  poly baseline Lambda0_poly = C(B, floor(B/2)), B = n/d0, d0 = least 2-power > w=a-k
                              (audit_norm_per_rung_PROMOTED 1, the O(1) fixed-word condensate)

GENERATORS (all coset-reduced = far from C; BLOWUPS = near-code carve-outs are EXCLUDED from
the worst-case, exactly as in open_family_gamma.py -- they are translation-discharged, not the
open family):
  block-free generic middle/high-degree coset leaders (the open super-poly candidate);
  resonant poles: roots of x^m - c for m ~ sqrt(nk) (mu_m-coset aligned = sharpest structured
    tuning), random m-pole sums, tuned residues;
  high-degree random baseline.

HONESTY: an anomalous super-poly spike would be extraordinary (verify 3 ways: not a gas/small-p
artifact, not a blowup carve-out, not a mis-enumeration).  A null (all <= poly baseline) closes
the last structured tuning, CONSISTENT with C1 but proves NOTHING asymptotic (n<=128 cannot
separate poly(n) from O(1)).  n-range licenses no asymptotic claim.

Run: python3 experiments/middle_m_sweep_partA.py
"""
import sys, os, random, time
from math import log2, comb, sqrt, isqrt
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_family_gamma import (
    mu_n, find_prime_1modn, poly_degree, cheap_coset_rep, primefactors, batch_inv,
)

def pr(*a, **k): print(*a, **k); sys.stdout.flush()

# ---------------- multi-threshold |Gamma| / N-bar sweep (one subset enumeration, all a) -------
def gamma_nbar_sweep(dom, k, p, f1_list, f2, a_grid):
    """Same objects as open_family_gamma.gamma_nbar_multi, but evaluates ALL agreement
    thresholds in a_grid in a SINGLE k-subset enumeration (the actual per-codeword agreement is
    a-independent, so we compute it once and bucket by threshold).  Returns, per f1, a dict
    a -> {nGamma, Nbar, totcount, Lambda0, blow_tot, blow_sp}.  Exact & p-independent for a>=k."""
    n = len(dom); a_grid = sorted(set(a_grid)); a_min = a_grid[0]
    F2 = [int(f2[x]) % p for x in range(n)]
    offZ = [F2[x] != 0 for x in range(n)]
    F1s = [[int(f1[x]) % p for x in range(n)] for f1 in f1_list]
    nf = len(F1s)
    # accumulators per f1, per threshold a
    Gs  = [{a: set() for a in a_grid} for _ in range(nf)]
    Ns  = [{a: set() for a in a_grid} for _ in range(nf)]
    Ts  = [{a: set() for a in a_grid} for _ in range(nf)]
    Pgs = [{a: {} for a in a_grid} for _ in range(nf)]     # a -> {g: set(cv)}
    bt  = [{a: False for a in a_grid} for _ in range(nf)]
    bs  = [{a: False for a in a_grid} for _ in range(nf)]
    rng = range(n)
    for T in combinations(rng, k):
        xs = [dom[T[j]] for j in range(k)]
        Lrows = []
        for j in range(k):
            den = 1
            for l in range(k):
                if l != j: den = den * ((xs[j]-xs[l]) % p) % p
            dinv = pow(den, -1, p)
            xj_others = [xs[l] for l in range(k) if l != j]
            row = [0]*n
            for x in rng:
                dx = dom[x]; num = dinv
                for xl in xj_others: num = num * ((dx-xl) % p) % p
                row[x] = num
            Lrows.append(row)
        bvals = [F2[T[j]] for j in range(k)]
        bT = [sum(bvals[j]*Lrows[j][x] for j in range(k)) % p for x in rng]
        b_nonzero = any(bT)
        B = [(bT[x]-F2[x]) % p for x in rng]
        inT = [False]*n
        for j in range(k): inT[T[j]] = True
        offZ_out = [(not inT[x]) and offZ[x] for x in rng]
        base_sp0 = sum(1 for x in rng if inT[x] and offZ[x])
        for fi in range(nf):
            F1 = F1s[fi]
            avals = [F1[T[j]] for j in range(k)]
            aT = [sum(avals[j]*Lrows[j][x] for j in range(k)) % p for x in rng]
            A = [(aT[x]-F1[x]) % p for x in rng]
            # ---- TOTAL agreement ----
            base_tot = k; gt = {}
            nzB = []; nzA = []
            for x in rng:
                if inT[x]: continue
                Bx = B[x]
                if Bx == 0:
                    if A[x] == 0: base_tot += 1
                else:
                    nzB.append(Bx); nzA.append(A[x])
            for Ax, Binv in zip(nzA, batch_inv(nzB, p)):
                g = ((-Ax) * Binv) % p
                gt[g] = gt.get(g, 0) + 1
            for a in a_grid:
                if base_tot >= a and b_nonzero: bt[fi][a] = True
            for g, cnt in gt.items():
                if base_tot + cnt < a_min: continue
                cv = tuple((aT[x] + g*bT[x]) % p for x in rng)
                gw = [(F1[x] + g*F2[x]) % p for x in rng]
                tot = sum(1 for x in rng if cv[x] == gw[x])
                sp  = sum(1 for x in rng if offZ[x] and cv[x] == gw[x])
                for a in a_grid:
                    if tot >= a:
                        Gs[fi][a].add(g); Ts[fi][a].add(cv)
                        Pgs[fi][a].setdefault(g, set()).add(cv)
                    if sp >= a:
                        Ns[fi][a].add(cv)
            # ---- SPORADIC base (off-Z, in-T + persistent) contributes to N-bar too ----
            base_sp = base_sp0; gs = {}
            nzB = []; nzA = []
            for x in rng:
                if not offZ_out[x]: continue
                Bx = B[x]
                if Bx == 0:
                    if A[x] == 0: base_sp += 1
                else:
                    nzB.append(Bx); nzA.append(A[x])
            for Ax, Binv in zip(nzA, batch_inv(nzB, p)):
                g = ((-Ax) * Binv) % p
                gs[g] = gs.get(g, 0) + 1
            for a in a_grid:
                if base_sp >= a and b_nonzero: bs[fi][a] = True
            for g, cnt in gs.items():
                if base_sp + cnt < a_min: continue
                cv = tuple((aT[x] + g*bT[x]) % p for x in rng)
                gw = [(F1[x] + g*F2[x]) % p for x in rng]
                sp = sum(1 for x in rng if offZ[x] and cv[x] == gw[x])
                for a in a_grid:
                    if sp >= a: Ns[fi][a].add(cv)
    out = []
    for fi in range(nf):
        d = {}
        for a in a_grid:
            blw = bt[fi][a]; blws = bs[fi][a]
            L0 = None if blw else max((len(s) for s in Pgs[fi][a].values()), default=0)
            d[a] = dict(nGamma=(p if blw else len(Gs[fi][a])),
                        Nbar=(p if blws else len(Ns[fi][a])),
                        totcount=(p if blw else len(Ts[fi][a])),
                        Lambda0=L0, blow_tot=blw, blow_sp=blws)
        out.append(d)
    return out

# ---------------- deep-hole / resonant-pole generators ----------------
def poles_outside(dom, p, rnd, count):
    S = set(int(x) for x in dom); out = []
    tries = 0
    while len(out) < count and tries < 100000:
        a = rnd.randrange(1, p); tries += 1
        if a not in S and a not in out: out.append(a)
    return out

def dh_sum(dom, p, alist, clist=None):
    if clist is None: clist = [1]*len(alist)
    return [sum(clist[i]*pow((x-alist[i]) % p, -1, p) for i in range(len(alist))) % p
            for x in dom]

def resonant_poles(dom, p, rnd, m):
    """The SHARPEST structured pole set: a full mu_m-coset r0*mu_m (= roots of x^m - r0^m).
    Then V = prod(x - r0 z^j) = x^m - r0^m and R = V*f2 is a pure monomial c*x^{m-1} (the
    tightest resonance).  Requires m | p-1; r0 chosen outside mu_n.  Returns [] if unavailable."""
    if (p-1) % m != 0: return []
    z = None
    for a in range(2, min(p, 20000)):
        w = pow(a, (p-1)//m, p)
        if pow(w, m, p) == 1 and all(pow(w, m//q, p) != 1 for q in primefactors(m)):
            z = w; break
    if z is None: return []
    S = set(int(x) for x in dom)
    for _ in range(200):
        r0 = rnd.randrange(2, p)
        poles = [(r0 * pow(z, j, p)) % p for j in range(m)]
        if len(set(poles)) == m and all(a not in S for a in poles):
            return poles
    return []


def build_battery(dom, k, p, rnd, n, a_J):
    """Battery of coset-reduced generators.  m_mid ~ sqrt(nk) (the review's generic middle-m).
    w_max = a_J - k is the vacuous threshold in the m (pole-count) parametrization; deep-hole /
    resonant m are placed to SPAN the open window (2 .. w_max) AND at m_mid (which for small k is
    typically >= w_max, i.e. the vacuous edge -- reported honestly).  The genuinely-block-free
    open object is the blockfree_rand coset leader (deg n-1), which no deep-hole reduction reaches."""
    bat = []
    m_mid = max(2, isqrt(n*k))                 # generic middle-m ~ sqrt(nk)
    w_max = a_J - k                            # vacuous threshold (m >= w_max is vacuous)
    A = poles_outside(dom, p, rnd, m_mid + 8)
    # ---- block-free generic (the open super-poly candidate; NOT a deep-hole combination) ----
    for s in range(3):
        v = [rnd.randrange(p) for _ in range(n)]
        bat.append((f"blockfree_rand_{s}", n-1, "OPEN", cheap_coset_rep(dom, k, p, v)))
    # ---- deep-hole combinations spanning the open m-window + at m_mid ----
    dh_ms = sorted(set([2, max(2, w_max//2), max(2, w_max-1), m_mid]))
    for m in dh_ms:
        if m <= len(A):
            vac = " [m>=w:VACUOUS]" if m >= w_max else ""
            bat.append((f"dh_m={m}_rand{vac}", m, "OPEN", cheap_coset_rep(dom, k, p, dh_sum(dom, p, A[:m]))))
    cl = [rnd.randrange(1, p) for _ in range(m_mid)]
    bat.append((f"dh_m={m_mid}_tuned", m_mid, "OPEN",
                cheap_coset_rep(dom, k, p, dh_sum(dom, p, A[:m_mid], cl))))
    # ---- RESONANT pole tuning: r0*mu_m coset = roots of x^m - r0^m (=> R = c*x^{m-1} monomial).
    #      Use 2-POWER m (guaranteed | p-1 since n=2^k | p-1): the sharpest resonance ALIGNED with
    #      the domain's 2-power coset lattice.  Span the open window and the vacuous edge. ----
    reson_ms = []
    mm = 2
    while mm <= min(n, 2*m_mid):
        reson_ms.append(mm); mm *= 2
    for m in reson_ms:
        rts = resonant_poles(dom, p, rnd, m)
        if len(rts) == m:
            vac = " [m>=w:VAC]" if m >= w_max else ""
            bat.append((f"reson_x^{m}-c{vac}", m, "RESON",
                        cheap_coset_rep(dom, k, p, dh_sum(dom, p, rts))))
    # ---- baseline: generic high-degree ----
    v = [rnd.randrange(p) for _ in range(n)]
    bat.append(("baseline_highdeg", n-1, "BASE", cheap_coset_rep(dom, k, p, v)))
    return bat

def d0_of(w):
    d = 1
    while d <= w: d *= 2
    return d

def poly_baseline(n, w):
    """Lambda0_poly = C(B, floor(B/2)), B = n/d0, d0 = least 2-power > w  (pure 2-power condensate)."""
    if w < 1: return 1, 0, 0
    d0 = d0_of(w)
    if n % d0 != 0:
        B = n // d0   # floor; near-capacity/non-divisible -> report anyway
    else:
        B = n // d0
    return comb(B, B//2), B, d0

# ---------------- per-cell sweep ----------------
def run_cell(n, k, pbits, seed=1):
    rho = k/n
    p = find_prime_1modn(n, 1 << pbits)
    a_J = round(sqrt(n*k))                       # CORRECTED Johnson agreement radius
    a_J_old = isqrt(n*(k-1))                      # the value the old code used (for contrast)
    gstar = (1 + log2(n)) / (2 * log2(p))
    wstar = gstar * n
    # covered strip-interior agreement window: [ceil(k + w*)+1 , a_J]
    a_lo = max(k+1, int(k + wstar) + 1)
    a_grid = list(range(a_lo, a_J + 1))
    width = len(a_grid)
    pr("#"*100)
    pr(f"# CELL n={n} k={k} rho={rho:.3f}  p~2^{log2(p):.1f}")
    pr(f"#   a_J = round(sqrt(nk)) = round(sqrt({n*k})) = {a_J}   "
       f"[old code isqrt(n(k-1)) = {a_J_old}; correction = +{a_J-a_J_old}]")
    pr(f"#   gamma* = {gstar:.4f}  w* = n*gamma* = {wstar:.2f}   "
       f"covered floor a >= k + w* = {k + wstar:.2f}")
    pr(f"#   STRIP-INTERIOR agreement window [k+w*+1 .. a_J] = {a_grid}  "
       f"=> WIDTH = {width} integers  {'(>=3 OK)' if width>=3 else '(<3 -- TOO NARROW)'}")
    m_mid = max(2, isqrt(n*k))
    pr(f"#   generic middle-m ~ sqrt(nk) = {m_mid}   (vacuous threshold m >= w=a-k; "
       f"at a=a_J, w={a_J-k}, so m_mid {'<' if m_mid < a_J-k else '>='} w -> "
       f"{'non-vacuous' if m_mid < a_J-k else 'VACUOUS (m>=w)'})")
    if width < 3:
        pr(f"#   *** WIDTH < 3: this cell is skipped for the sweep (report only). ***")
        pr("#"*100); return None
    pr("#"*100)
    rnd = random.Random(seed); dom = mu_n(n, p)
    bat = build_battery(dom, k, p, rnd, n, a_J)
    f1s = [[rnd.randrange(p) for _ in range(n)],
           cheap_coset_rep(dom, k, p, [rnd.randrange(p) for _ in range(n)])]
    # header
    hdr = "  {:<20}{:>3}{:>5}  ".format("generator", "m", "deg")
    for a in a_grid: hdr += f" |G|/Nb a={a:<2}"
    pr(hdr)
    worst = {a: dict(G=0, N=0, L0=0) for a in a_grid}
    worst_base = {a: dict(G=0, N=0) for a in a_grid}
    for name, m, kind, f2 in bat:
        d2 = poly_degree(dom, f2, p)
        res = gamma_nbar_sweep(dom, k, p, f1s, f2, a_grid)
        row = "  {:<20}{:>3}{:>5}  ".format(name[:20], m, d2)
        for a in a_grid:
            # best (non-blowup) over f1 pool
            bG = bN = 0; bL0 = 0; blow = False
            for r in res:
                ra = r[a]
                if ra['blow_tot'] or ra['blow_sp']:
                    blow = True; continue
                if ra['nGamma'] > bG: bG = ra['nGamma']
                if ra['Nbar'] > bN: bN = ra['Nbar']
                if ra['Lambda0'] and ra['Lambda0'] > bL0: bL0 = ra['Lambda0']
            cell = f"{bG:>3}/{bN:<3}" + ("*" if blow else " ")
            row += f" {cell:>9}"
            if kind in ("OPEN", "RESON"):
                worst[a]['G'] = max(worst[a]['G'], bG)
                worst[a]['N'] = max(worst[a]['N'], bN)
                worst[a]['L0'] = max(worst[a]['L0'], bL0)
            else:
                worst_base[a]['G'] = max(worst_base[a]['G'], bG)
                worst_base[a]['N'] = max(worst_base[a]['N'], bN)
        pr(row + f"  [{kind}]")
    pr("  " + "-"*96)
    # summary vs poly baseline
    pr("  {:<28}".format("WORST OPEN/RESON |Gamma|") + "".join(f"    {worst[a]['G']:>6}" for a in a_grid))
    pr("  {:<28}".format("WORST OPEN/RESON N-bar")   + "".join(f"    {worst[a]['N']:>6}" for a in a_grid))
    pr("  {:<28}".format("WORST OPEN/RESON Lambda0")  + "".join(f"    {worst[a]['L0']:>6}" for a in a_grid))
    pr("  {:<28}".format("baseline |Gamma|")          + "".join(f"    {worst_base[a]['G']:>6}" for a in a_grid))
    pbrow = "  {:<28}".format("poly Lambda0=C(B,B/2)")
    Brow  = "  {:<28}".format("  (B=n/d0, d0=lst2pow>w)")
    for a in a_grid:
        L0p, B, d0 = poly_baseline(n, a-k)
        pbrow += f"    {L0p:>6}"
        Brow  += f"   B={B},d0={d0}"
    pr(pbrow); pr(Brow)
    # verdict per cell
    anomaly = any(worst[a]['G'] > poly_baseline(n, a-k)[0] or worst[a]['N'] > poly_baseline(n, a-k)[0]
                  for a in a_grid)
    pr(f"  >>> CELL VERDICT: {'ANOMALY (open/reson exceeds poly baseline!) -- VERIFY 3 WAYS' if anomaly else 'NULL (all open/reson |Gamma|,N-bar <= poly baseline; no super-poly spike)'}")
    pr("")
    return dict(n=n, k=k, p=p, a_grid=a_grid, worst=worst, worst_base=worst_base, anomaly=anomaly)

def run_gas_probe(n, k, seed=1):
    """GAS-REGIME companion: at a MODEST prime (below the in-phase threshold) the objects are
    genuinely NONZERO, so the null 'resonant/middle-m never exceed the block-free baseline' is
    a real inequality, not vacuously 0.  Annealed-mean prime (E[N-bar]~O(1)) at a_J=round(sqrt(nk)).
    Reports max |Gamma|,N-bar over each generator class + the ratio to the block-free baseline."""
    from open_family_gamma import cell_prime
    a_J = round(sqrt(n*k)); a = min(a_J, k + 3)               # a modest agreement in-strip
    p = cell_prime(n, k, a, mult=3)
    rho = k/n
    pr("#"*100)
    pr(f"# GAS-PROBE n={n} k={k} a={a} (a_J={a_J})  p={p} (~2^{log2(p):.1f}, annealed-mean/gas-alive)")
    pr(f"#   nonzero-regime check: do RESONANT or MIDDLE-m generators exceed the BLOCK-FREE baseline?")
    pr("#"*100)
    rnd = random.Random(seed); dom = mu_n(n, p)
    bat = build_battery(dom, k, p, rnd, n, a_J)
    f1s = [[rnd.randrange(p) for _ in range(n)],
           cheap_coset_rep(dom, k, p, [rnd.randrange(p) for _ in range(n)])]
    classmax = {}
    pr("  {:<24}{:>3}  {:>8} {:>8} {:>8}".format("generator", "m", "|Gamma|", "N-bar", "Lambda0"))
    for name, m, kind, f2 in bat:
        res = gamma_nbar_sweep(dom, k, p, f1s, f2, [a])
        bG = bN = bL = 0; blow = False
        for r in res:
            ra = r[a]
            if ra['blow_tot'] or ra['blow_sp']: blow = True; continue
            bG = max(bG, ra['nGamma']); bN = max(bN, ra['Nbar'])
            if ra['Lambda0']: bL = max(bL, ra['Lambda0'])
        pr("  {:<24}{:>3}  {:>8} {:>8} {:>8}{}".format(name[:24], m, bG, bN, bL, "  *blowup(excl)" if blow else ""))
        base_kind = "BLOCKFREE" if name.startswith("blockfree") or kind == "BASE" else kind
        c = classmax.setdefault(kind, dict(G=0, N=0))
        c['G'] = max(c['G'], bG); c['N'] = max(c['N'], bN)
    bfG = classmax.get('OPEN', {}).get('G', 0); bfN = classmax.get('OPEN', {}).get('N', 0)
    reG = classmax.get('RESON', {}).get('G', 0); reN = classmax.get('RESON', {}).get('N', 0)
    baG = classmax.get('BASE', {}).get('G', 0)
    pr(f"  --- max |Gamma|: OPEN(incl block-free/dh)={bfG}  RESON={reG}  BASE={baG}")
    pr(f"  --- max N-bar : OPEN={bfN}  RESON={reN}")
    pr(f"  --- RESON/OPEN ratio: |Gamma| {reG}/{max(1,bfG)}={reG/max(1,bfG):.2f}  "
       f"N-bar {reN}/{max(1,bfN)}={reN/max(1,bfN):.2f}  "
       f"({'no enhancement (<=1)' if reG<=max(1,bfG) and reN<=max(1,bfN) else 'ENHANCEMENT >1 -- CHECK'})")
    pr("")
    return dict(n=n, k=k, a=a, p=p, reG=reG, bfG=bfG, reN=reN, bfN=bfN)

def main():
    t0 = time.time()
    pr("="*100)
    pr("PART A -- RESONANT MIDDLE-m STRIP-INTERIOR SWEEP  (corrected a_J = sqrt(nk); both |Gamma| & N-bar)")
    pr("  cells: pure 2-power n in {64,128}; k spanning the width check.  Large p => wide covered strip.")
    pr("  * marks a blowup (near-code carve-out, excluded from worst-case, translation-discharged).")
    pr("="*100)
    import sys as _sys
    heavy = "--heavy" in _sys.argv           # include the slow C(n,k)>250k cells
    results = []
    # p sized large so the covered strip interior is >=3 wide (w* small). pbits chosen per cell.
    cells = [
        (64, 2, 90),    # a_J=sqrt(128)=11;  w* small
        (64, 3, 96),    # a_J=sqrt(192)=14
        (128, 2, 130),  # a_J=sqrt(256)=16
    ]
    heavy_cells = [
        (64, 4, 110),   # a_J=sqrt(256)=16   C(64,4)=635k
        (128, 3, 170),  # a_J=sqrt(384)=20   C(128,3)=341k  (the review's headline corrected cell)
    ]
    for (n, k, pbits) in (cells + (heavy_cells if heavy else [])):
        if comb(n, k) > 250000:
            pr(f"# (cell n={n} k={k}: C(n,k)={comb(n,k):,} -- heavy; may take minutes)")
        r = run_cell(n, k, pbits)
        if r: results.append(r)
    # gas-regime probes (nonzero objects; resonant/middle-m vs block-free baseline)
    pr("="*100)
    pr("GAS-REGIME PROBES (nonzero-object companion to the in-phase null above)")
    pr("="*100)
    gas = []
    for (n, k) in [(32, 2), (32, 3), (48, 2), (64, 2)]:
        gas.append(run_gas_probe(n, k))
    pr("="*100)
    pr("PART A SUMMARY")
    for r in results:
        pr(f"  in-phase n={r['n']} k={r['k']}: "
           f"{'ANOMALY' if r['anomaly'] else 'NULL (no super-poly spike; consistent with C1)'}")
    for g in gas:
        enh = (g['reG'] > max(1, g['bfG'])) or (g['reN'] > max(1, g['bfN']))
        pr(f"  gas    n={g['n']} k={g['k']}: RESON vs block-free "
           f"{'ENHANCEMENT -- CHECK' if enh else 'no enhancement (resonant <= block-free)'}")
    pr(f"  [SCALE CAVEAT: n<=128 CANNOT separate poly(n) from O(1); licenses NOTHING asymptotic.]")
    pr(f"\n[total wall time {time.time()-t0:.1f}s]")

if __name__ == "__main__":
    main()
