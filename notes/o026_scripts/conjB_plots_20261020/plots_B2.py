#!/usr/bin/env python3
"""plots_B2.py -- Conjecture B at cell (16, 2), follow-up Q1-Q4 on the coefficient vectors c(T) in Z^8 of D(T) = e_1 e_4 - e_5.
Outputs: Q2_spikes.png, Q3_radial.png, Q4_zscore.png and the numbers printed (saved to plots_B2.out).  Runtime: a few minutes.
"""
import sys, os, math, itertools, cmath, random, time
from fractions import Fraction
from collections import Counter, defaultdict
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
import ns1011_squeezed_window as W
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__)); t0 = time.time()
def log(*a):
    print(*a); sys.stdout.flush()
N = 16; h = 8; t = 6

def esyms(pts):
    V = [W.mono(N, 0)]
    for s in pts:
        new = [W.zero(h) for _ in range(len(V) + 1)]
        for k, vk in enumerate(V):
            new[k + 1] = W.add(new[k + 1], vk); new[k] = W.sub(new[k], W.mulmono(N, vk, s))
        V = new
    tp = len(V) - 1
    return [[((-1) ** k) * x for x in V[tp - k]] for k in range(tp + 1)]

sets = [list(c) for c in itertools.combinations(range(N), t)]; X = len(sets)
Dv = []; E1 = []
for T in sets:
    e = esyms(T); Dv.append(W.sub(W.mul(e[1], e[4]), e[5])); E1.append(e[1])
C = np.array(Dv, dtype=np.int64); E = np.array(E1, dtype=np.int64)
nzC = np.any(C != 0, axis=1); nzE = np.any(E != 0, axis=1)
H = int(np.abs(C).max()); HE = int(np.abs(E).max())
normsC = np.sqrt((C ** 2).sum(axis=1))
log(f"|X| = {X}; D: exact zeros {int((~nzC).sum())}, H = max|c_i| = {H}, max|c|_2 = {normsC.max():.2f}, median |c|_2 (D != 0) = {np.median(normsC[nzC]):.2f}; e_1: exact zeros {int((~nzE).sum())}, H_E = {HE}")

# ------------------------------------------------------------------ Q1: the difference lattice
def lattice_basis(vectors):
    """HNF basis (rows) of the Z-span of the given integer vectors (0 is among them, so span = difference lattice)."""
    piv = {}
    def egcd(a, b):
        if b == 0: return (a, 1, 0)
        g, x, y = egcd(b, a % b); return (g, y, x - (a // b) * y)
    for v in map(list, vectors):
        v = list(v)
        for col in range(len(v)):
            if v[col] == 0: continue
            if col not in piv:
                if v[col] < 0: v = [-x for x in v]
                piv[col] = v; break
            pv = piv[col]; g, x, y = egcd(pv[col], v[col])
            newp = [x * a + y * b for a, b in zip(pv, v)]
            v = [(pv[col] // g) * b - (v[col] // g) * a for a, b in zip(pv, v)]
            piv[col] = newp
        # continue reducing the remainder only if nonzero (loop handles it)
    B = Matrix([piv[c] for c in sorted(piv)])
    return hermite_normal_form(B.T).T   # rows generate the row lattice of B; lower triangular

def analyse_lattice(vectors, name):
    B = lattice_basis(vectors)
    r = B.rank(); idx = abs(B.det()) if r == 8 else None
    S = smith_normal_form(B, domain=ZZ); inv = [S[i, i] for i in range(min(S.shape)) if S[i, i] != 0]
    log(f"[Q1] {name}: rank {r}, index [Z^8 : Lambda] = {idx}, invariant factors {inv}")
    Binv = B.inv()                      # rows of (B^-1)^T = columns of B^-1 generate the dual
    dual_gens = [[Binv[i, j] for i in range(8)] for j in range(8)]
    chars = []
    for y in dual_gens:
        k = 1
        for q in y: k = k * q.q // math.gcd(k, q.q)
        if k > 1: chars.append((k, [int((q * k) % k) for q in y]))
    log(f"[Q1] {name}: congruences <v, m> = 0 mod k from the dual generators: {chars}")
    # membership test closure
    Bn = np.array(B.tolist(), dtype=np.int64)
    return B, Bn, idx, chars

def in_lattice(Bn, m):
    m = np.array(m, dtype=np.int64).copy()
    for i in reversed(range(8)):
        p = Bn[i, i]
        if m[i] % p: return False
        m -= (m[i] // p) * Bn[i]
    return not m.any()

BC, BCn, idxC, charsC = analyse_lattice(C, "Lambda_C (minor)")
BE, BEn, idxE, charsE = analyse_lattice(E, "Lambda_E (linear e_1)")
assert all(in_lattice(BCn, c) for c in C[::97]) and all(in_lattice(BEn, c) for c in E[::97])

def dual_cosets(B):
    """all elements of Lambda^*/Z^8 as float vectors in [0,1)^8"""
    Binv = B.inv(); gens = [[Fraction(int(Binv[i, j].p), int(Binv[i, j].q)) for i in range(8)] for j in range(8)]
    seen = {tuple([Fraction(0)] * 8)}; frontier = [tuple([Fraction(0)] * 8)]
    while frontier:
        nxt = []
        for v in frontier:
            for g in gens:
                w = tuple((a + b) % 1 for a, b in zip(v, g))
                if w not in seen: seen.add(w); nxt.append(w)
        frontier = nxt
    return np.array([[float(x) for x in v] for v in seen])

cosC = dual_cosets(BC); cosE = dual_cosets(BE)
log(f"[Q1] |Lambda_C^*/Z^8| = {len(cosC)}, |Lambda_E^*/Z^8| = {len(cosE)}   ({time.time()-t0:.0f}s)")

# ------------------------------------------------------------------ Q2: spike geometry at p = 10177
def prim_roots_all(p):
    rng = random.Random(p)
    while True:
        g = rng.randrange(2, p - 1); w = pow(g, (p - 1) // 16, p)
        if pow(w, 8, p) == p - 1: return sorted(pow(w, k, p) for k in range(1, 16, 2))
def prim_root(p, want=None):
    if want is not None: assert pow(want, 8, p) == p - 1; return want
    return prim_roots_all(p)[0]
def residues(arr, p, w):
    pw = np.array([pow(w, i, p) for i in range(8)], dtype=np.int64); return ((arr % p) @ pw) % p
def torus_dist(theta, cos):
    best = np.full(len(theta), np.inf)
    for y in cos:
        d = theta - y; d -= np.round(d); best = np.minimum(best, np.sqrt((d * d).sum(axis=1)))
    return best

p = 10177; w = prim_root(p)
pw = np.array([pow(w, i, p) for i in range(8)], dtype=np.int64)
a = np.arange(p); theta = ((a[:, None] * pw[None, :]) % p) / p
rD = residues(C, p, w); rE = residues(E, p, w)
SD = np.abs(np.fft.fft(np.bincount(rD[nzC], minlength=p).astype(float))) / math.sqrt(X)
SE = np.abs(np.fft.fft(np.bincount(rE[nzE], minlength=p).astype(float))) / math.sqrt(X)
dC = torus_dist(theta, cosC); dE = torus_dist(theta, cosE)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].scatter(dC[1:], SD[1:], s=4, alpha=0.5); axes[0].set_xlabel('dist(theta(a), Lambda_C^*) in R^8/Z^8'); axes[0].set_ylabel('|S_D(a)|/sqrt|X|'); axes[0].set_title(f'Q2 minor, p = {p}, omega = {w}', fontsize=10)
axes[1].scatter(dE[1:], SE[1:], s=4, alpha=0.5, color='tab:orange'); axes[1].set_xlabel('dist(theta(a), Lambda_E^*)'); axes[1].set_ylabel('|S_e1(a)|/sqrt|X|'); axes[1].set_title('Q2 linear statistic', fontsize=10)
for ax in axes: ax.axhline(4, color='r', ls='--', lw=0.8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'Q2_spikes.png'), dpi=130); plt.close(fig)
spikes = [int(x) for x in np.where(SD[1:] > 4)[0] + 1]
orbits = []; seen = set()
for s in spikes:
    if s in seen: continue
    orb = sorted({(s * pow(w, k, p)) % p for k in range(16)}); seen |= set(orb); orbits.append(orb)
log(f"[Q2] p = {p}: quadratic spikes {len(spikes)} in {len(orbits)} orbits under multiplication by omega; corr(dist, |S_D|) = {np.corrcoef(dC[1:], SD[1:])[0,1]:.3f}; "
    f"mean dist of spikes {dC[spikes].mean():.3f} vs all {dC[1:].mean():.3f}; linear: spikes {int((SE[1:]>4).sum())}, corr {np.corrcoef(dE[1:], SE[1:])[0,1]:.3f}, mean dist of linear spikes {dE[1:][SE[1:]>4].mean():.3f}")
for orb in orbits:
    s = orb[0]; th = theta[s]; d = th[None, :] - cosC; d -= np.round(d); j = int(np.argmin((d * d).sum(axis=1)))
    log(f"[Q2]   orbit rep a = {s}: |S_D|/sqrt|X| = {SD[s]:.2f}, dist = {dC[s]:.3f}, nearest Lambda_C^* coset = {np.round(cosC[j], 3).tolist()}, offset = {np.round(d[j], 3).tolist()}")
nearest_frac = (dC[1:] < np.quantile(dC[1:], 0.05))
log(f"[Q2] among the 5% of a closest to Lambda_C^* (dist < {np.quantile(dC[1:], 0.05):.3f}): {int((SD[1:][nearest_frac] > 4).sum())} spikes of {len(spikes)}; mean |S_D| there {SD[1:][nearest_frac].mean():.2f} vs {SD[1:].mean():.2f} overall   ({time.time()-t0:.0f}s)")

# ------------------------------------------------------------------ Q3: short vectors of p_p, crystal test, radial profile
def lll(Bm, delta=0.99):
    Bm = [list(map(float, b)) for b in Bm]; n = len(Bm)
    def gs(B):
        Bs = []; mu = [[0.0] * n for _ in range(n)]
        for i in range(n):
            v = list(B[i])
            for j in range(i):
                mu[i][j] = sum(x * y for x, y in zip(B[i], Bs[j])) / sum(y * y for y in Bs[j])
                v = [x - mu[i][j] * y for x, y in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bint = [list(map(int, b)) for b in Bm]
    k = 1
    Bs, mu = gs(Bint)
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                Bint[k] = [x - q * y for x, y in zip(Bint[k], Bint[j])]; Bs, mu = gs(Bint)
        if sum(x * x for x in Bs[k]) >= (delta - mu[k][k - 1] ** 2) * sum(x * x for x in Bs[k - 1]): k += 1
        else:
            Bint[k], Bint[k - 1] = Bint[k - 1], Bint[k]; Bs, mu = gs(Bint); k = max(k - 1, 1)
    return Bint

def prime_ideal_basis(p, w):
    B = [[p] + [0] * 7]
    for i in range(1, 8):
        row = [0] * 8; row[0] = (-pow(w, i, p)) % p; row[i] = 1; B.append(row)
    return lll(B)

def enumerate_ball(Bint, R):
    """all lattice vectors with |v|_2 <= R (Fincke-Pohst on the given basis); returns list of integer vectors"""
    n = len(Bint); Bf = np.array(Bint, dtype=float)
    Bs = []; mu = np.zeros((n, n))
    for i in range(n):
        v = Bf[i].copy()
        for j in range(i):
            mu[i, j] = Bf[i] @ Bs[j] / (Bs[j] @ Bs[j]); v -= mu[i, j] * Bs[j]
        Bs.append(v)
    bb = np.array([v @ v for v in Bs]); out = []
    x = [0] * n
    def rec(i, rem, partial):
        c = -sum(x[j] * mu[j, i] for j in range(i + 1, n))
        half = math.sqrt(max(rem, 0) / bb[i])
        lo = math.ceil(c - half - 1e-9); hi = math.floor(c + half + 1e-9)
        for xi in range(lo, hi + 1):
            r2 = rem - (xi - c) ** 2 * bb[i]
            if r2 < -1e-9: continue
            x[i] = xi; v = partial + xi * Bf[i]
            if i == 0: out.append(np.round(v).astype(np.int64))
            else: rec(i - 1, r2, v)
        x[i] = 0
    rec(n - 1, R * R, np.zeros(n))
    return out

Dvals = Counter(tuple(c) for c in C)                       # exact values with multiplicities (0 included)
vals = np.array([list(k) for k in Dvals], dtype=np.int64); wts = np.array([Dvals[tuple(v)] for v in vals], dtype=np.int64)
log(f"[Q3] distinct exact values incl. 0: {len(vals)}")
# radial profile r(m) by |m|_2 over all ordered pairs of distinct values
bins = np.arange(0, 60.5, 0.5); prof = np.zeros(len(bins) - 1)
for i in range(len(vals)):
    d = vals - vals[i]; nm = np.sqrt((d * d).sum(axis=1)); wt = wts * wts[i]; wt[i] = 0
    prof += np.histogram(nm, bins=bins, weights=wt)[0]
log(f"[Q3] pair mass total {prof.sum():.0f} (= |X|^2 - sum mult^2 = {X*X - int((wts*wts).sum())}); |m|_2 of pairs: 10% / 50% / 90% quantiles at "
    f"{bins[np.searchsorted(np.cumsum(prof)/prof.sum(), 0.1)]:.1f} / {bins[np.searchsorted(np.cumsum(prof)/prof.sum(), 0.5)]:.1f} / {bins[np.searchsorted(np.cumsum(prof)/prof.sum(), 0.9)]:.1f}   ({time.time()-t0:.0f}s)")
table = []; coll113 = None
for p, w0 in ((257, 2), (193, 3), (113, None), (10177, None)):
    w = prim_root(p, w0); Bp = prime_ideal_basis(p, w)
    lam1 = min(math.sqrt(sum(x * x for x in b)) for b in Bp)
    Rcap = min(normsC.max(), (1.5e5 * p / 4.06) ** (1 / 8))
    pts = enumerate_ball(Bp, Rcap)
    pts = [v for v in pts if v.any()]
    lam1 = min(math.sqrt(float(v @ v)) for v in pts) if pts else lam1
    inL = [v for v in pts if in_lattice(BCn, v)]
    rp = residues(C, p, w); acc = int(((rp == 0) & nzC).sum())
    # collisions: pairs of distinct values with equal residue
    rv = residues(vals, p, w); groups = defaultdict(list)
    for i, r in enumerate(rv): groups[int(r)].append(i)
    coll_pairs = 0; coll_norms = []; coll_in_ball = 0
    for g in groups.values():
        for i, j in itertools.combinations(g, 2):
            coll_pairs += 2 * int(wts[i] * wts[j]); nm = math.sqrt(float(((vals[i] - vals[j]) ** 2).sum())); coll_norms += [nm] * int(wts[i] * wts[j])
            if nm <= Rcap + 1e-9: coll_in_ball += 1
    if p == 113: coll113 = coll_norms
    fracC = float((normsC[nzC] <= Rcap).mean())
    shortest_inL = min((math.sqrt(float(v @ v)) for v in inL), default=float('nan'))
    table.append((p, w, lam1, Rcap, len(pts), len(inL), shortest_inL, acc, coll_pairs, prof.sum() / p, coll_in_ball, fracC))
    log(f"[Q3] p = {p} (omega = {w}): lambda_1(p_p) = {lam1:.2f}; ball radius {Rcap:.2f} (covers {100*fracC:.0f}% of the nonzero c(T)): {len(pts)} nonzero vectors of p_p, of which in Lambda_C: {len(inL)} (shortest {shortest_inL:.2f}); "
        f"accidents {acc}; colliding ordered pairs of distinct values {coll_pairs} vs random {prof.sum()/p:.0f} (ratio {coll_pairs/(prof.sum()/p):.2f}); distinct colliding differences inside the ball {coll_in_ball}")
    if inL[:5]: log(f"[Q3]   shortest vectors of p_p in Lambda_C: {[v.tolist() for v in sorted(inL, key=lambda v: int(v@v))[:4]]}")
    else: log(f"[Q3]   no vector of p_p inside Lambda_C within the ball; shortest vectors of p_p: {[v.tolist() for v in sorted(pts, key=lambda v: int(v@v))[:3]]}")
fig, ax = plt.subplots(figsize=(11, 5))
ax.bar(bins[:-1], prof / prof.sum(), width=0.5, align='edge', color='tab:gray', alpha=0.7, label='pair mass r(m) by |m|_2 (all pairs)')
if coll113:
    hc = np.histogram(coll113, bins=bins)[0]; ax.bar(bins[:-1], hc / max(hc.sum(), 1), width=0.5, align='edge', color='tab:purple', alpha=0.5, label=f'colliding differences at 113 ({len(coll113)})')
cols = {257: 'tab:green', 193: 'tab:blue', 113: 'tab:purple', 10177: 'tab:red'}
for (p, w, lam1, *_ ) in table: ax.axvline(lam1, color=cols[p], ls='--', label=f'lambda_1(p_{p}) = {lam1:.2f}')
ax.set_xlabel('|m|_2'); ax.set_ylabel('fraction'); ax.set_title('Q3: radial profile of the difference mass and the shortest vectors of the prime ideals', fontsize=10); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'Q3_radial.png'), dpi=130); plt.close(fig)

# ------------------------------------------------------------------ Q4: accident z-scores for all p = 1 mod 16 below 1e5
def primes_1mod16(hi):
    sieve = bytearray([1]) * (hi + 1); sieve[0:2] = b'\x00\x00'
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [p for p in range(17, hi + 1, 16) if sieve[p]]
ps = primes_1mod16(100000); Xp = int(nzC.sum()); Cn = C[nzC]
zs = []; wmins = []; v2s = []; accs = []
for p in ps:
    w = prim_root(p); r = residues(Cn, p, w); A = int((r == 0).sum()); mu = Xp / p
    zs.append((A - mu) / math.sqrt(mu)); wmins.append(w); v2s.append(((p - 1) & -(p - 1)).bit_length() - 1); accs.append(A)
zs = np.array(zs); wmins = np.array(wmins); v2s = np.array(v2s); ps = np.array(ps)
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
sc = axes[0].scatter(ps, zs, c=np.log2(wmins), s=8, cmap='viridis'); plt.colorbar(sc, ax=axes[0], label='log2 omega_min(p)')
axes[0].axhline(0, color='k', lw=0.6); axes[0].set_xlabel('p'); axes[0].set_ylabel('(A(p) - |X|/p)/sqrt(|X|/p)'); axes[0].set_title(f'Q4: accident z-score, {len(ps)} primes = 1 mod 16 below 1e5', fontsize=10)
sc2 = axes[1].scatter(ps, zs, c=v2s, s=8, cmap='plasma'); plt.colorbar(sc2, ax=axes[1], label='v_2(p - 1)')
axes[1].axhline(0, color='k', lw=0.6); axes[1].set_xlabel('p'); axes[1].set_title('same, coloured by the 2-adic valuation of p - 1', fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'Q4_zscore.png'), dpi=130); plt.close(fig)
log(f"[Q4] {len(ps)} primes; overall mean z = {zs.mean():.3f}, sd = {zs.std():.3f}; fraction with z < -3: {(zs < -3).mean():.3f}, z > 3: {(zs > 3).mean():.3f}")
for v in sorted(set(v2s.tolist())):
    m = v2s == v; log(f"[Q4]   v_2(p-1) = {v}: {int(m.sum())} primes, mean z {zs[m].mean():+.3f}, min {zs[m].min():+.2f}, zero-accident primes {int((np.array(accs)[m] == 0).sum())}")
for lo, hi_ in ((2, 3), (3, 6), (6, 20), (20, 100), (100, 10**6)):
    m = (wmins >= lo) & (wmins < hi_)
    if m.any(): log(f"[Q4]   omega_min in [{lo}, {hi_}): {int(m.sum())} primes, mean z {zs[m].mean():+.3f}")
small = ps < 2000
log(f"[Q4]   p < 2000: {int(small.sum())} primes, mean z {zs[small].mean():+.3f}; p >= 2000: mean z {zs[~small].mean():+.3f}; "
    f"zero-accident primes: {[int(q) for q in ps[np.array(accs) == 0]][:30]}")
log(f"[Q4]   corr(z, log2 omega_min) = {np.corrcoef(zs, np.log2(wmins))[0,1]:+.3f}; corr(z, v_2(p-1)) = {np.corrcoef(zs, v2s)[0,1]:+.3f}; corr(z, log p) = {np.corrcoef(zs, np.log(ps))[0,1]:+.3f}")
log(f"done in {time.time()-t0:.0f}s")
