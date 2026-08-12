"""The energy and orbit of accidental primes.

E(v) = log w(v) - (2/m) log N(v) = (1/m) log( w^m / N^2 )   [exact, >= 0 by AM-GM]
     = D_KL( uniform || normalized conjugate-intensity spectrum of v ).

Census at u=16 (m=8, exhaustive) and u=32 (m=16, weight-capped canonical),
recording for every split prime q = 1 mod u the minimal energy it can be
carried at, its level v2(q-1), and the 2-adic depth of the norm.
"""
import math, sys
from collections import defaultdict

def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    """Norm_{Q(zeta_u)/Q}(V_v(zeta_u)) for u = 2m, via the negacyclic tower."""
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i * c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

def factor(n):
    f = {}
    n = abs(n)
    d = 2
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0)+1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0)+1
    return f

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def energy(w, N, m):
    """E = (1/m) log(w^m / N^2). Exact rational inside the log."""
    if N == 0: return None
    return (m*math.log(w) - 2*math.log(abs(N))) / m

def gen(m, wmax):
    """Canonical ternary vectors: v_0 = +1 (kills the negacyclic shift+sign
    orbit down to <= a few reps), weight <= wmax."""
    v = [0]*m; v[0] = 1
    def rec(pos, w):
        yield tuple(v)
        if pos == m or w == wmax: return
        for nxt in range(pos, m):
            for s in (1, -1):
                v[nxt] = s
                yield from rec(nxt+1, w+1)
            v[nxt] = 0
    yield from rec(1, 1)

def census(m, wmax, label):
    u = 2*m
    print(f"\n{'='*72}\n{label}: u={u}, m={m}, weight <= {wmax}\n{'='*72}")
    # per split prime q = 1 mod u: min energy, the (w,N,v2) achieving it
    best = {}
    # global energy stats by weight
    by_w = defaultdict(list)
    # residue-degree histogram of ALL prime factors seen
    degcount = defaultdict(int)
    nvec = 0
    for v in gen(m, wmax):
        w = sum(1 for x in v if x)
        N = tnorm(v)
        if N == 0: continue
        nvec += 1
        E = energy(w, N, m)
        by_w[w].append(E)
        d2 = v2(abs(N))
        for q, e in factor(N).items():
            if q == 2: continue
            f = 1
            # residue degree of q in Q(zeta_u) = ord_u(q)
            if math.gcd(q, u) == 1:
                f, x = 1, q % u
                while x != 1: x = x*q % u; f += 1
            degcount[f] += 1
            if f == 1:  # split -> accidental prime
                cur = best.get(q)
                if cur is None or E < cur[0]:
                    best[q] = (E, w, N, d2, v)
    print(f"vectors: {nvec}   distinct split (accidental) primes: {len(best)}")
    print(f"residue-degree histogram of prime factors (f = ord_u(q)):")
    for f in sorted(degcount):
        print(f"    f={f:3d}  count={degcount[f]}")

    print(f"\nenergy by weight  (E = log w - (2/m) log N):")
    print(f"  {'w':>3} {'count':>8} {'min E':>10} {'median E':>10} {'max E':>10}")
    for w in sorted(by_w):
        a = sorted(by_w[w])
        print(f"  {w:>3} {len(a):>8} {a[0]:>10.5f} {a[len(a)//2]:>10.5f} {a[-1]:>10.5f}")

    print(f"\naccidental primes, by minimal energy (lowest 25):")
    print(f"  {'q':>12} {'lvl':>4} {'E_min':>9} {'w':>3} {'v2(N)':>6} {'q^(2/m)':>9} {'w/floor':>8}")
    rows = sorted(best.items(), key=lambda kv: kv[1][0])
    for q, (E, w, N, d2, v) in rows[:25]:
        fl = q**(2.0/m)
        print(f"  {q:>12} {v2(q-1):>4} {E:>9.5f} {w:>3} {d2:>6} {fl:>9.4f} {w/fl:>8.4f}")

    # the E>0 theorem: no accident with q > m can be flat
    flat = [q for q, (E, w, N, d2, v) in best.items() if E < 1e-12]
    print(f"\n  split primes carried at E = 0 exactly: {sorted(flat) if flat else 'NONE'}")
    big = [q for q in best if q > m]
    zero_big = [q for q in big if best[q][0] < 1e-12]
    print(f"  split primes q > m = {m}: {len(big)};  of those at E = 0: {len(zero_big)}")

    # energy vs level
    lvl = defaultdict(list)
    for q, (E, w, N, d2, v) in best.items():
        lvl[v2(q-1)].append(E)
    print(f"\n  E_min by crystal level k(q) = v2(q-1):")
    for k in sorted(lvl):
        a = sorted(lvl[k])
        print(f"    k={k:>3}  primes={len(a):>5}  min={a[0]:.5f}  median={a[len(a)//2]:.5f}")

    # the 2-adic floor: w >= (2^{v2(N)} * q)^{2/m}
    print(f"\n  2-adic floor check   w >= (2^v2(N) * q)^(2/m):")
    bad = 0; tight = []
    for q, (E, w, N, d2, v) in best.items():
        floor2 = (2.0**d2 * q)**(2.0/m)
        if w + 1e-9 < floor2: bad += 1
        tight.append((w/floor2, q, w, d2))
    tight.sort()
    print(f"    violations: {bad} / {len(best)}")
    for r, q, w, d2 in tight[:5]:
        print(f"    tightest: q={q} w={w} v2(N)={d2}  ratio w/floor = {r:.4f}")
    return best, by_w

if __name__ == "__main__":
    census(8, 8, "EXHAUSTIVE")
    census(16, 6, "CANONICAL, weight-capped")
