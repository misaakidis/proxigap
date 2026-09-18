"""Who sits in the origin cell?  The pair-free sets T with e_j(T) = e_{j+1}(T) = 0 in F_p (n = 32), by rotation orbit, with
  - mirror symmetry (T = c - T), - the 2-adic depth profile over Q-bar and the exact norms of the two records,
  - the distance (number of points to move) to the nearest t-set with an EXACT window e_j = e_{j+1} = 0 in Z[zeta],
and the same distance for a control sample of random pair-free sets."""
import itertools, random, sys, collections
sys.path.insert(0, 'experiments')
from ns1006i_td_lib import es
from ns1006g_two_metrics import val
from ns1006k_budget import norm
from ns1006l_joint_budget import factor
n = 32; h = 16
def origin_sets(p, t, j):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]; out = []
    for T in itertools.combinations(range(n), t):
        if any((a + h) % n in T for a in T): continue
        e = [1] + [0] * t
        for i in T:
            x = X[i]
            for k in range(t, 0, -1): e[k] = (e[k] + x * e[k - 1]) % p
        if e[j] == 0 and e[j + 1] == 0: out.append(T)
    return out
def exact_windows(t, j):
    S = set()
    for T in itertools.combinations(range(n), t):
        if 0 not in T: continue                                   # up to rotation
        e = es(n, T)
        if not any(e[j]) and not any(e[j + 1]): S.add(T)
    full = set()
    for T in S:
        for c in range(n): full.add(tuple(sorted((x + c) % n for x in T)))
    return full
def dist(T, E, t):
    Ts = set(T)
    return min(t - len(Ts & set(U)) for U in E) if E else None
def orbits(sets):
    seen = set(); reps = []
    for T in sets:
        if T in seen: continue
        orb = {tuple(sorted((x + c) % n for x in T)) for c in range(n)}
        seen |= orb; reps.append(min(orb))
    return reps
if __name__ == "__main__":
    random.seed(7)
    for (p, t, j) in ((97, 6, 1), (97, 7, 3), (193, 7, 2)):
        O = origin_sets(p, t, j); reps = orbits(O); E = exact_windows(t, j)
        print(f"\np={p} t={t} window ({j},{j+1}): {len(O)} origin sets in {len(reps)} rotation orbits; exact-window {t}-sets over Q-bar: {len(E)}")
        dd = collections.Counter()
        for T in reps:
            e = es(n, T)
            mir = any(tuple(sorted((c - x) % n for x in T)) == tuple(sorted(T)) for c in range(n))
            prof = [val(n, e[k]) for k in range(1, t)]
            Ns = [dict(factor(abs(norm(list(e[k]))) >> val(n, e[k]))) for k in (j, j + 1)]
            d = dist(T, E, t); dd[d] += 1
            print(f"   {T}  mirror={mir}  depth profile {prof}  odd norms {Ns}  distance to exact window: {d}")
        ctrl = collections.Counter()
        pool = [T for T in itertools.combinations(range(n), t) if not any((a + h) % n in T for a in T)]
        for T in random.sample(pool, 300): ctrl[dist(T, E, t)] += 1
        print(f"   distance histogram  origin orbits: {dict(sorted(dd.items()))}   control (300 random pair-free): {dict(sorted(ctrl.items()))}")
