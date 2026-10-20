"""Classify the trivial-stabiliser e_7 = 0 (line (1,9)) and e_3 = 0 (line (1,13)) minimal supports at N = 32 against fold-clock §82's
mechanisms: (A) G = -G, a odd; (B) G a union of mu_{2^j}-cosets, 2^j not dividing a; (C) G = kappa/G with both square roots of kappa in
G, a = |G|/2; (P) product closure: G = G1 u G2 with every term e_i(G1) e_{a-i}(G2) of the convolution killed by an explained vanishing
(recursively, depth <= 3).  Residue = genuinely exotic.  Also: the N = 16 zoo (9-sets with e_2 = 0 and trivial dihedral stabiliser,
and their complements), membership of the parity classes T_e, T_o, and the Coven-Meyerowitz levels (vanishing e_j at the fold
levels mu_32 -> mu_16 -> ...).  Two primes 2013265921, 998244353."""
import sys, struct, glob, itertools, json, time
from collections import Counter, defaultdict
from functools import lru_cache
exec(open('dissect.py').read().split("# ---------------------------------------------------------------- (1) relation lattice")[0])
def subset_e_tables(pts, q, kmax):
    n = len(pts); E = np.zeros((1 << n, kmax + 1), dtype=np.int64); E[0, 0] = 1
    for i, x in enumerate(pts):
        lo = E[:1 << i]; hi = lo.copy(); hi[:, 1:] = (hi[:, 1:] + x * lo[:, :-1]) % q
        E[1 << i: 1 << (i + 1)] = hi
    return E
def dihedral16(S):
    return [(c, e) for e in (1, -1) for c in range(16) if {(e * x + c) % 16 for x in S} == set(S)]
orb = lambda S: frozenset(frozenset((e * x + c) % 16 for x in S) for c in range(16) for e in (1, -1))
N = 32
@lru_cache(maxsize=None)
def evec(F):   # F: tuple of indices mod 32 -> tuple of (e mod P1, e mod P2) zero-flags for m = 0..|F|
    z = []
    es = [esym([PW32[q][x] for x in F], q, len(F)) for q in Q]
    return tuple(es[0][m] == 0 and es[1][m] == 0 for m in range(len(F) + 1))
def is_zero(F, m): return 0 <= m <= len(F) and evec(tuple(sorted(F)))[m]
def mech_A(F, m): return m % 2 == 1 and all((x + 16) % N in F for x in F)
def mech_B(F, m):
    for j in range(1, 6):
        s = N >> j
        if all((x + s) % N in F for x in F) and m % (1 << j): return True
    return False
def mech_C(F, m):
    if 2 * m != len(F): return False
    for c in range(0, N, 2):
        if all((c - x) % N in F for x in F) and (c // 2) in F and (c // 2 + 16) % N in F: return True
    return False
@lru_cache(maxsize=None)
def explained(F, m, depth=3):
    """F frozenset, e_m(F) = 0 assumed; returns the mechanism letter or ''"""
    if mech_A(F, m): return 'A'
    if mech_B(F, m): return 'B'
    if mech_C(F, m): return 'C'
    if depth == 0: return ''
    return 'P' if product_split(F, m, depth) else ''
def termwise_splits(F, m):
    """all splits F = G1 u G2 (G1 the part with the smaller mask) with every convolution term of e_m vanishing (vectorised)"""
    L_ = sorted(F); n = len(L_); full = (1 << n) - 1
    tabs = [subset_e_tables([PW32[q][x] for x in L_], q, m) for q in Q]
    masks = np.arange(1, full, dtype=np.int64); ok = np.ones(len(masks), dtype=bool)
    for q, tab in zip(Q, tabs):
        ok &= ~((tab[masks] * tab[full ^ masks][:, ::-1]) % q).any(axis=1)
    out = []
    for mm in masks[ok]:
        mm = int(mm)
        if mm < (full ^ mm): out.append((frozenset(L_[i] for i in range(n) if mm >> i & 1), frozenset(L_[i] for i in range(n) if not mm >> i & 1)))
    return out
def product_split(F, m, depth):
    for G1, G2 in termwise_splits(F, m):
            ok = True
            for i in range(0, m + 1):
                if i > len(G1) or m - i > len(G2): continue
                k1 = 0 < i < len(G1) and is_zero(G1, i) and explained(G1, i, depth - 1)
                k2 = 0 < m - i < len(G2) and is_zero(G2, m - i) and explained(G2, m - i, depth - 1)
                if not (k1 or k2): ok = False; break
            if ok: return (G1, G2)
    return None
# N = 16 zoo: all 9-sets with e_2 = 0 and trivial dihedral stabiliser, closed under inversion; their complements (7-sets, h_2 = 0)
zoo9 = set();
for G in itertools.combinations(range(16), 9):
    if all(esym([PW16[q][x] for x in G], q, 2)[2] == 0 for q in Q) and len(dihedral16(G)) == 1: zoo9.add(frozenset(G))
zoo7c = {frozenset(range(16)) - G for G in zoo9}
pairs_with_0 = sum(1 for G in zoo9 if 0 in G) * 2
print("N=16 zoo: %d nine-sets (e_2 = 0, also e_7 = 0 after inversion), %d orbits under rotation+inversion, %d pairs (G, a) with 0 in G, a in {2,7}; complements: %d seven-sets with h_2 = 0"
      % (len(zoo9), len({orb(G) for G in zoo9}), pairs_with_0, len(zoo7c)), flush=True)
for li, k in want.items():
    t0 = time.time(); mech = Counter(); zm = Counter(); cm = Counter(); resid = []; sub_zoo = Counter()
    for c in triv[li]:
        T = frozenset(x for x in range(32) if c >> x & 1)
        e = explained(T, k, 3); mech[e or 'EXOTIC'] += 1
        if not e and len(resid) < 4: resid.append(sorted(T))
        Te = frozenset(x // 2 for x in T if x % 2 == 0); To = frozenset((x - 1) // 2 for x in T if x % 2)
        zm[(Te in zoo9 or Te in zoo7c, To in zoo9 or To in zoo7c)] += 1
        # contains a zoo set as a parity class subset?
        sub_zoo[(any(G <= Te for G in zoo7c | zoo9), any(G <= To for G in zoo7c | zoo9))] += 1
        # Coven-Meyerowitz: levels at which the j-subset-sum mask is half-shift invariant -- vanishing of e_k of T and of its folds
        lv = []
        for lvl, (S, n) in enumerate([(sorted(T), 32)]):
            pass
        cm[tuple(j for j in range(1, 14) if is_zero(tuple(sorted(T)), j))] += 1
    print("line %s, e_%d = 0, trivial-stabiliser reps %d (x32 = %d): mechanism %s  (%.0f s)" % (meta[li][1:], k, len(triv[li]), 32 * len(triv[li]), dict(mech), time.time() - t0), flush=True)
    print("   parity classes equal to an N=16 zoo set (T_e, T_o): %s; containing one: %s" % (dict(zm), dict(sub_zoo)))
    print("   all vanishing e_j(T), j = 1..13: %s" % dict(cm.most_common(6)))
    for r in resid: print("   exotic example:", r)
