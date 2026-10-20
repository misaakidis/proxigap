#!/usr/bin/env python3
"""plots_B.py -- Conjecture B at cell (16, 2): spectrum, height, two prime ideals.  Produces P1_spectrum.png, P2_height.png,
P3_two_primes_97.png, P3_two_primes_193.png and prints the numbers quoted in PLOTS.md.

Object: the margin-2 window minor in the framework's normalisation D_n = e_{2n} e_{2n-3} - e_{2n-4} e_{2n+1}, n = N/8 = 2:
D(T) = e_1(T) e_4(T) - e_5(T) in Z[zeta_16] (power basis, zeta^8 = -1) over the 8008 six-subsets T of mu_16 (t = N/2 - 2).
For a prime p = 1 mod 16 and a primitive 16th root omega mod p, the degree-one prime is p_p = (p, zeta - omega) and
D(T) mod p_p = D(T)(omega) mod p.  Runtime: about 20 s.
"""
import sys, os, math, itertools, cmath, random
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
import ns1011_squeezed_window as W
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
N = 16; h = N // 2; t = N // 2 - 2
random.seed(0)

def esyms(pts):
    V = [W.mono(N, 0)]
    for s in pts:
        new = [W.zero(h) for _ in range(len(V) + 1)]
        for k, vk in enumerate(V):
            new[k + 1] = W.add(new[k + 1], vk); new[k] = W.sub(new[k], W.mulmono(N, vk, s))
        V = new
    tp = len(V) - 1
    return [[((-1) ** k) * x for x in V[tp - k]] for k in range(tp + 1)]

sets = [list(c) for c in itertools.combinations(range(N), t)]
X = len(sets)
Dv = []; E1 = []
for T in sets:
    e = esyms(T)
    Dv.append(W.sub(W.mul(e[1], e[4]), e[5])); E1.append(e[1])
Darr = np.array(Dv, dtype=np.int64); E1arr = np.array(E1, dtype=np.int64)
exact_zero = np.all(Darr == 0, axis=1)
print(f"|X| = {X}, sqrt|X| = {math.sqrt(X):.1f}, exact zeros D = 0: {int(exact_zero.sum())}")

from collections import Counter
multD = Counter(tuple(d) for d, z in zip(Dv, exact_zero) if not z); multE = Counter(tuple(e) for e, z in zip(E1, np.all(E1arr == 0, axis=1)) if not z)
sq = lambda c: sum(v * v for v in c.values())
print(f"distinct nonzero D values: {len(multD)} (sum mult^2 = {sq(multD)}, effective sqrt = {math.sqrt(sq(multD)):.1f}); distinct nonzero e_1 values: {len(multE)} (sum mult^2 = {sq(multE)}, effective sqrt = {math.sqrt(sq(multE)):.1f}); max mult D {max(multD.values())}, e_1 {max(multE.values())}")
distinctD = np.array([list(k) for k in multD], dtype=np.int64)
emb = np.array([[cmath.exp(2j * math.pi * k * i / N) for i in range(h)] for k in range(1, N, 2)])  # 8 embeddings x 8 coeffs
sig = Darr @ emb.T                      # 8008 x 8 complex
logabs = np.log2(np.abs(sig) + 1e-300)
logN = logabs.sum(axis=1)               # log2 |N(D)|

def prim_root(p, want=None):
    if want is not None:
        assert pow(want, 8, p) == p - 1; return want
    for b in range(2, p):
        if pow(b, 8, p) == p - 1: return b

def residues(arr, p, w):
    pw = np.array([pow(w, i, p) for i in range(h)], dtype=np.int64)
    return ((arr % p) @ pw) % p

primes = [(10177, None), (257, 2), (193, 3), (113, None)]
# ---------------------------------------------------------------- P1 spectrum
fig, axes = plt.subplots(4, 1, figsize=(11, 13))
E1zero = np.all(E1arr == 0, axis=1)
print(f'exact zeros of e_1: {int(E1zero.sum())}')
lines = []
for ax, (p, w0) in zip(axes, primes):
    w = prim_root(p, w0)
    rD = residues(Darr, p, w); rE = residues(E1arr, p, w)
    acc = int(((rD == 0) & ~exact_zero).sum())
    SD = np.abs(np.fft.fft(np.bincount(rD[~exact_zero], minlength=p).astype(float))) / math.sqrt(X)
    SE = np.abs(np.fft.fft(np.bincount(rE[~E1zero], minlength=p).astype(float))) / math.sqrt(X)
    a = np.arange(p)
    ax.plot(a[1:], SE[1:], '.', ms=2, color='tab:orange', alpha=0.6, label='|S_{e1}(a)|/sqrt|X| (linear, e_1 != 0)')
    ax.plot(a[1:], SD[1:], '.', ms=2, color='tab:blue', alpha=0.6, label='|S_D(a)|/sqrt|X| (minor, D != 0)')
    ax.axhline(1, color='k', lw=0.8); ax.axhline(4, color='r', lw=0.8, ls='--')
    aD = [int(x) for x in np.where(SD[1:] > 4)[0] + 1]; aE = [int(x) for x in np.where(SE[1:] > 4)[0] + 1]
    both = sorted(set(aD) & set(aE))
    ax.set_title(f"p = {p}, omega = {w}: accidents (D in p_p, D != 0) = {acc}, |X|/p = {X/p:.2f}, exact zeros {int(exact_zero.sum())}; "
                 f"spikes > 4 sqrt|X|: minor {len(aD)}, linear {len(aE)}, shared {len(both)}", fontsize=9)
    ax.set_xlabel('a'); ax.set_ylabel('|S(a)|/sqrt|X|'); ax.legend(loc='upper right', fontsize=8)
    lines.append(f"p={p} (omega={w}): accidents {acc}, |X|/p={X/p:.2f}; minor spikes {len(aD)} at {aD[:12]}{'...' if len(aD)>12 else ''}; "
                 f"linear spikes {len(aE)} at {aE[:12]}{'...' if len(aE)>12 else ''}; shared {len(both)}; max_a>0 |S_D|/sqrt|X| = {SD[1:].max():.2f}, "
                 f"max |S_e1|/sqrt|X| = {SE[1:].max():.2f}; p^-1 sum_{{a!=0}} S_D(a) over D != 0 = accidents - |X'|/p = {acc - int((~exact_zero).sum())/p:.2f}")
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'P1_spectrum.png'), dpi=130); plt.close(fig)
for l in lines: print("P1", l)

# ---------------------------------------------------------------- P2 height
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
nz = ~exact_zero
ax1.hist(logN[nz], bins=60, color='tab:gray', alpha=0.8, label='log2 |N(D(T))|, D != 0')
cols = {10177: 'tab:red', 257: 'tab:green', 193: 'tab:blue', 113: 'tab:purple'}
p2lines = []
for p, w0 in primes:
    w = prim_root(p, w0); rD = residues(Darr, p, w); accT = np.where((rD == 0) & nz)[0]
    ax1.axvline(math.log2(p), color=cols[p], lw=1.2, label=f'log2 p, p = {p}')
    ax1.plot(logN[accT], np.full(len(accT), -5 - 10 * list(cols).index(p)), '|', color=cols[p], ms=12, label=f'accidents at {p} ({len(accT)})')
    below = int((logN[nz] < math.log2(p)).sum())
    p2lines.append(f"p={p}: {len(accT)} accidents, their log2|N| in [{logN[accT].min() if len(accT) else float('nan'):.1f}, {logN[accT].max() if len(accT) else float('nan'):.1f}]; "
                   f"sets with log2|N(D)| < log2 p (no accident possible): {below} of {int(nz.sum())}; max log|N|/log p = {logN[nz].max()/math.log2(p):.2f}")
ax1.set_xlabel('log2 |N(D(T))|'); ax1.set_ylabel('count'); ax1.legend(fontsize=7); ax1.set_title('P2a: Minkowski / height', fontsize=10)
# parallel coordinates
idx = random.sample(list(np.where(nz)[0]), 50)
for i in idx: ax2.plot(range(8), logabs[i], color='tab:gray', alpha=0.35, lw=0.8)
for p, w0 in primes:
    w = prim_root(p, w0); rD = residues(Darr, p, w); accT = np.where((rD == 0) & nz)[0]
    for i in accT: ax2.plot(range(8), logabs[i], color=cols[p], alpha=0.9, lw=1.2)
    ax2.axhline(math.log2(p) / 8, color=cols[p], ls='--', lw=1, label=f'(2/N) log2 p, p = {p}')
ax2.set_xticks(range(8)); ax2.set_xticklabels([f'k={k}' for k in range(1, N, 2)])
ax2.set_ylabel('log2 |sigma_k(D(T))|'); ax2.set_title('P2b: the 8 embeddings, 50 random T (grey) + accidents (colour)', fontsize=10); ax2.legend(fontsize=7)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'P2_height.png'), dpi=130); plt.close(fig)
for l in p2lines: print("P2", l)
print(f"P2 log2|N(D)| over D != 0: min {logN[nz].min():.1f}, median {np.median(logN[nz]):.1f}, max {logN[nz].max():.1f}")

# ---------------------------------------------------------------- P3 two prime ideals
for p, w0, s in ((97, None, 3), (193, 3, 3), (113, None, 3), (241, None, 3)):
    w = prim_root(p, w0); w2 = pow(w, s, p)
    r1 = residues(Darr, p, w); r2 = residues(Darr, p, w2)
    H = np.zeros((p, p), dtype=int)
    np.add.at(H, (r1, r2), 1)
    q1 = residues(distinctD, p, w); q2 = residues(distinctD, p, w2)
    Hd = np.zeros((p, p), dtype=int); np.add.at(Hd, (q1, q2), 1)
    cd = np.bincount(Hd.ravel()); Xd = len(distinctD); lamd = Xd / p ** 2
    poisd = [p * p * math.exp(-lamd) * lamd ** k / math.factorial(k) for k in range(3)]
    print(f"P3 p={p} over {Xd} distinct nonzero D: cells 0/1/2/3+ = {cd[0]}/{cd[1] if len(cd)>1 else 0}/{cd[2] if len(cd)>2 else 0}/{int(cd[3:].sum()) if len(cd)>3 else 0} vs Poisson {poisd[0]:.0f}/{poisd[1]:.0f}/{poisd[2]:.0f}/{p*p-sum(poisd):.0f}; max cell {Hd.max()}; column 0 = {int(Hd[0,:].sum())}, row 0 = {int(Hd[:,0].sum())}")
    fig, ax = plt.subplots(figsize=(7, 6.5))
    im = ax.imshow(np.minimum(H.T, 5), origin='lower', cmap='viridis', interpolation='nearest', vmin=0, vmax=5)
    plt.colorbar(im, ax=ax, label='count (capped at 5; the (0,0) cell holds the exact zeros)'); ax.set_xlabel(f'D(T) mod p  (omega = {w})'); ax.set_ylabel(f"D(T) mod p'  (omega^{s} = {w2})")
    col0 = int(H[0, :].sum()); row0 = int(H[:, 0].sum()); both0 = int(H[0, 0])
    cnt = np.bincount(H.ravel())
    lam = X / p ** 2; pois = [p * p * math.exp(-lam) * lam ** k / math.factorial(k) for k in range(3)]
    ax.set_title(f"P3: p = {p}, conjugate primes (omega, omega^{s}); column 0 = {col0} = {int(exact_zero.sum())} exact zeros + {col0-int(exact_zero.sum())} accidents\n"
                 f"cells with 0/1/2/3+ points, all T: {cnt[0]}/{cnt[1] if len(cnt)>1 else 0}/{cnt[2] if len(cnt)>2 else 0}/{int(cnt[3:].sum()) if len(cnt)>3 else 0} (Poisson {pois[0]:.0f}/{pois[1]:.0f}/{pois[2]:.0f}/{p*p - sum(pois):.0f})\n"
                 f"{Xd} distinct nonzero D: {cd[0]}/{cd[1] if len(cd)>1 else 0}/{cd[2] if len(cd)>2 else 0}/{int(cd[3:].sum()) if len(cd)>3 else 0} (Poisson {poisd[0]:.0f}/{poisd[1]:.0f}/{poisd[2]:.0f}/{p*p-sum(poisd):.0f})", fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, f'P3_two_primes_{p}.png'), dpi=130); plt.close(fig)
    print(f"P3 p={p}: column 0 = {col0} (exact zeros {int(exact_zero.sum())} + accidents {col0 - int(exact_zero.sum())}), row 0 = {row0}, (0,0) = {both0}, "
          f"cells 0/1/2/3+ = {cnt[0]}/{cnt[1] if len(cnt)>1 else 0}/{cnt[2] if len(cnt)>2 else 0}/{int(cnt[3:].sum()) if len(cnt)>3 else 0} vs Poisson {pois[0]:.0f}/{pois[1]:.0f}/{pois[2]:.0f}/{p*p-pois[0]-pois[1]-pois[2]:.0f}; max cell {H.max()}")
print("done")
