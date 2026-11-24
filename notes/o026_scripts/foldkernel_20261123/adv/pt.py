"""Parallel tempering adversary for the spread side, with finite-size scaling across N.

State: K = floor((2D-1)/a) targets (support E_j, challenge lam_j) plus mixing coefficients for the solution space; the
line is the forced line through the targets (adv.py force, linear).  Score of a line = number of distinct bad
challenges whose supports are all charged (rotation charge q_rot >= a: at least a points without their antipode, so no
antipodal-pair pinhole) and not near-CA (a bad support sharing >= e-1 points with another bad support marks a line sitting
in one (e+1)-plane; such challenges are dropped).  CA lines score -1.
Moves: replace one target by (a) a charged support the line already hits, at its challenge (exploit), (b) a random
charged support at a random challenge, (c) a one-point swap of an existing target.  Metropolis at temperature T on
-score; replicas exchange neighbouring temperatures every sweep.
Reported: best score, best excess = best - K, the glass expectation C(N,e)/p^(a-1) per line times the number of lines
evaluated, and the support classes on the best line (rotation charge, min reflection charge).
usage: python3 pt.py N D a p steps seed [replicas]
"""
import sys, math, collections
argv = sys.argv[:]
STEPS = int(argv[5]); REPL = int(argv[7]) if len(argv) > 7 else 6
sys.argv = argv[:5] + ['1', argv[6]]
exec(open(__file__.replace('pt.py', 'adv.py')).read().split("print(f\"N={N}")[0])
half = N // 2
import os
QMIN = int(os.environ.get('QMIN', a))


def qrot(S):
    s = set(S); return sum(1 for i in S if (i + half) % N not in s)


def qdih(S):
    s = set(S); return min(sum(1 for i in S if (c - i) % N not in s) for c in range(N))


charged = [k for k, S in enumerate(subs) if qrot(S) >= QMIN]


def score_of(tg, ls):
    f = force([subs[k] for k in tg], ls)
    if f is None:
        return -1, None
    b = bad(f[0], f[1])
    if b is None:
        return -1, None
    sup = {lam: [subs[k] for k in ks] for lam, ks in b.items()}
    allsup = [(lam, set(S)) for lam, Ss in sup.items() for S in Ss]
    near = set()
    for i in range(len(allsup)):
        for j in range(i + 1, len(allsup)):
            if allsup[i][0] != allsup[j][0] and len(allsup[i][1] & allsup[j][1]) >= e - 1:
                near.add(allsup[i][0]); near.add(allsup[j][0])
    good = [lam for lam, Ss in sup.items() if lam not in near and all(qrot(S) >= QMIN for S in Ss)]
    return len(good), sup


def propose(state, sup):
    tg, ls = list(state[0]), list(state[1])
    j = rng.randrange(K); r = rng.random()
    extra = [(lam, Ss) for lam, Ss in (sup or {}).items() if lam not in ls]
    if r < 0.4 and extra:
        lam, Ss = rng.choice(extra)
        cand = [S for S in Ss if qrot(S) >= QMIN]
        if cand:
            tg[j] = index[tuple(sorted(rng.choice(cand)))]; ls[j] = lam
            return tg, ls
    if r < 0.6:
        i = rng.choice([t for t in range(K) if t != j])
        S = list(subs[tg[i]])
        for _ in range(rng.choice((1, 2))):
            S[rng.randrange(e)] = rng.choice([x for x in range(N) if x not in S])
        S = tuple(sorted(set(S)))
        if len(S) == e and qrot(S) >= QMIN:
            tg[j] = index[S]; ls[j] = rng.randrange(1, p) if ls[j] not in ('inf', 0) else ls[j]
        return tg, ls
    if r < 0.8:
        tg[j] = rng.choice(charged)
        ls[j] = rng.randrange(1, p) if ls[j] not in ('inf', 0) else ls[j]
    else:
        S = list(subs[tg[j]])
        for _ in range(rng.choice((1, 2))):
            S[rng.randrange(e)] = rng.choice([x for x in range(N) if x not in S])
        S = tuple(sorted(set(S)))
        if len(S) != e:
            return tg, ls
        if qrot(S) >= QMIN:
            tg[j] = index[S]
    return tg, ls


temps = [0.25 * (1.9 ** i) for i in range(REPL)]
states = []
for _ in range(REPL):
    tg = rng.sample(charged, K); ls = rand_lams(K)
    sc, sup = score_of(tg, ls); states.append([tg, ls, sc, sup])
best = (-2, None); evals = 0; hist = collections.Counter()
for step in range(STEPS):
    for r in range(REPL):
        tg, ls = propose(states[r], states[r][3])
        if len(set(tg)) < K or len(set(map(str, ls))) < K:
            continue
        sc, sup = score_of(tg, ls); evals += 1
        if sc >= states[r][2] or rng.random() < math.exp((sc - states[r][2]) / temps[r]):
            states[r] = [tg, ls, sc, sup]
            if sc > best[0]:
                best = (sc, (list(tg), list(ls), sup))
    for r in range(REPL - 1):
        d = (states[r + 1][2] - states[r][2]) * (1 / temps[r] - 1 / temps[r + 1])
        if d >= 0 or rng.random() < math.exp(d):
            states[r], states[r + 1] = states[r + 1], states[r]
    hist[states[0][2]] += 1
    if (step + 1) % max(1, STEPS // 5) == 0:
        print(f"  step {step + 1}: best score {best[0]} (excess {best[0] - K}), coldest replica {states[0][2]}", flush=True)
glass = len(subs) / p ** (a - 1)
sc, (tg, ls, sup) = best
classes = collections.Counter((qrot(S), qdih(S)) for Ss in sup.values() for S in Ss) if sup else {}
print(f"RESULT QMIN={QMIN} N={N} D={D} a={a} e={e} p={p} K={K} free count {2 * (D - 2) / (a - 1):.1f}: best spread score {sc}, "
      f"excess {sc - K}; lines evaluated {evals}, expected glass hits over the run {glass * evals:.2e}; "
      f"best line bad challenges {len(sup) if sup else 0}, support classes (q_rot, q_dih) {dict(sorted(classes.items()))}",
      flush=True)
