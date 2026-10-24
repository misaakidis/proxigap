import itertools, math, random, time
def is_prime(n):
    if n < 2: return False
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a % n == 0: continue
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def setup(n, bits):
    p = (1 << bits) // n * n + 1
    while not is_prime(p): p += n
    g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return p, [pow(w, i, p) for i in range(n)]
def bad_gammas(n, k, m, p, D, f1, f2):
    """distinct bad gamma over witnesses A of size m: syndromes s_f(A)_i = sum_{a in A} f(a) a^i / z_A'(a), i < h"""
    h = m - k
    out = set(); nwit = 0
    for A in itertools.combinations(range(n), m):
        xs = [D[i] for i in A]
        inv = []
        for a in xs:
            z = 1
            for b in xs:
                if b != a: z = z * (a - b) % p
            inv.append(pow(z, p - 2, p))
        s1 = [0] * h; s2 = [0] * h
        for idx, i in enumerate(A):
            a = xs[idx]; c1 = f1[i] * inv[idx] % p; c2 = f2[i] * inv[idx] % p; pw = 1
            for r in range(h):
                s1[r] = (s1[r] + c1 * pw) % p; s2[r] = (s2[r] + c2 * pw) % p; pw = pw * a % p
        j = next((r for r in range(h) if s2[r]), None)
        if j is None: continue
        gam = (-s1[j]) * pow(s2[j], p - 2, p) % p
        if all((s1[r] + gam * s2[r]) % p == 0 for r in range(h)):
            out.add(gam); nwit += 1
    return out, nwit
