# Galois groups of the folded cores (section 73.2): fold G'' mod (t^{2n}-1), strip t^2, the exact cyclotomic factors and the content,
# write the core R(t^4) = u^d S(u+1/u) and identify Gal(S/Q) and the cycle types of Core(t) by Frobenius (distinct-degree factorisation mod p).
import sys, random
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from shadow import build
from math import gcd as igcd
def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def fold(G2, n):
    f = [0] * (2 * n)
    for e, (a, b) in G2.items():
        assert a == 0, "G'' should be purely imaginary"
        f[e % (2 * n)] += b
    return f
def zdiv(P, D):                     # exact division in Z[t], P, D lists low->high, D monic; returns q or None
    P = P[:]; dD = len(D) - 1; q = [0] * (len(P) - dD)
    for e in range(len(P) - dD - 1, -1, -1):
        c = P[e + dD]; q[e] = c
        for j, d in enumerate(D): P[e + j] -= c * d
    if any(P): return None
    return q
def cyclo2(m):                      # Phi_{2m}(t) = t^m + 1 for m a power of two >= 1; Phi_1 = t - 1
    return [1] + [0] * (m - 1) + [1]
def core_of(ks, n):
    Q1, Q2, G = build(ks)
    G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    f = fold(G2, n)
    while f and f[-1] == 0: f.pop()
    assert f[0] == 0 and f[1] == 0; f = f[2:]                      # strip t^2
    es = {}
    m = n
    while m >= 1:
        e = 0
        while True:
            q = zdiv(f, cyclo2(m))
            if q is None: break
            f = q; e += 1
        es[2 * m] = e; m //= 2
    e = 0
    while True:
        q = zdiv(f, [-1, 1])
        if q is None: break
        f = q; e += 1
    es[1] = e
    c = 0
    for x in f: c = igcd(c, abs(x))
    f = [x // c for x in f]
    if f[-1] < 0: f = [-x for x in f]
    assert all(f[k] == 0 for k in range(len(f)) if k % 4), "core not in Z[t^4]"
    R = f[::4]
    assert R == R[::-1], "core not reciprocal"
    d = (len(R) - 1) // 2
    # S(v): u^{-d} R(u) = r_d + sum_{k>=1} r_{d+k} (u^k + u^-k), u^k + u^-k = V_k(v)
    V = [[2], [0, 1]]
    for k in range(2, d + 1):
        prev, pprev = V[-1], V[-2]
        nxt = [0] + prev; nxt = [x - (pprev[i] if i < len(pprev) else 0) for i, x in enumerate(nxt)]
        V.append(nxt)
    S = [0] * (d + 1); S[0] += R[d]
    for k in range(1, d + 1):
        for i, x in enumerate(V[k]): S[i] += R[d + k] * x
    return es, c, f, R, S
# polynomial arithmetic mod p
def pm_mod(a, b, p):
    a = a[:]; db = len(b) - 1; inv = pow(b[-1], p - 2, p)
    while len(a) - 1 >= db and a:
        c = a[-1] * inv % p; k = len(a) - 1 - db
        for j, bj in enumerate(b): a[k + j] = (a[k + j] - c * bj) % p
        while a and a[-1] == 0: a.pop()
    return a
def pm_mul(a, b, p):
    h = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): h[i + j] = (h[i + j] + x * y) % p
    return h
def pm_gcd(a, b, p):
    a = a[:]; b = b[:]
    while a and a[-1] == 0: a.pop()
    while b and b[-1] == 0: b.pop()
    while b: a, b = b, pm_mod(a, b, p)
    return a
def pm_powmod(base, e, f, p):
    res = [1]; base = pm_mod(base, f, p)
    while e:
        if e & 1: res = pm_mod(pm_mul(res, base, p), f, p)
        base = pm_mod(pm_mul(base, base, p), f, p); e >>= 1
    return res
def ddf_type(f, p):                 # cycle type of Frobenius at p (requires f squarefree mod p and full degree); returns None if not
    f = [x % p for x in f]
    if f[-1] == 0: return None
    inv = pow(f[-1], p - 2, p); f = [x * inv % p for x in f]
    df = [(i * x) % p for i, x in enumerate(f)][1:]
    if len(pm_gcd(f, df, p)) > 1: return None
    typ = []; g = f[:]; xp = [0, 1]; i = 1
    while len(g) - 1 >= 2 * i:
        xp = pm_powmod(xp, p, g, p)
        diff = xp[:] + [0] * max(0, 2 - len(xp)); diff[1] = (diff[1] - 1) % p
        while diff and diff[-1] == 0: diff.pop()
        h = pm_gcd(g, diff, p) if diff else g[:]
        if len(h) > 1:
            typ += [i] * ((len(h) - 1) // i)
            gg = g[:]; dh = len(h) - 1; invh = pow(h[-1], p - 2, p); qq = [0] * (len(gg) - dh)
            for e in range(len(gg) - dh - 1, -1, -1):
                c = gg[e + dh] * invh % p; qq[e] = c
                for j, hj in enumerate(h): gg[e + j] = (gg[e + j] - c * hj) % p
            g = qq
            if len(g) > 1: xp = pm_mod(xp, g, p)
        i += 1
    if len(g) > 1: typ.append(len(g) - 1)
    return tuple(sorted(typ, reverse=True))
def galois_report(S, label, nprimes=150, start=1000003):
    deg = len(S) - 1; types = {}; p = start; count = 0
    while count < nprimes:
        p += 2
        if not is_prime(p): continue
        t = ddf_type(S, p)
        if t is None: continue
        types[t] = types.get(t, 0) + 1; count += 1
    full_cycle = any(t == (deg,) for t in types)
    transposition = any(t == tuple([2] + [1] * (deg - 2)) for t in types)
    print(f"  {label}: degree {deg}; {len(types)} cycle types seen in {nprimes} primes; has {deg}-cycle: {full_cycle}; has transposition: {transposition}")
    print("    most common types:", sorted(types.items(), key=lambda kv: -kv[1])[:8])
    return types
if __name__ == "__main__":
    n = int(sys.argv[1])
    for s in sys.argv[2:]:
        ks = eval(s); es, c, core, R, S = core_of(ks, n)
        print(f"ks={ks} n={n}: exact e={ {m:e for m,e in es.items() if e} }, content {c}, core degree {len(core)-1} in t, {len(R)-1} in u=t^4, S degree {len(S)-1} in v=u+1/u")
        print("    S(v) =", S)
        galois_report(S, "S(v)")
        if len(core) - 1 <= 30: galois_report(core, "Core(t)", nprimes=60)
