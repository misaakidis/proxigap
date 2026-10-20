#!/usr/bin/env python3
"""plots_B3_norms.py -- the accident budget of the (16, 2) minor: exact norms N(D(T)) <= 2^16, their split-prime factors, and the
per-prime budget #{T : p | N(D(T))} against the accident count A(p); table for p <= 2500.  Q4_budget.png.  Runtime ~15 s."""
import sys, os, math, itertools, cmath
from collections import Counter, defaultdict
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
import ns1011_squeezed_window as W
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); N = 16; h = 8; t = 6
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
C = np.array([W.sub(W.mul(e[1], e[4]), e[5]) for e in map(esyms, sets)], dtype=np.int64)
nz = np.any(C != 0, axis=1); Cn = C[nz]; Xp = len(Cn)
emb = np.array([[cmath.exp(2j * math.pi * k * i / N) for i in range(h)] for k in range(1, N, 2)])
norms = np.rint(np.prod(Cn @ emb.T, axis=1).real).astype(np.int64)
assert (norms != 0).all() and (norms % 8 == 0).all(), "D in q^3 => 8 | N(D)"
def factor(n):
    f = Counter(); n = abs(int(n)); d = 2
    while d * d <= n:
        while n % d == 0: f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f
facs = [factor(n) for n in norms]
budget = Counter()                      # p -> number of T with p | N(D(T)), p = 1 mod 16
v2 = Counter()
for f in facs:
    v2[f[2]] += 1
    for p in f:
        if p % 16 == 1: budget[p] += 1
print(f"nonzero values {Xp}; |N(D)|: min {abs(norms).min()}, median {np.median(abs(norms)):.0f}, max {abs(norms).max()}; v_2(N(D)) distribution {dict(sorted(v2.items()))}")
odd_other = Counter(p % 16 for f in facs for p in f if p != 2)
print(f"residue classes mod 16 of the odd primes dividing the norms (with multiplicity over T): {dict(sorted(odd_other.items()))}")
print(f"split primes (1 mod 16) dividing some norm: {len(budget)}; total incidences sum_T #{{p | N(D(T))}} = {sum(budget.values())}; Poisson model sum_{{p<=2^16}} |X'|/p = {sum(Xp/p for p in range(17, 65537, 16) if all(p % d for d in range(2, int(p**.5)+1))):.0f}")
def prim_roots_all(p):
    import random; rng = random.Random(p)
    while True:
        g = rng.randrange(2, p - 1); w = pow(g, (p - 1) // 16, p)
        if pow(w, 8, p) == p - 1: return sorted(pow(w, k, p) for k in range(1, 16, 2))
def primes_1mod16(hi):
    sieve = bytearray([1]) * (hi + 1); sieve[0:2] = b'\x00\x00'
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [p for p in range(17, hi + 1, 16) if sieve[p]]
rows = []
for p in primes_1mod16(2500):
    w = prim_roots_all(p)[0]; pw = np.array([pow(w, i, p) for i in range(8)], dtype=np.int64)
    A = int((((Cn % p) @ pw) % p == 0).sum()); mu = Xp / p
    rows.append((p, w, ((p - 1) & -(p - 1)).bit_length() - 1, mu, A, (A - mu) / math.sqrt(mu), budget[p]))
print("p, omega_min, v2(p-1), |X'|/p, A(p), z, budget #{T: p | N(D)}")
for r in rows: print(f"  {r[0]:5d} {r[1]:5d} {r[2]:2d} {r[3]:7.2f} {r[4]:4d} {r[5]:+6.2f} {r[6]:5d}")
# the budget picture: for all split primes, A(p) vs budget(p) and the Poisson line
ps = sorted(budget); A_of = {}
for p in ps:
    w = prim_roots_all(p)[0]; pw = np.array([pow(w, i, p) for i in range(8)], dtype=np.int64)
    A_of[p] = int((((Cn % p) @ pw) % p == 0).sum())
fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(ps, [budget[p] for p in ps], s=10, label='#{T : p | N(D(T))} (budget)', color='tab:gray')
ax.scatter(ps, [A_of[p] for p in ps], s=10, label='A(p) = #{T : D(T) in p_p}', color='tab:purple')
xs = np.array(ps, dtype=float); ax.plot(xs, Xp / xs, 'r--', lw=0.8, label="Poisson |X'|/p")
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel('split prime p = 1 mod 16 dividing some N(D(T))'); ax.set_ylabel('count'); ax.legend(fontsize=8)
ax.set_title(f"Q4b: the accident budget — |N(D)| <= {abs(norms).max()}, {len(ps)} split primes carry all accidents; sum of budgets {sum(budget.values())}", fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(HERE, 'Q4_budget.png'), dpi=130); plt.close(fig)
print(f"largest split prime dividing a norm: {max(ps)}; primes with A(p) > 0: {[p for p in ps if A_of[p] > 0][:40]}; sum A(p) over them = {sum(A_of.values())}")
