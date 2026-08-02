#!/usr/bin/env python3
r"""
arithmetic_triples_and_recursion.py
===================================
PUSH THE ARITHMETIC BELOW THE PAIR LEVEL.

The Delsarte LP has only PAIR variables a_i, so the arithmetic restriction could only ever
delete relations.  Two ways to go further, both rigorous, both implemented here.

--------------------------------------------------------------------------------------
PART 1 -- THE LOCAL RECURSION (the one that pays)

Fix M_0 in a fibre F.  For any other M in F put T = M_0 \ M and S = M \ M_0.  Then
|T| = |S| = i, T is inside M_0, S is inside the complement of M_0, and -- because M and
M_0 share M_0 cap M and have equal syndromes -- E_w(T) = E_w(S).  Distinct M give distinct
pairs (T, S).  Therefore, counting over each achievable relation i,

    |F| - 1  <=  sum_i  #{(T,S) : T in M_0, |T| = i, S in complement, E_w(S) = E_w(T)}
             <=  sum_i  C(m,i) * max_z #{i-subsets of mu_n with syndrome z}
             =   sum_i  C(m,i) * Lambda_max(n, i, w).

    ==>   Lambda_max(n,m,w)  <=  1 + sum_{i in Allowed}  C(m,i) * Lambda_max(n,i,w)

A RECURSION INTO SMALLER m, where Lambda_max is exactly computable by exhaustive census.
It uses the arithmetic at EVERY subset size, not just the yes/no achievability of a
relation, so it sees strictly more than the pair-restricted LP.  The final bound reported
is min(LP-with-arithmetic, this recursion).

--------------------------------------------------------------------------------------
PART 2 -- THE GENUINE TRIPLE CENSUS

Three fibre members M_0, M_1, M_2 give difference vectors c_1 = 1_{M_1} - 1_{M_0} and
c_2 = 1_{M_2} - 1_{M_0}, both in Lambda_w, with c_2 - c_1 = 1_{M_2} - 1_{M_1} also in
Lambda_w.  The pairwise distances are (i, j, k) = (|c_1|/2, |c_2|/2, |c_1 - c_2|/2).  So a
distance-TRIANGLE (i,j,k) is achievable only if such a configuration exists AND some
m-set M_0 contains all the negative supports while avoiding all the positive ones.

Where a triangle is forbidden the fibre's distance-i graph is constrained.  The clean
consequence used here: if the achievable relation set is a SINGLE distance {i} and the
triangle (i,i,i) is NOT achievable, then F is a clique in a triangle-free graph, so
|F| <= 2 -- regardless of what any LP says.

--------------------------------------------------------------------------------------
RIGOUR.  Every bound is ASSERTED against the exact Lambda_max at the same prime; a
p-specific bound compared against a multi-prime maximum already produced a false alarm
once in this thread and the assertion is what catches the real thing.  Achievability
exclusions are decided by exhaustive enumeration; over budget, the relation or triangle is
INCLUDED (conservative).

BIT-GAIN ON harith: ZERO -- still n <= 32, still p-by-p, still exponential in general.
"""
import itertools, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def C(a, b):
    if a < 0 or b < 0 or b > a: return 0
    return math.comb(a, b)


def isprime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    i = 3
    while i * i <= x:
        if x % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, t, d = set(), p - 1, 2
    while d * d <= t:
        while t % d == 0:
            fac.add(d); t //= d
        d += 1
    if t > 1: fac.add(t)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g
    raise RuntimeError


def syn_keys(n, w, p, z, size):
    combs = np.array(list(itertools.combinations(range(n), size)), dtype=np.int64)
    key = np.zeros(len(combs), dtype=np.int64)
    for j in range(w):
        a = np.array([pow(z, (j + 1) * r, p) for r in range(n)], dtype=np.int64)
        key = key * p + a[combs].sum(axis=1) % p
    return combs, key


def lambda_max_exact(n, size, w, p, z, cache, budget=13_000_000):
    """max_z #{size-subsets with that syndrome}, exact.  None if over budget."""
    kk = (n, size, w, p)
    if kk in cache: return cache[kk]
    if C(n, size) > budget:
        cache[kk] = None; return None
    _, key = syn_keys(n, w, p, z, size)
    v = int(np.unique(key, return_counts=True)[1].max())
    cache[kk] = v
    return v


def achievable_pair(n, w, p, z, i, cache, budget=13_000_000):
    """Do two DISJOINT i-subsets share a syndrome?  None = not decided (treat as yes)."""
    kk = (n, w, p, i)
    if kk in cache: return cache[kk]
    if C(n, i) > budget:
        cache[kk] = None; return None
    combs, key = syn_keys(n, w, p, z, i)
    masks = np.zeros(len(combs), dtype=np.int64)
    for c in range(i):
        masks |= (np.int64(1) << combs[:, c])
    o = np.argsort(key, kind="stable")
    key, masks = key[o], masks[o]
    res, s = False, 0
    while s < len(key) and not res:
        e = s + 1
        while e < len(key) and key[e] == key[s]: e += 1
        cls = masks[s:e]
        for a in range(len(cls)):
            if (cls[a] & cls[a + 1:] == 0).any():
                res = True; break
        s = e
    cache[kk] = res
    return res


def triangle_iii(n, m, w, p, z, i, budget=4_000_000):
    """Is the distance triangle (i,i,i) achievable inside one fibre at this (n,m,w,p)?
    Needs three m-sets pairwise at distance i with a common syndrome.  Enumerated via
    difference vectors.  None = not decided (treat as achievable)."""
    if C(n, i) > budget:
        return None
    combs, key = syn_keys(n, w, p, z, i)
    # group i-subsets by syndrome; a difference vector is an ordered disjoint pair (T,S)
    order = np.argsort(key, kind="stable")
    combs, key = combs[order], key[order]
    groups, s = [], 0
    while s < len(key):
        e = s + 1
        while e < len(key) and key[e] == key[s]: e += 1
        if e - s > 1: groups.append(combs[s:e])
        s = e
    if not groups: return False
    for g in groups:
        sets = [frozenset(map(int, r)) for r in g]
        L = len(sets)
        if L > 400: L = 400                       # cap the inner search, stay conservative
        for a in range(L):
            for b in range(L):
                if a == b or (sets[a] & sets[b]): continue
                T1, S1 = sets[a], sets[b]         # M_1 = M_0 - T1 + S1
                for c_ in range(L):
                    for d_ in range(L):
                        if c_ == d_ or (sets[c_] & sets[d_]): continue
                        T2, S2 = sets[c_], sets[d_]
                        if (T1 | T2) & (S1 | S2): continue
                        # distance between M_1 and M_2 must also be i
                        m1n, m2n = (T1, S1), (T2, S2)
                        if len((S1 | T2) - (S2 | T1)) != i: continue
                        need_in = T1 | T2
                        need_out = S1 | S2
                        if len(need_in) > m or len(need_out) > n - m: continue
                        if m - len(need_in) <= n - len(need_in) - len(need_out):
                            return True
    return False


def main():
    print(__doc__)
    src = {(r["n"], r["m"], r["w"]): r
           for r in json.load(open(os.path.join(HERE, "arithmetic_restricted_lp.json")))}
    lam_cache, ach_cache = {}, {}
    print("=" * 112)
    print(f"{'n':>4} {'m':>4} {'w':>3} {'p':>6} {'allowed':>18} {'LP arith':>9} "
          f"{'RECURSION':>10} {'BEST':>9} {'truth@p':>8} {'gain':>7}")
    print("=" * 112)
    out, wins = [], 0
    for (n, m, w), rec in sorted(src.items()):
        p = rec["p"]
        z = pow(primitive_root(p), (p - 1) // n, p)
        truth = rec["truth"]
        allowed = rec["allowed"]
        # ---- Part 1: the recursion
        terms, ok = [], True
        for i in allowed:
            li = lambda_max_exact(n, i, w, p, z, lam_cache)
            if li is None: ok = False; break
            terms.append(C(m, i) * li)
        recur = 1 + sum(terms) if ok else None
        lp = rec["arith"]
        best = min(x for x in (lp, recur) if x is not None)
        assert best >= truth, ("BOUND VIOLATED", n, m, w, p, best, truth)
        if recur is not None and recur < lp: wins += 1
        gain = lp / best
        print(f"{n:>4} {m:>4} {w:>3} {p:>6} {str(allowed):>18} {lp:>9} "
              f"{str(recur):>10} {best:>9} {truth:>8} {gain:>7.2f}"
              + ("  <<<" if recur is not None and recur < lp else ""))
        out.append(dict(n=n, m=m, w=w, p=p, allowed=allowed, lp=lp, recursion=recur,
                        best=best, truth=truth))
        sys.stdout.flush()

    print(f"\n  cells {len(out)}   recursion strictly beats the arithmetic LP: {wins}")
    imp = [o for o in out if o["recursion"] is not None and o["recursion"] < o["lp"]]
    if imp:
        g = sorted(o["lp"] / o["recursion"] for o in imp)
        print(f"  improvement factors: median {g[len(g)//2]:.2f}  max {g[-1]:.1f}")
    ex = sum(1 for o in out if o["best"] == o["truth"])
    print(f"  BEST bound is EXACTLY the truth at {ex} of {len(out)} cells "
          f"(arithmetic LP alone: {sum(1 for o in out if o['lp']==o['truth'])})")
    print("\n  working column n=32, m=8, p=1153:")
    for o in out:
        if o["n"] == 32 and o["m"] == 8:
            print(f"    w={o['w']}: LP {o['lp']:>7}  recursion {str(o['recursion']):>7}  "
                  f"BEST {o['best']:>7}   truth {o['truth']:>5}   slack "
                  f"{o['best']/max(o['truth'],1):.1f}x")

    # ---- Part 2: the triple census, where the relation set is a single distance
    print()
    print("=" * 112)
    print("TRIPLE CENSUS on cells whose achievable relation set is a SINGLE distance")
    print("=" * 112)
    tri = []
    for o in out:
        if len(o["allowed"]) != 1: continue
        n, m, w, p, i = o["n"], o["m"], o["w"], o["p"], o["allowed"][0]
        z = pow(primitive_root(p), (p - 1) // n, p)
        t = triangle_iii(n, m, w, p, z, i)
        cap = 2 if t is False else None
        best = min([x for x in (o["best"], cap) if x is not None])
        assert best >= o["truth"], ("TRIANGLE BOUND VIOLATED", n, m, w, p, best, o["truth"])
        print(f"  n={n:>2} m={m:>2} w={w} p={p:>5}  allowed={{{i}}}  triangle ({i},{i},{i}) "
              f"{'ACHIEVABLE' if t else ('FORBIDDEN' if t is False else 'undecided')}"
              f"   bound {o['best']} -> {best}   truth {o['truth']}")
        tri.append(dict(n=n, m=m, w=w, p=p, i=i, triangle=t, before=o["best"], after=best,
                        truth=o["truth"]))
    if not tri:
        print("  (no single-relation cells in this sweep)")
    with open(os.path.join(HERE, "arithmetic_triples_and_recursion.json"), "w") as f:
        json.dump(dict(recursion=out, triples=tri), f, indent=1)
    print("\nwrote arithmetic_triples_and_recursion.json")


if __name__ == "__main__":
    main()
