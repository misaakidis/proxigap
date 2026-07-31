#!/usr/bin/env python3
"""R124: the added single-flip dynamics layer -- reachability and connectivity of
the Q = 0 ground-state manifold.  A weight-preserving move is a SWAP (remove one
site, add one).  Exhaustive and exact.  House conventions."""
import itertools, math
from collections import deque

def Q0(n, t):
    m = n // 2
    return [frozenset(sum(([j, j+m] for j in S), []))
            for S in itertools.combinations(range(m), t//2)]

def B(c, n):
    m = n // 2
    return sum(1 for x in range(m) if (x in c) != ((x+m) in c))

for (n, t) in [(8,4), (12,6), (16,8), (16,4)]:
    if t % 2: continue
    m = n//2
    G = Q0(n, t); Gs = set(G)
    # (1) reachability from a generic configuration under swaps
    start = frozenset(range(t)); seen = {start}; dq = deque([start]); steps = {start: 0}; hit = None
    while dq:
        c = dq.popleft()
        if c in Gs: hit = steps[c]; break
        for x in c:
            for y in range(n):
                if y in c: continue
                d = frozenset((c - {x}) | {y})
                if d not in seen: seen.add(d); steps[d] = steps[c]+1; dq.append(d)
    # (2a) can any SINGLE swap stay inside Q = 0?
    single_ok = any(B(frozenset((c-{x})|{y}), n) == 0
                    for c in G for x in c for y in range(n) if y not in c)
    # (2b) connectivity under PAIR swaps
    adj = {c: [d for d in G if d != c and len(c - d) == 2] for c in G}
    seen2 = {G[0]}; dq = deque([G[0]])
    while dq:
        c = dq.popleft()
        for d in adj[c]:
            if d not in seen2: seen2.add(d); dq.append(d)
    print(f"n={n} t={t}: |Q=0| = {len(G)} = C({m},{t//2}) = {math.comb(m, t//2)}; "
          f"reachable in {hit} swaps; single-swap stays in Q=0: {single_ok}; "
          f"pair-swap connected: {len(seen2) == len(G)}  (Johnson J({m},{t//2}))")
