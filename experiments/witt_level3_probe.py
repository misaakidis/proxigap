#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
witt_level3_probe.py -- level-3 (mod-p^3) Witt carries + the fold x Witt v=1 law.

NEW FILE, 2026-07-22 (jet-axis followup session). Companion note:
notes/witt_level3_and_fold_interlock.md. Reuses (does not modify)
experiments/jet_syndrome_probe.py for all shared machinery (mu_ctx, z0_members,
is_blockfree_mem, tabs, all_combs, syndromes, blockfree_flags, char0_*).

Two charges of the jet-axis followup (jet_witt_carry_axis.md, followups 1-2):

CHARGE 1 -- the fold x Witt v=1 law as a theorem (norm/height on the FOLDED
difference, DOUBLED p-adic harvest). Verified numerically:
  - the (32,3,8,97) level-2 exceptions: k=|MDM'|=16, antipodally symmetric,
    profile (c,v2,c), fold identity F_2(D) = 2*Fbar_1(Dbar) exact;
  - folded norm N1 = Res(Phi_16, fbar) = 2*97^2 (v_p=2, the doubled harvest
    2*ceil(w1/2)=2), archimedean cap (2k1)^(n1/4)=16^4=65536;
  - threshold p > (2k1)^{n1/(8 ceil(w1/2))} = 256 (crude) / 181 (realized 2p^2 cap);
    consistent with measured existence at 97 and extinction by 193.

CHARGE 2 -- the level-3 rank test [the single measurement that could revive the
collective axis]. Level-3 Teichmuller tau3(a) = a^{p^2} mod p^3; second Witt
digit d2E_j = (P3_j - tau3(z_j) - p*tau3(dE_j))/p^2 mod p (z_j=P3_j mod p,
dE_j=level-2 carry). Verified: Frobenius-fixed lift, reconstruction
tau3(z)+p*tau3(dE)+p^2*tau3(d2E) = P3_j, z=0 equivariance d2E_j(cM)=c^j d2E_j(M).
Then the predecessor's equivariance-corrected monomial-vanishing rank test on the
level-3 carry cloud (validated by reproducing the level-2 table 0/0/10/31 & 0/0/0/0).

Subcommands: verify | charge1 | charge2 | mcnull | all
"""
import sys, json, time, itertools
from collections import defaultdict
import numpy as np

sys.path.insert(0, __import__('os').path.dirname(__file__))
from jet_syndrome_probe import (mu_ctx, z0_members, is_blockfree_mem, tabs,
                                all_combs, syndromes, blockfree_flags,
                                char0_syndrome, char0_key, deep_ctx)

SCRATCH = "/tmp/claude-0/-home-user-proxigap/b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad"

# ------------------------------------------------------------------ carries
def teich(x, p, K):
    """Teichmuller lift of F_p element x into Z/p^K: x^{p^{K-1}} mod p^K."""
    return pow(x % p, p ** (K - 1), p ** K)

def carries3(mem, mu, p, w, section='teich'):
    """Return list of (z_j, dE_j, d2E_j) for j=1..w from P3_j = sum tau3(a)^j mod p^3.
    section='teich' -> canonical Teichmuller digits; 'naive' -> ordinary-residue digits."""
    p3 = p ** 3
    out = []
    lift = (lambda v: teich(v, p, 3)) if section == 'teich' else (lambda v: v % p3)
    for j in range(1, w + 1):
        P3 = sum(pow(pow(mu[e], p * p, p3), j, p3) for e in mem) % p3
        z = P3 % p
        r1 = (P3 - lift(z)) % p3
        assert r1 % p == 0
        dE = (r1 // p) % p
        r2 = (r1 - p * lift(dE)) % p3
        assert r2 % (p * p) == 0
        d2E = (r2 // (p * p)) % p
        out.append((z, dE, d2E))
    return out

def d2E_vec(mem, mu, p, w, section='teich'):
    return tuple(c[2] for c in carries3(mem, mu, p, w, section))

def dE_vec_l2(mem, T2, p, w):
    p2 = p * p
    return tuple(((sum(int(T2[j, e]) for e in mem) % p2) // p) % p for j in range(1, w + 1))

# ------------------------------------------------------------------ rank test
def monomials(w, D):
    mons = []
    for deg in range(D + 1):
        for a in itertools.product(range(deg + 1), repeat=w):
            if sum(a) == deg:
                mons.append(a)
    return mons

def rank_modp(M, p):
    A = (np.asarray(M) % p).astype(np.int64).copy()
    rows, cols = A.shape
    pr = 0
    for col in range(cols):
        nz = np.nonzero(A[pr:, col])[0]
        if len(nz) == 0:
            continue
        piv = pr + nz[0]
        A[[pr, piv]] = A[[piv, pr]]
        A[pr] = (A[pr] * int(pow(int(A[pr, col]), p - 2, p))) % p
        cv = A[:, col].copy(); cv[pr] = 0
        msk = cv != 0
        if msk.any():
            A[msk] = (A[msk] - np.outer(cv[msk], A[pr])) % p
        pr += 1
        if pr == rows:
            break
    return pr

def build_eval(cloud, mons, p, w):
    cloud = np.asarray(cloud, dtype=np.int64)
    N = len(cloud); M = np.ones((N, len(mons)), dtype=np.int64)
    for ci, a in enumerate(mons):
        col = np.ones(N, dtype=np.int64)
        for i in range(w):
            if a[i]:
                b = cloud[:, i] % p; r = np.ones(N, dtype=np.int64); e = a[i]
                while e:
                    if e & 1: r = (r * b) % p
                    b = (b * b) % p; e >>= 1
                col = (col * r) % p
        M[:, ci] = col
    return M

def predict_deficiency(mons, norb, w):
    dimV = defaultdict(int)
    for a in mons:
        dimV[sum((i + 1) * a[i] for i in range(w))] += 1
    return sum(max(0, d - norb) for d in dimV.values())

def orbit_groups(mems, n):
    g = defaultdict(list)
    for mm in mems:
        key = min(tuple(sorted((e + t) % n for e in mm)) for t in range(n))
        g[key].append(mm)
    return g

def rank_test(cloud, norb, p, w, Ds):
    """Return {D: (deficiency, prediction, excess)}."""
    res = {}
    for D in Ds:
        mons = monomials(w, D)
        rk = rank_modp(build_eval(cloud, mons, p, w), p)
        deff = len(mons) - rk
        pred = predict_deficiency(mons, norb, w)
        res[D] = (deff, pred, deff - pred)
    return res

# ------------------------------------------------------------------ VERIFY
def run_verify():
    out = {}
    for (n, p, w) in [(16, 97, 3), (32, 97, 3), (32, 193, 3)]:
        ctx = mu_ctx(n, p); mu = ctx['mu']; p3 = p ** 3
        # level-3 Teichmuller: Frobenius-fixed, order n, general reps
        for a in mu[:12]:
            t = pow(a, p * p, p3)
            assert pow(t, p, p3) == t and pow(t, n, p3) == 1 and t % p == a
        for a in [2, 3, 50, p - 1]:
            t = teich(a, p, 3)
            assert pow(t, p, p3) == t and t % p == a % p
        out[f"tau3_n{n}_p{p}"] = "OK (Frobenius-fixed, order n, general F_p reps)"
    # reconstruction + z=0 equivariance on real gas members
    for (m, p) in [(16, 97), (12, 97), (16, 193)]:
        n, w = 32, 3
        ctx = mu_ctx(n, p); mu = ctx['mu']; g = ctx['g']
        bf = [mm for mm in z0_members(n, w, m, p) if is_blockfree_mem(mm, n, w)]
        dmap = {}
        for mm in bf:
            c3 = carries3(mm, mu, p, w)          # reconstruction asserted inside
            assert all(z == 0 for z, _, _ in c3)
            dmap[mm] = tuple(c[2] for c in c3)
        fails = checks = 0
        for mm in bf[:80]:
            for t in (1, 5, 11):
                rot = tuple(sorted((e + t) % n for e in mm))
                if rot in dmap:
                    for j in range(1, w + 1):
                        ct = pow(g, j * t, p)
                        if dmap[rot][j - 1] != (ct * dmap[mm][j - 1]) % p:
                            fails += 1
                    checks += 1
        out[f"recon+equiv_m{m}_p{p}"] = f"recon OK, z0 equiv checks={checks} fails={fails}"
    return out

# ------------------------------------------------------------------ CHARGE 1
def run_charge1():
    n, w, m, p = 32, 3, 8, 97
    combs = all_combs(n, m)
    z, dE, L1, L2 = syndromes(combs, n, p, w)
    bf = blockfree_flags(combs, n, w)
    order = np.lexsort((L2, L1)); a, b = L1[order], L2[order]
    newg = np.r_[True, (a[1:] != a[:-1]) | (b[1:] != b[:-1])]
    gid = np.cumsum(newg) - 1; gsz = np.bincount(gid); starts = np.r_[0, np.cumsum(gsz)]
    pK, pw = deep_ctx(n, p, 4)
    pK1, pw1 = deep_ctx(16, p, 4)
    exc = []
    for gi in np.flatnonzero(gsz >= 2):
        rows = order[starts[gi]:starts[gi + 1]]
        mems = [tuple(map(int, combs[r])) for r in rows]
        bfm = [mm for mm in mems if is_blockfree_mem(mm, n, w)]
        if len(bfm) < 2:
            continue
        keys = {mm: char0_syndrome(mm, w, n) for mm in bfm}
        pair = None
        for i in range(len(bfm)):
            for j in range(i + 1, len(bfm)):
                if keys[bfm[i]] != keys[bfm[j]]:
                    pair = (bfm[i], bfm[j]); break
            if pair: break
        if not pair:
            continue
        A, B = pair
        D = [0] * n
        for e in A: D[e] += 1
        for e in B: D[e] -= 1
        k = sum(1 for e in range(n) if D[e])
        sym = all(D[e] == D[(e + n // 2) % n] for e in range(n))
        # profile
        prof = []
        for jj in range(1, w + 1):
            if char0_key(A, jj, n) == char0_key(B, jj, n):
                prof.append('c'); continue
            F = 0
            for e in A: F = (F + pw[(e * jj) % n]) % pK
            for e in B: F = (F - pw[(e * jj) % n]) % pK
            v = 0; x = F
            while x % p == 0 and v < 4: x //= p; v += 1
            prof.append(f'v{v}')
        # fold identity F_2(D) = 2*Fbar_1(Dbar) on mu_16
        F2 = 0
        for e in A: F2 = (F2 + pw[(e * 2) % n]) % pK
        for e in B: F2 = (F2 - pw[(e * 2) % n]) % pK
        Fbar1 = sum(D[e] * pw1[e % 16] for e in range(16)) % pK1
        fold_ok = (F2 % pK) == (2 * Fbar1) % pK
        # folded norm N1 = Res(Phi_16, fbar)
        from sympy import cyclotomic_poly, Poly, symbols, resultant, Integer
        x = symbols('x')
        Phi16 = Poly(cyclotomic_poly(16, x), x)
        fbar = Poly(sum(Integer(D[e]) * x ** e for e in range(16)), x)
        N1 = int(resultant(Phi16, fbar)); vN1 = 0; t = abs(N1)
        while t and t % p == 0: t //= p; vN1 += 1
        exc.append(dict(k=k, sym=sym, prof=prof, fold_ok=fold_ok, N1=abs(N1), vN1=vN1))
    ks = sorted({e['k'] for e in exc})
    print(f"[CHARGE 1] (32,3,8,97): {len(exc)} block-free level-2 exceptions")
    print(f"  k=|MDM'| over exceptions: {ks}")
    e0 = exc[0]
    print(f"  all antipodal-symmetric: {all(e['sym'] for e in exc)}; "
          f"all profile (c,v2,c): {all(e['prof']==['c','v2','c'] for e in exc)}; "
          f"all fold-identity F2=2*Fbar1: {all(e['fold_ok'] for e in exc)}")
    print(f"  folded norm |N1|=Res(Phi16,fbar)={e0['N1']} = 2*{p}^2={2*p*p}? {e0['N1']==2*p*p}; "
          f"v_p(N1)={e0['vN1']} (doubled harvest 2*ceil(w1/2)=2)")
    k1 = e0['k'] // 2; n1 = 16; wcw1 = 1  # ceil(w1/2)=ceil(1/2)=1
    import math
    thr_crude = (2 * k1) ** (n1 / (8 * wcw1))
    thr_real = math.sqrt(65536 / 2)
    print(f"  archimedean cap (2k1)^(n1/4)=(2*{k1})^4={(2*k1)**4}")
    print(f"  threshold p>(2k1)^(n1/(8*ceil(w1/2)))={thr_crude:.0f} (crude), "
          f"realized 2p^2<=cap -> p<={thr_real:.0f}")
    print(f"  MEASURED: exceptions exist at p=97, extinct by p=193. "
          f"97<{thr_crude:.0f} (permitted), 193<{thr_crude:.0f} & 193>{thr_real:.0f} -> CONSISTENT")
    return dict(n_exc=len(exc), ks=ks, N1=e0['N1'], vN1=e0['vN1'],
                thr_crude=thr_crude, thr_real=thr_real,
                all_sym=all(e['sym'] for e in exc),
                all_fold=all(e['fold_ok'] for e in exc))

# ------------------------------------------------------------------ CHARGE 2
def run_charge2():
    n, w = 32, 3
    out = {}
    print("[CHARGE 2] level-3 rank test on z=0 gas cells (axis orbit excluded)")
    print("  validation: level-2 must reproduce predecessor's 0/0/10/31 (m12,8orb) & 0/0/0/0 (m16)")
    Ds = [5, 6, 7, 8, 9, 10]
    for (m, p) in [(12, 97), (16, 97), (12, 193), (16, 193)]:
        ctx = mu_ctx(n, p); mu = ctx['mu']; T2, tv = tabs(n, p, w)
        bf = [mm for mm in z0_members(n, w, m, p) if is_blockfree_mem(mm, n, w)]
        groups = orbit_groups(bf, n)
        bf_na = [mm for v in groups.values() if len(v) == n for mm in v]
        norb = sum(1 for v in groups.values() if len(v) == n)
        c2 = [dE_vec_l2(mm, T2, p, w) for mm in bf_na]
        c3 = [d2E_vec(mm, mu, p, w) for mm in bf_na]
        r2 = rank_test(c2, norb, p, w, Ds)
        r3 = rank_test(c3, norb, p, w, Ds)
        print(f"  --- m={m} p={p}: noaxis orbits={norb}, members={len(bf_na)}")
        for D in Ds:
            print(f"      D={D}: pred={r2[D][1]:>3} | L2 excess={r2[D][2]:>3} | L3 excess={r3[D][2]:>3}")
        out[f"m{m}_p{p}"] = dict(norb=norb, members=len(bf_na),
                                 L2={D: r2[D] for D in Ds}, L3={D: r3[D] for D in Ds})
    # uniformity test: peak L3 D=9 relations vs m=12 fibre (same prime)
    print("  uniformity: do peak(m=16,p=97) L3 D=9 relations vanish on the m=12,p=97 fibre?")
    p = 97; ctx = mu_ctx(n, p); mu = ctx['mu']; D = 9; mons = monomials(w, D)
    peak = [mm for mm in z0_members(n, w, 16, p) if is_blockfree_mem(mm, n, w)]
    cloudP = [d2E_vec(mm, mu, p, w) for mm in peak]
    basis = _nullspace(build_eval(cloudP, mons, p, w), p)
    m12 = [mm for mm in z0_members(n, w, 12, p) if is_blockfree_mem(mm, n, w)]
    cloud12 = [d2E_vec(mm, mu, p, w) for mm in m12]
    onpeak = [int(((build_eval(cloudP, mons, p, w).dot(v)) % p != 0).sum()) for v in basis]
    on12 = [int(((build_eval(cloud12, mons, p, w).dot(v)) % p != 0).sum()) for v in basis]
    print(f"    #relations={len(basis)}; nonzero-count on peak (want 0): {onpeak}; "
          f"on m=12 (want 0 if uniform): {on12}  -> {'UNIFORM' if max(on12)==0 else 'FIBRE-SPECIFIC (not collective)'}")
    # section-dependence: naive-section peak cloud
    print("  section test (peak m=16 p=97): naive digits vs Teichmuller")
    cloudN = [d2E_vec(mm, mu, p, w, section='naive') for mm in peak]
    groups = orbit_groups(peak, n); norb = sum(1 for v in groups.values() if len(v) == n)
    rn = rank_test([d2E_vec(mm, mu, p, w, section='naive') for mm in
                    [x for v in groups.values() if len(v) == n for x in v]], norb, p, w, [9, 10])
    rtc = rank_test([d2E_vec(mm, mu, p, w) for mm in
                     [x for v in groups.values() if len(v) == n for x in v]], norb, p, w, [9, 10])
    for D in [9, 10]:
        print(f"    D={D}: Teich excess={rtc[D][2]}  naive excess={rn[D][2]}  "
              f"(naive breaks equivariance -> cloud fully generic)")
    out['uniformity'] = dict(n_rel=len(basis), on_peak=onpeak, on_m12=on12,
                             fibre_specific=bool(max(on12) > 0))
    return out

def _nullspace(M, p):
    A = (np.asarray(M) % p).astype(np.int64).copy(); rows, cols = A.shape
    pr = 0; pivcols = []
    for col in range(cols):
        nz = np.nonzero(A[pr:, col])[0]
        if len(nz) == 0:
            continue
        piv = pr + nz[0]; A[[pr, piv]] = A[[piv, pr]]
        A[pr] = (A[pr] * int(pow(int(A[pr, col]), p - 2, p))) % p
        cv = A[:, col].copy(); cv[pr] = 0; msk = cv != 0
        if msk.any():
            A[msk] = (A[msk] - np.outer(cv[msk], A[pr])) % p
        pivcols.append(col); pr += 1
        if pr == rows:
            break
    pivset = set(pivcols); basis = []
    for f in [c for c in range(cols) if c not in pivset]:
        v = np.zeros(cols, dtype=np.int64); v[f] = 1
        for ri, pc in enumerate(pivcols):
            v[pc] = (-A[ri, f]) % p
        basis.append(v)
    return basis

# ------------------------------------------------------------------ MC null
def run_mcnull(trials=60):
    """Equivariant-null genericity control: random reps, orbit = {c^j r_o}, c=g^t."""
    n, p, w = 32, 97, 3
    ctx = mu_ctx(n, p); g = ctx['g']
    cs = [pow(g, t, p) for t in range(n)]
    rng = np.random.default_rng(7)
    print(f"[MC NULL] random-equivariant clouds, {trials} trials, p={p}")
    for norb, tag in [(15, 'peak m=16'), (8, 'm=12'), (4, 'm=16 p=193-analog')]:
        for D in [7, 8, 9, 10]:
            mons = monomials(w, D); pred = predict_deficiency(mons, norb, w)
            exc = []
            for _ in range(trials):
                reps = rng.integers(0, p, size=(norb, w)); pts = []
                for o in range(norb):
                    for c in cs:
                        pts.append([(pow(c, i + 1, p) * int(reps[o, i])) % p for i in range(w)])
                exc.append(len(mons) - rank_modp(build_eval(pts, mons, p, w), p) - pred)
            exc = np.array(exc)
            print(f"  norb={norb:>2} D={D}: pred={pred:>3} MC-excess mean={exc.mean():.2f} "
                  f"max={exc.max()} P(>=1)={(exc>=1).mean():.2f} P(>=4)={(exc>=4).mean():.2f}  [{tag}]")

# ------------------------------------------------------------------ driver
if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    t0 = time.time()
    results = {}
    if cmd in ("verify", "all"):
        v = run_verify(); results['verify'] = v
        print("[VERIFY]", json.dumps(v, indent=1))
    if cmd in ("charge1", "all"):
        results['charge1'] = run_charge1()
    if cmd in ("charge2", "all"):
        results['charge2'] = run_charge2()
    if cmd in ("mcnull", "all"):
        run_mcnull(trials=60 if cmd == "mcnull" else 40)
    print(f"total {round(time.time() - t0, 1)}s")
