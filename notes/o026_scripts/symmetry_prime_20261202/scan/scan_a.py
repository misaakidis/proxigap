"""Prime scan of the per-line accident law on RS[mu_16, 8], a = 3, t = 5 (D = 8).
Line = 5 prescribed free incidences (T_i, z_i). Residual = distinct challenges from free, non-sunflower supports.
Excess = residual - 5 (accidents). Compare with Poisson(lambda), lambda = (#free supports)/p^2."""
import sys, json, random, math
import numpy as np
sys.path.insert(0, "/home/marios/source/proxigap/experiments")
import dyadic_line_residual_search as S
S.N = 16
N, k, a = 16, 8, int(sys.argv[5]) if len(sys.argv) > 5 else 3

def classify(K, free, Ts, u, v, p, prescribed):
    idx, z = S.bad(K, u, v, p)
    sets = [frozenset(Ts[n]) for n in idx]
    cand = {}
    for T in sets:
        for x in range(N):
            if x not in T:
                Sx = T | {x}; cand[Sx] = cand.get(Sx, 0) + 1
    sun = set(); setset = set(sets)
    for Sx, c in cand.items():
        if c >= 3:
            for x in Sx:
                T = Sx - {x}
                if T in setset: sun.add(T)
    struct = set(int(zz) for T, zz, n in zip(sets, z, idx) if (not free[n]) or T in sun)
    pres = set(prescribed)
    acc = []   # accidents: free, non-sunflower, not prescribed, challenge not structured
    resz = set()
    for T, zz, n in zip(sets, z, idx):
        if free[n] and T not in sun and int(zz) not in struct:
            resz.add(int(zz))
            if n not in pres:
                acc.append((n, int(zz)))
    return len(resz), acc, len(sun), len(struct)

def run(p, samples, restarts, iters, seed):
    random.seed(seed); np.random.seed(seed)
    D, t, Ts, K, free = S.setup(N, k, a, p)
    fidx = np.where(free)[0]; r = (2 * (N - k) - 1) // a
    lam = len(fidx) / p**2
    out = {"p": p, "lambda": lam, "n_free": int(len(fidx))}
    # 1. random lines
    hist = {}; overl = {}; nacc = 0; ntried = 0; chist = {}; fhist = {}
    for _ in range(samples):
        pairs = [(int(random.choice(fidx)), random.randrange(p)) for _ in range(r)]
        L = S.line_through(K, pairs, p, D)
        if L is None: continue
        ntried += 1
        res, acc, _, _ = classify(K, free, Ts, *L, p, [q for q, _ in pairs])
        ex = max(res - r, 0); hist[ex] = hist.get(ex, 0) + 1
        ch = fa = 0
        for n, _ in acc:
            o = max(len(set(Ts[n]) & set(Ts[q])) for q, _ in pairs); overl[o] = overl.get(o, 0) + 1; nacc += 1
            if o == 4: ch += 1
            else: fa += 1
        chist[ch] = chist.get(ch, 0) + 1; fhist[fa] = fhist.get(fa, 0) + 1
    out["random_hist"] = hist; out["chord_hist"] = chist; out["far_hist"] = fhist; out["random_lines"] = ntried; out["acc_overlap"] = overl
    # 2. adversarial
    finals = {}; best = 0; best_acc_overlap = {}
    for _ in range(restarts):
        pairs = [(int(random.choice(fidx)), random.randrange(p)) for _ in range(r)]
        L = S.line_through(K, pairs, p, D)
        if L is None: continue
        cur, acc, _, _ = classify(K, free, Ts, *L, p, [q for q, _ in pairs])
        for _ in range(iters):
            q = list(pairs); q[random.randrange(r)] = (int(random.choice(fidx)), random.randrange(p))
            L2 = S.line_through(K, q, p, D)
            if L2 is None: continue
            s, acc2, _, _ = classify(K, free, Ts, *L2, p, [x for x, _ in q])
            if s >= cur: pairs, cur, L, acc = q, s, L2, acc2
        finals[cur - r] = finals.get(cur - r, 0) + 1; best = max(best, cur - r)
        for n, _ in acc:
            o = max(len(set(Ts[n]) & set(Ts[q])) for q, _ in pairs); best_acc_overlap[o] = best_acc_overlap.get(o, 0) + 1
    out["adv_final_excess"] = finals; out["adv_max_excess"] = best; out["adv_acc_overlap"] = best_acc_overlap
    return out

if __name__ == "__main__":
    p = int(sys.argv[1]); samples = int(sys.argv[2]); restarts = int(sys.argv[3]); iters = int(sys.argv[4])
    o = run(p, samples, restarts, iters, seed=p)
    print(json.dumps(o), flush=True)
