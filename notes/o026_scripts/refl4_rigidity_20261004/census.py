# Census of the rigidity data: for every configuration (or a sample), every rung m >= 8 up to the horizon:
#   rung data (p, kappa, q, reduced multiset), exact order e_m, valuation of the cofactor Q (Phi'' = (t^m+1)^e Q) at zeta_2m,
#   the prediction from the explicit five-point data (k0, candidate valuations, unique minimum?),
# and at the horizon the test of the wall inequality over every oriented maximal degeneration and of the explicit last term.
import sys, os, json, time, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigid import *
def oriented_degenerations(n1):
    """all choices of 3 free points and a perfect matching of the rest, each pair oriented (kept point first)"""
    r = (n1 - 3) // 2; idx = list(range(n1)); out = []
    def matchings(av):
        if not av: yield []; return
        a = av[0]
        for b in av[1:]:
            rest = [x for x in av if x not in (a, b)]
            for m in matchings(rest): yield [(a, b)] + m
    for free in itertools.combinations(idx, 3):
        rest = [x for x in idx if x not in free]
        for pairs in matchings(rest):
            for orient in itertools.product((0, 1), repeat=r):
                out.append(([(p[1], p[0]) if o else p for p, o in zip(pairs, orient)], list(free)))
    return out
def horizon_tests(ks, n, vPhi):
    n1 = len(ks); r = (n1 - 3) // 2
    viol = 0; eq_unique = 0; uniq = 0; total = 0; last_eq = 0; last_le = 0; maxlast = None; minmin = None; maxmin = None
    for pairs, free in oriented_degenerations(n1):
        total += 1
        Vs = []
        for (i, l) in pairs:
            Vs.append(M(ks[i], ks[l]) + 2 + 8 * (r - 1) + vA_first(ks, n, i, free))     # includes the +18 of the free factors
        mnv = min(Vs); u = Vs.count(mnv) == 1
        minmin = mnv if minmin is None else min(minmin, mnv); maxmin = mnv if maxmin is None else max(maxmin, mnv)
        if vPhi is not None and vPhi < mnv: viol += 1
        if u: uniq += 1
        if u and vPhi == mnv: eq_unique += 1
        # explicit last term for each pair put last: M_P + 2 + 8(r-1) + sum_f (M_fi + M_fl + 4) + sum(M_ff + 2)
        for (i, l) in pairs:
            Vl = M(ks[i], ks[l]) + 2 + 8 * (r - 1) + sum(M(ks[f], ks[i]) + M(ks[f], ks[l]) + 4 for f in free) \
                 + sum(M(a, b) + 2 for a, b in itertools.combinations([ks[f] for f in free], 2))
            if vPhi == Vl: last_eq += 1
            if vPhi is not None and vPhi <= Vl: last_le += 1
            maxlast = Vl if maxlast is None else max(maxlast, Vl)
    return {'D': total, 'viol': viol, 'unique': uniq, 'eq_unique': eq_unique, 'last_eq': last_eq, 'last_le': last_le, 'maxlast': maxlast, 'minmin': minmin, 'maxmin': maxmin}
def analyse(ks, n):
    f = phi(ks); row = {'ks': list(ks), 'n': n, 'rungs': {}}
    m = 8
    while m <= n:
        rd = rung_data(ks, m); e, Q = exact_order_and_cofactor(f, m); vQ = val_rung(Q, m)
        pr = leading_prediction(ks, m, rd) if rd['q'] in (1, 3) else None
        row['rungs'][m] = {'p': rd['p'], 'kappa': rd['kappa'], 'q': rd['q'], 'red': rd['red'], 'e': e, 'vQ': vQ,
                           'pred': None if pr is None else {'k0': pr[0], 'cands': pr[1], 'vQ': pr[2], 'unique': pr[3]}}
        m *= 2
    row['v'] = val_rung(f, n)
    row['hz'] = horizon_tests(ks, n, row['v'])
    return row
def klein(k, n): return min(k % n, (-k) % n)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == 'census32':
        n = 32; n1 = int(sys.argv[2]); out = sys.argv[3]
        confs = [c for c in itertools.combinations(range(1, 2 * n, 4), n1) if len({klein(k, n) for k in c}) == n1]
        rows = []; t0 = time.time()
        for i, c in enumerate(confs):
            rows.append(analyse(c, n))
            if i % 256 == 0: print(i, f"{time.time()-t0:.0f}s", flush=True)
        json.dump(rows, open(out, 'w'))
    elif mode == 'sample':
        n = int(sys.argv[2]); n1 = int(sys.argv[3]); N = int(sys.argv[4]); out = sys.argv[5]; seed = int(sys.argv[6]) if len(sys.argv) > 6 else 5
        rng = random.Random(seed); labels = list(range(1, n, 4)); rows = []
        fixed = {64: [[1,5,9,13,17,21,25],[1,33,5,9,13,21,25],[45,61,29,9,33,-23,-63],[-63,-59,-55,-47,-31,-27,49],[-63,-59,-55,-31,-27,-15,17],[33,-19,21,49,57,41,-3]]}
        for c in fixed.get(n, []):
            if len(c) == n1: rows.append(analyse(c, n))
        for _ in range(N):
            ks = [l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)]
            rows.append(analyse(ks, n))
        json.dump(rows, open(out, 'w'))
    print("done", len(rows))
