"""Per-representative dissection of the trivial-stabiliser e_7 = 0 (line (1,9)) and e_3 = 0 (line (1,13)) minimal supports at N = 32:
mechanism (explain.py: A/B/C + product closure P, else EXOTIC), one-parameter subtori (two-group splits v = 1_A, all; three-group
v = 1_A - 1_C, |A| + |C| <= 4; vectorised), parity descent (nonzero product terms per component), N = 16 zoo containment.
Outputs aggregated by mechanism; writes exotic representatives to exotic_e7.txt."""
import numpy as np
exec(open('explain.py').read().split("for li, k in want.items():")[0])
from collections import Counter
def three_group(T, k):
    n = len(T); full = (1 << n) - 1; found = []
    tabs = [subset_e_tables([PW32[q][x] for x in T], q, k) for q in Q]
    for sa in range(1, 4):
        for sc in range(1, 5 - sa):
            MA = []; MC = []
            for Aset in itertools.combinations(range(n), sa):
                ma = sum(1 << i for i in Aset)
                rest = [i for i in range(n) if not ma >> i & 1]
                for Cset in itertools.combinations(rest, sc):
                    MA.append(ma); MC.append(sum(1 << i for i in Cset))
            MA = np.array(MA, dtype=np.int64); MC = np.array(MC, dtype=np.int64); MB = full ^ MA ^ MC
            good = np.ones(len(MA), dtype=bool)
            for q, tab in zip(Q, tabs):
                ea, ec, eb = tab[MA], tab[MC], tab[MB]
                coef = {}
                for j in range(min(sa, k) + 1):
                    for l in range(min(sc, k - j) + 1):
                        term = (ea[:, j] * ec[:, l]) % q * eb[:, k - j - l] % q
                        coef[j - l] = (coef.get(j - l, 0) + term) % q
                for v in coef.values(): good &= (v == 0)
            for ma, mc in zip(MA[good], MC[good]): found.append((int(ma), int(mc)))
    return found
def kind(T, m):
    G = [T[i] for i in range(len(T)) if m >> i & 1]; S = set(G)
    if len(G) == 1: return 'single'
    if len(G) == 2 and (G[0] + 16) % 32 == G[1]: return 'antipodal pair'
    if all((g + 16) % 32 in S for g in G): return 'antipodal union'
    return '%d-group' % len(G)
def descent(T, k):
    Te = [x // 2 for x in T if x % 2 == 0]; To = [(x - 1) // 2 for x in T if x % 2 == 1]; res = {}
    terms = {'A': {}, 'B': {}}
    for q in Q:
        ee = esym([PW16[q][x] for x in Te], q, k); eo = esym([PW16[q][x] for x in To], q, k)
        for j in range(k + 1):
            if j > len(Te) or k - j > len(To): continue
            terms['A' if (k - j) % 2 == 0 else 'B'].setdefault(j, []).append(ee[j] * eo[k - j] % q)
    nz = tuple(tuple(j for j, vs in sorted(terms[c].items()) if all(vs)) for c in 'AB')
    return (len(Te), len(To)), nz
out = open('exotic_e7.txt', 'w')
for li, k in want.items():
    t0 = time.time(); agg = defaultdict(Counter)
    for c in triv[li]:
        T = [x for x in range(32) if c >> x & 1]; F = frozenset(T)
        mech = explained(F, k, 3) or 'EXOTIC'
        f2 = termwise_splits(F, k); f3 = three_group(T, k)
        g = agg[mech]; g['reps'] += 1
        g['isolated (no tested subtorus)'] += (not f2 and not f3)
        g['has two-group split'] += bool(f2); g['has small three-group tie'] += bool(f3)
        for G1, G2 in f2: g['split sizes %d+%d' % (len(G1), len(G2))] += 1
        for ma, mc in f3: g['3-group A:%s C:%s' % (kind(T, ma), kind(T, mc))] += 1
        sz, nz = descent(T, k); g['|Te|,|To| = %s' % (sz,)] += 1
        g['descent nonzero terms A:%d B:%d' % (len(nz[0]), len(nz[1]))] += 1
        Te = frozenset(x // 2 for x in T if x % 2 == 0); To = frozenset((x - 1) // 2 for x in T if x % 2)
        g['T_e contains zoo set'] += any(Z <= Te for Z in zoo9 | zoo7c); g['T_o contains zoo set'] += any(Z <= To for Z in zoo9 | zoo7c)
        if mech == 'EXOTIC': out.write("%d %s\n" % (k, " ".join(map(str, T))))
    print("line %s (e_%d = 0), %.0f s" % (meta[li][1:], k, time.time() - t0))
    for mech, g in agg.items():
        print("   [%s] %s" % (mech, dict(sorted(g.items()))), flush=True)
out.close()
