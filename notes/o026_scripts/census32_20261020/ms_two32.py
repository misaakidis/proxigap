"""Two-term lines u = x^{k+1} + eps x^{N-1}, w = x^k at (N, a) = (32, 2), eps = zeta^m.  [P] (window rows): the minimal supports are
exactly the t-sets (t = N/2 - 2) with prod = -(-1)^t / eps, i.e. sum of indices = N/2 - m (mod N); no support has fewer than t points.
Here: exact fibre counts (DP), stabilisers in G_l (explicit fixed sets of the involutions of the 2-group G_l), parity-class closure
counts (DP), and a sampled check of the window statement at two primes."""
import sys, random, itertools, math
sys.argv = ['x', '32', '2', 'ms_lines_32_2_two.txt', 'ms_meta_32_2_two.json']
exec(open('ms_analyse.py').read().split("recs_all = {}")[0])
from functools import lru_cache
N = 32; L = 16; t = 14
def fibre_count(c, pts_pairs=None):
    # number of t-subsets of Z/N with sum = c mod N
    dp = [[0] * N for _ in range(t + 1)]; dp[0][0] = 1
    for k in range(N):
        for s in range(min(k + 1, t), 0, -1):
            row, prev = dp[s], dp[s - 1]
            for r in range(N):
                if prev[r]: row[(r + k) % N] += prev[r]
    return dp[t][c % N]
def closed_count(c, even_closed, odd_closed, nonempty=True):
    # t-subsets with sum c whose even part (resp. odd part) is antipodally closed and nonempty (when required)
    # DP over the 16 antipodal pairs {k, k+16}: a pair contributes 0, 1 (either point) or 2 points; parity of k fixed per pair
    dp = {(0, 0, 0, 0): 1}   # (size, sum, even_nonempty, odd_nonempty)
    for k in range(16):
        par = k % 2; closed = even_closed if par == 0 else odd_closed
        opts = [(0, 0)] + ([] if closed else [(1, k), (1, k + 16)]) + [(2, (2 * k + 16) % N)]
        new = {}
        for (sz, sm, ne, no), v in dp.items():
            for d, ds in opts:
                if sz + d > t: continue
                key = (sz + d, (sm + ds) % N, ne or (par == 0 and d > 0), no or (par == 1 and d > 0))
                new[key] = new.get(key, 0) + v
        dp = new
    tot = 0
    for (sz, sm, ne, no), v in dp.items():
        if sz != t or sm != c % N: continue
        if nonempty and ((even_closed and not ne) or (odd_closed and not no)): continue
        tot += v
    return tot
print("two-term lines (32,2): eps = zeta^m, G_l orders and fibre counts")
for li, m in [(0, 0), (1, 1)]:
    ln = LINES[li]; G = GL_ = line_stab(ln); c = (16 - m) % N
    fib = fibre_count(c)
    invol = [g for g in G if g != (0, 1) and act(g, act(g, set(range(3)))) == frozenset(range(3)) and act(g, act(g, set(range(N)))) == frozenset(range(N))]
    invol = [g for g in G if g != (0, 1) and all(((g[0] + g[1] * ((g[0] + g[1] * k) % N)) % N) == k for k in range(N))]
    stab_sets = set()
    for g in invol:
        orbs = orbits_of([(0, 1), g])
        for r in range(len(orbs) + 1):
            pass
        # all unions of orbits of size t with sum c
        sizes = [len(O) for O in orbs]
        def rec(i, chosen, sz, sm):
            if sz == t:
                if sm % N == c: stab_sets.add(frozenset().union(*chosen) if chosen else frozenset())
                return
            if i == len(orbs) or sz > t: return
            rec(i + 1, chosen, sz, sm)
            O = orbs[i]
            if sz + len(O) <= t: rec(i + 1, chosen + [O], sz + len(O), sm + sum(O))
        rec(0, [], 0, 0)
    ev = closed_count(c, True, False); od = closed_count(c, False, True); both = closed_count(c, True, True)
    stab_ev = sum(1 for E in stab_sets if all((k + 16) % N in E for k in E if k % 2 == 0) and any(k % 2 == 0 for k in E))
    stab_od = sum(1 for E in stab_sets if all((k + 16) % N in E for k in E if k % 2 == 1) and any(k % 2 == 1 for k in E))
    print("  m=%d: |G_l| = %d (involutions %d); minimal supports = fibre {sum = %d mod 32} = %d; nontrivial stabiliser %d; trivial %d" % (
        m, len(G), len(invol), c, fib, len(stab_sets), fib - len(stab_sets)))
    print("        parity class antipodally closed (nonempty): even %d, odd %d, both %d -> union %d; of them stabilised: even %d, odd %d" % (ev, od, both, ev + od - both, stab_ev, stab_od))
    # sampled window check at two primes
    rng = random.Random(m); okf = 0; okn = 0; oks = 0
    fib_samples = 0
    while fib_samples < 150:
        E = sorted(rng.sample(range(N), t))
        if sum(E) % N == c:
            fib_samples += 1; okf += (window_test(ln, E, P1) == 1 and window_test(ln, E, P2) == 1)
            okm = all(not is_support(ln, [x for x in E if x != y]) for y in E[:3])
            oks += okm
        elif rng.random() < 0.1: okn += (not is_support(ln, E))
    small = sum(1 for _ in range(300) if not is_support(ln, sorted(rng.sample(range(N), rng.randrange(8, t)))))
    print("        sampled: fibre sets rank one at both primes %d/150, first three deletions not supports %d/150; off-fibre 14-sets not supports (all %d tried); random sets of size 8..13 not supports %d/300" % (okf, oks, okn, small))
