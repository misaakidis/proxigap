"""Minimal affine dependencies (circuits) among witness codewords of a line, and the union of their supports.
[P] lemma (working note 96(bbb)): an affine dependency sum a_i c_i = 0, sum a_i = 0, among witnesses c_i = u + lam_i v - eps_i gives
(sum a_i lam_i) v = sum a_i eps_i (mod C); if the supports' union U has |U| <= D then the line lies in Pi_U (CA at radius |U|) or the
dependency is the trivial lam-relation with sum a_i eps_i = 0.  So circuits on non-CA lines should have |U| > D.
usage: python3 circuits.py N D a p lines seed kinds maxsize
"""
import sys, itertools, collections
argv = sys.argv[:]
MAXS = int(argv[8]); sys.argv = argv[:8]
_w = open(__file__.replace('circuits.py', 'witness.py')).read().replace("__file__.replace('witness.py', 'adv.py')", repr(__file__.replace('circuits.py', 'adv.py')))
exec(_w.split('print(f"N={N} D={D} a={a} e={e} k=')[0])
for kind in KINDS:
    out = collections.Counter(); ex = []
    for _ in range(LINES):
        if kind == 'law': su, sv = law_line()
        else:
            tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)]
            f = force(tg, rand_lams(K))
            if f is None: continue
            su, sv = f[0], f[1]
        b = bad(su, sv)
        if not b: continue
        u, v = preimage(su, range(N)), preimage(sv, range(N))
        W = []
        for lam, ks in b.items():
            if lam == 'inf': continue
            E = subs[ks[0]]; s = [(x + lam * y) % p for x, y in zip(su, sv)]
            Ev = solve([[pow(dom[x], j, p) for x in E] for j in range(1, e + 1)], s[:e]); eps = [0] * N
            for x, val in zip(E, Ev): eps[x] = val
            W.append((lam, E, [(u[i] + lam * v[i] - eps[i]) % p for i in range(N)]))
        if len(W) < 3: continue
        found = []
        for size in range(3, min(MAXS, len(W)) + 1):
            for T in itertools.combinations(range(len(W)), size):
                if any(set(c) <= set(T) for c in found): continue
                rk = rank_vecs([[(x - y) % p for x, y in zip(W[i][2], W[T[0]][2])] for i in T[1:]])
                if rk < size - 1: found.append(T)
            if len(found) > 40: break
        for T in found:
            U = set().union(*[set(W[i][1]) for i in T])
            out[(len(T), len(U) > D)] += 1
        if found and len(ex) < 2:
            T = found[0]; ex.append((len(W), len(T), len(set().union(*[set(W[i][1]) for i in T]))))
    print(f"  {kind}: circuits by (size, union > D={D}): {dict(sorted(out.items()))}; examples (witnesses, circuit size, |U|) {ex}", flush=True)
