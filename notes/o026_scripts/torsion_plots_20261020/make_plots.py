"""make_plots.py -- PNGs for T1-T4 from the saved samples (T12_N*.npz, T3_N*.npz, T4_N*.npz). Runtime: seconds."""
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SURF = '#fcfcfb'; INK = '#0b0b0b'; INK2 = '#52514e'; MUTED = '#898781'; GRID = '#e1e0d9'; AXIS = '#c3c2b7'
CAT = ['#2a78d6', '#eb6834', '#1baf7a']                      # validated all-pairs (light)
RAMP = ['#86b6ef', '#5598e7', '#2a78d6', '#1c5cab', '#104281']  # ordinal, validated
NS = [16, 32, 64, 128, 256]
plt.rcParams.update({'figure.facecolor': SURF, 'axes.facecolor': SURF, 'savefig.facecolor': SURF, 'text.color': INK,
                     'axes.labelcolor': INK2, 'axes.edgecolor': AXIS, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': 0.6, 'axes.axisbelow': True,
                     'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.titlesize': 10, 'axes.titlecolor': INK,
                     'axes.spines.top': False, 'axes.spines.right': False, 'lines.linewidth': 1.3, 'legend.frameon': False})
D12 = {N: np.load(f'T12_N{N}.npz') for N in NS}

# ---------------------------------------------------------------- T1a: histograms of the height per degree
fig, axs = plt.subplots(1, 5, figsize=(15, 3.1), constrained_layout=True)
for ax, N, col in zip(axs, NS, RAMP):
    d = D12[N]; n = N // 2; G = d['logN'] / n
    S = d['L'][:, 0]
    ax.hist(G, bins=40, color=col, edgecolor=SURF, linewidth=0.4)
    ax.axvline(G.mean(), color=INK, lw=1.0, ls='--')
    ax.set_title(f'N = {N}  ({len(G)} sets)\nmean {G.mean():.2f}, sd {G.std():.2f}  (one emb. sd {S.std():.2f})', fontsize=8.5)
    ax.set_xlabel('(1/n) log2 |N(D(T))|  [bits/degree]')
axs[0].set_ylabel('error sets')
fig.suptitle('T1  Height per degree of the window minor D(T) = e_j e_j\' - e_{j-1} e_{j\'+1},  (j, j\') = (N/4 - 3, N/4),  t = N/2 - 2', color=INK, fontsize=10)
fig.savefig('T1_height_hist.png', dpi=150); plt.close(fig)

# ---------------------------------------------------------------- T1b: concentration
stdG = np.array([(D12[N]['logN'] / (N // 2)).std() for N in NS])
meanG = np.array([(D12[N]['logN'] / (N // 2)).mean() for N in NS])
stdS = np.array([D12[N]['L'][:, 0].std() for N in NS])
indep = stdS / np.sqrt([N // 4 for N in NS])
fig, axs = plt.subplots(1, 2, figsize=(10, 3.4), constrained_layout=True)
ax = axs[0]
ax.plot(NS, stdS, marker='o', ms=5, color=CAT[1], label='one embedding: std of log2|sigma_1 D(T)|')
ax.plot(NS, indep, marker='s', ms=5, color=CAT[2], label='independent embeddings: std(one) / sqrt(n/2)')
ax.plot(NS, stdG, marker='o', ms=5, color=CAT[0], label='Galois average: std of (1/n) log2|N(D(T))|')
ax.set_xscale('log', base=2); ax.set_yscale('log', base=2); ax.set_xticks(NS); ax.set_xticklabels(NS)
ax.set_xlabel('N'); ax.set_ylabel('standard deviation over T  [bits]'); ax.legend(fontsize=7.5, loc='upper left')
ax.set_title('Spread: the Galois average beats independence')
ax = axs[1]
rel = stdG / meanG
ax.plot(NS[1:], rel[1:], marker='o', ms=5, color=CAT[0])
b = np.polyfit(np.log2(NS[1:]), np.log2(rel[1:]), 1)
ax.plot(NS[1:], 2 ** np.polyval(b, np.log2(NS[1:])), color=MUTED, ls='--', lw=1.0)
ax.text(NS[2], rel[2] * 1.25, f'fit slope {b[0]:.2f}', color=INK2, fontsize=8)
for N, r, ne in zip(NS[1:], rel[1:], (stdS[1:] / stdG[1:]) ** 2 / np.array([N // 4 for N in NS[1:]])):
    ax.annotate(f'n_eff = {ne:.2f}·n/2', (N, r), textcoords='offset points', xytext=(4, 4), fontsize=7, color=INK2)
ax.set_xscale('log', base=2); ax.set_yscale('log', base=2); ax.set_xticks(NS[1:]); ax.set_xticklabels(NS[1:])
ax.set_xlabel('N'); ax.set_ylabel('relative spread  std / mean'); ax.set_title('Relative concentration of the height per degree')
fig.savefig('T1_concentration.png', dpi=150); plt.close(fig)

# ---------------------------------------------------------------- T1c: embedding profiles for three error sets per N
fig, axs = plt.subplots(1, 5, figsize=(13, 2.9), constrained_layout=True)
rng = np.random.default_rng(3)
for ax, N in zip(axs, NS):
    d = D12[N]; L = d['L']; ks = np.arange(1, N // 2, 2)
    pick = rng.choice(len(L), 3, replace=False)
    for si, (c, i) in enumerate(zip(CAT, pick)):
        ax.plot(ks / N, L[i], marker='o', ms=3, lw=0.8, color=c, label=f'error set {si + 1}')
        ax.axhline(L[i].mean(), color=c, lw=0.9, ls='--')
    ax.set_title(f'N = {N}: {N // 4} values per set'); ax.set_xlabel('k / N  (k odd, k < N/2)')
axs[0].set_ylabel('log2 |sigma_k(D(T))|'); axs[0].legend(fontsize=7, loc='lower left')
fig.suptitle('T1  The n/2 embedding sizes of D(T) for three random error sets (dashed: their mean = height per degree)', color=INK, fontsize=10)
fig.savefig('T1_embeddings.png', dpi=150); plt.close(fig)

# ---------------------------------------------------------------- T2: protection crossover
rms = np.array([0.5 * math.log2(D12[N]['sumsq'].mean() / (N // 2)) for N in NS])
perT = [0.5 * np.log2(D12[N]['sumsq'] / (N // 2)) for N in NS]
med = np.array([np.median(x) for x in perT]); p10 = np.array([np.percentile(x, 10) for x in perT]); p90 = np.array([np.percentile(x, 90) for x in perT])
mx = np.array([math.log2(D12[N]['maxabs'].max()) for N in NS])
rX = np.array([math.log2(math.comb(N, N // 2 - 2)) / (N // 2) for N in NS])
r255 = np.array([255 / (N // 2) for N in NS])
fig, ax = plt.subplots(figsize=(7.5, 4.2), constrained_layout=True)
ax.fill_between(NS, p10, p90, color=CAT[1], alpha=0.15, lw=0)
ax.plot(NS, mx, marker='^', ms=5, color=CAT[2], label='max |c| over the sample')
ax.plot(NS, rms, marker='o', ms=5, color=CAT[0], label='sigma_N: pooled RMS coefficient (tail-dominated)')
ax.plot(NS, med, marker='s', ms=5, color=CAT[1], label='per-set RMS coefficient: median, 10-90 % band')
ax.plot(NS, rX, color=INK2, ls='--', lw=1.1); ax.plot(NS, r255, color=MUTED, ls=':', lw=1.4)
ax.annotate('Minkowski radius p^(1/n), p = |X_N|', (NS[-1], rX[-1]), textcoords='offset points', xytext=(-150, -12), fontsize=8, color=INK2)
ax.annotate('p^(1/n), p = 2^255', (NS[0], r255[0]), textcoords='offset points', xytext=(6, -4), fontsize=8, color=INK2)
ax.set_xscale('log', base=2); ax.set_xticks(NS); ax.set_xticklabels(NS)
ax.set_xlabel('N'); ax.set_ylabel('log2 of coefficient size'); ax.legend(fontsize=7.5, loc='upper left')
ax.set_title('T2  Coefficient spread of D(T) against the Minkowski radius of the prime')
fig.savefig('T2_protection.png', dpi=150); plt.close(fig)

# ---------------------------------------------------------------- T3: Arakelov picture
from collections import defaultdict
fig, axs = plt.subplots(2, 2, figsize=(10.5, 11), constrained_layout=True)
lab = {'G': 'generic only', 'B2': 'antipodal bulk + 2 defects only', 'R': 'reflection-symmetric only', 'X': 'mixed types'}
mk = {'G': 'o', 'B2': '^', 'R': 's', 'X': 'D'}; cl = {'G': CAT[0], 'B2': CAT[1], 'R': CAT[2], 'X': 'none'}
for row, N, pairs in ((0, 16, ((0, 1), (1, 2))), (1, 32, ((0, 1), (2, 3)))):
    d = np.load(f'T3_N{N}.npz'); x = d['x']; typ = d['typ']
    grp = defaultdict(list)
    for i in range(len(x)):
        grp[(d['odd'][i], tuple(np.round(np.mod(np.round(x[i], 5), 1.0), 4)))].append(i)
    pts = []
    for key, idx in grp.items():
        orbs = len({d['dcl'][i] for i in idx}); ts = {typ[i] for i in idx}
        pts.append((x[idx[0]], orbs, ts.pop() if len(ts) == 1 else 'X', len(idx)))
    for col, (a, b) in enumerate(pairs):
        ax = axs[row, col]
        for ty in ('G', 'R', 'B2', 'X'):
            P = [p for p in pts if p[2] == ty]
            if not P: continue
            xs = np.array([p[0] for p in P]); orb = np.array([p[1] for p in P])
            size = 6 + 30 * np.log2(orb)
            if ty == 'X':
                ax.scatter(xs[:, a], xs[:, b], s=size, marker=mk[ty], facecolors='none', edgecolors=INK, linewidths=0.8, label=lab[ty])
            else:
                ax.scatter(xs[:, a], xs[:, b], s=size, marker=mk[ty], color=cl[ty], alpha=0.6 if ty == 'G' else 0.85, linewidths=0, label=lab[ty])
        ax.set_xlim(-0.02, 1.02); ax.set_ylim(-0.02, 1.02); ax.set_aspect('equal')
        ax.set_xlabel(f'u{a + 1}'); ax.set_ylabel(f'u{b + 1}')
        nmulti = sum(1 for p in pts if p[1] >= 2)
        ax.set_title(f'N = {N}, rank {N // 4 - 1}: (u{a + 1}, u{b + 1})\n{len(x)} sets on {len(pts)} points, {nmulti} with >= 2 orbits', fontsize=9)
handles = {}
for ax in axs.ravel():
    for h, l in zip(*ax.get_legend_handles_labels()): handles.setdefault(l, h)
order = [lab[k] for k in ('G', 'B2', 'R', 'X') if lab[k] in handles]
fig.legend([handles[l] for l in order], order, loc='outside lower center', ncol=4, fontsize=8.5, markerscale=1.0)
fig.suptitle('T3  Log D(T), (1 - zeta)-part removed, mod cyclotomic units: one marker per (odd norm, torus point);\narea grows with the number of dihedral orbits on the point (coincidence = candidate common odd-part ideal)', color=INK, fontsize=10)
fig.savefig('T3_arakelov.png', dpi=150); plt.close(fig)

# ---------------------------------------------------------------- T4: prime-ideal counts and the 2-adic part
fig, axs = plt.subplots(2, 2, figsize=(10, 6.6), constrained_layout=True)
for col, N in enumerate((16, 32)):
    d = np.load(f'T4_N{N}.npz'); K = d['K']; mu = float(d['mu']); mut = d['mut']; m = len(K)
    ks = np.arange(0, K.max() + 2)
    obs = np.array([(K == k).sum() for k in ks])
    pois = np.array([m * math.exp(-mu) * mu ** k / math.factorial(k) for k in ks])
    mix = np.array([np.sum(np.exp(-mut) * mut ** k / math.factorial(k)) for k in ks])
    ax = axs[0, col]
    ax.bar(ks, obs, width=0.7, color=CAT[0], edgecolor=SURF, label='observed'); ax.set_xticks(ks)
    ax.plot(ks, pois, marker='o', ms=5, color=CAT[1], lw=1.0, label=f'Poisson, Mertens mean mu = {mu:.3f}')
    ax.plot(ks, mix, marker='s', ms=4, color=CAT[2], lw=1.0, label='Poisson mixture capped by the norm (norm wall)')
    ax.set_xlabel('K(T) = degree-one prime ideals of norm <= 2^20 containing D(T)'); ax.set_ylabel('error sets')
    ax.set_title(f'N = {N}: {m} nonzero minors; mean K {K.mean():.3f}, var {K.var():.3f}')
    ax.legend(fontsize=7.5)
    ax = axs[1, col]
    v = d['v2']; vs = np.arange(v.min(), v.max() + 1)
    ax.bar(vs, [(v == u).sum() for u in vs], width=0.7, color=CAT[0], edgecolor=SURF); ax.set_xticks(vs[::2] if len(vs) > 14 else vs)
    ax.set_xlabel('2-adic part: v_q(D(T)) = v_2(N(D(T))),  q = (1 - zeta)'); ax.set_ylabel('error sets')
    ax.set_title(f'N = {N}: (1 - zeta)-adic valuation, min {v.min()}, median {np.median(v):.0f}')
fig.suptitle('T4  Prime-ideal statistics of D(T): odd degree-one primes against Poisson, and the ramified prime separately', color=INK, fontsize=10)
fig.savefig('T4_primes.png', dpi=150); plt.close(fig)
print('wrote T1_height_hist.png T1_concentration.png T1_embeddings.png T2_protection.png T3_arakelov.png T4_primes.png')
