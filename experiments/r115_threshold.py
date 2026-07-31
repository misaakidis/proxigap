"""R115 item 2 -- the ONE-FITTED-UNIVERSAL-CONSTANT test, at MATCHED t/n.
R112 banked that the #139 three-cell n-trend is CONFOUNDED (t/n = 0.5, 0.25, 0.0625).
This runs the first DECONFOUNDED pair: (n,t) = (16,4) and (32,8), both t/n = 0.25,
same q, sweeping p to locate the last p with a SPORADIC (non-crystal) pair.
Exact integer arithmetic. House conventions."""
import itertools, sys, time
from collections import defaultdict

def gen(p, n):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if g != 1 and pow(g, n//2, p) != 1: return g
    raise RuntimeError

def d0(q):
    D = 1
    while D <= q: D *= 2
    return D

def sporadic_count(n, t, q, p):
    g = gen(p, n)
    pw = [[pow(g, (r*x) % n, p) for x in range(n)] for r in range(q+1)]
    D = d0(q); bs = n // D
    cos = [frozenset(range(j, n, D)) for j in range(D)]
    shells = ([frozenset().union(*s) for s in itertools.combinations(cos, t//bs)]
              if t % bs == 0 else [])
    B = defaultdict(list)
    for A in itertools.combinations(range(n), t):
        B[tuple(sum(pw[r][x] for x in A) % p for r in range(1, q+1))].append(A)
    tot = spor = 0
    for lst in B.values():
        if len(lst) < 2: continue
        for i in range(len(lst)):
            Ai = set(lst[i])
            for j in range(i+1, len(lst)):
                Bj = set(lst[j])
                if Ai & Bj: continue
                tot += 1
                dA = min((len(Ai - S) for S in shells), default=None)
                dB = min((len(Bj - S) for S in shells), default=None)
                if not (dA == 0 and dB == 0): spor += 1
    return tot, spor, len(shells)

def primes_1_mod(n, lo, hi):
    out = []
    for p in range(lo, hi):
        if p % n != 1: continue
        if all(p % d for d in range(2, int(p**.5)+1)): out.append(p)
    return out

print("MATCHED t/n = 0.25 : (n,t) = (16,4) and (32,8); q = 2 and q = 3")
for (n, t) in [(16, 4), (32, 8)]:
    for q in [2, 3]:
        ps = primes_1_mod(n, 2, 4000)[:14] if n == 16 else primes_1_mod(n, 2, 4000)[:9]
        row = []
        for p in ps:
            t0 = time.time()
            tot, spor, ns = sporadic_count(n, t, q, p)
            row.append((p, tot, spor))
            print(f"  n={n} t={t} q={q} p={p:>5}: pairs={tot:>7} sporadic={spor:>7} "
                  f"shells={ns}  [{time.time()-t0:.1f}s]", flush=True)
            if spor == 0 and len(row) >= 3 and all(r[2] == 0 for r in row[-3:]):
                print("    (three consecutive zeros -- crash located, stopping this row)")
                break
        last = [p for p, _, s in row if s > 0]
        print(f"  --> n={n} t={t} q={q}: LAST p with a sporadic = "
              f"{max(last) if last else 'none'}\n", flush=True)
