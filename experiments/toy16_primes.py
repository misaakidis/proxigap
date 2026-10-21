"""Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 3): the extremal lines at every prime p = 1 mod 16 in (2^16, 2^18).

For each line and rung, Lambda_p under all 8 embeddings zeta -> g^j (the 8 primes above p) against the characteristic-0 value
(computed exactly through 8 embeddings modulo P0 = 469762049, as in toy16_census.py). A prime is exceptional for a line if some
embedding gives a different count; the harness records which primes, and whether the change is an accident (extra bad sets) or a
merge (fewer distinct challenges). Usage: python3 toy16_primes.py OUT.json [lo hi]       (about 20-40 minutes for the full band)
"""
import itertools, json, sys, time
import numpy as np

N = 16
P0 = 469762049

LINES = {  # syndrome terms (position j, exponent of zeta)
    "R2_449": ([(1, 0), (7, 0)], [(8, 0)], 2),
    "R2_448a": ([(1, 0)], [(2, 0), (8, 0)], 2),
    "R2_448b": ([(1, 0)], [(2, 0), (8, 1)], 2),
    "R2_448c": ([(1, 0), (7, 1)], [(8, 0)], 2),
    "R2_110": ([(1, 0), (4, 0)], [(5, 0), (8, 0)], 2),
    "R3_22": ([(1, 0), (8, 0)], [(3, 0), (6, 0)], 3),
    "R3_20": ([(1, 0), (8, 0)], [(2, 0), (7, 0)], 3),
    "R3_19": ([(1, 0), (2, 0)], [(3, 0), (4, 0)], 3),
    "R4_6": ([(1, 0), (7, 0)], [(3, 0), (5, 8)], 4),
}


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def root16(q):
    for h in range(2, q):
        g = pow(h, (q - 1) // 16, q)
        if pow(g, 8, q) != 1:
            return g


def sigma(q, z, t):
    Ts = np.array(list(itertools.combinations(range(N), t)), dtype=np.int64)
    pw = np.array([pow(z, i, q) for i in range(N)], dtype=np.int64)
    c = np.zeros((len(Ts), t + 1), dtype=np.int64); c[:, 0] = 1
    for j in range(t):
        r = pw[Ts[:, j]]
        new = np.zeros_like(c)
        new[:, 1:] = c[:, :-1]
        new = (new - (r[:, None] * c) % q) % q
        c = new
    return c


def modinv(b, q):
    r = np.ones_like(b); e = q - 2; b = b % q
    while e:
        if e & 1:
            r = r * b % q
        b = b * b % q; e >>= 1
    return r


def window(sig, s, a, t, q, z):
    A = np.zeros((sig.shape[0], a), dtype=np.int64)
    for j, ex in s:
        c = pow(z, ex % 16, q)
        for r in range(1, a + 1):
            i = j - r
            if 0 <= i <= t:
                A[:, r - 1] = (A[:, r - 1] + c * sig[:, i]) % q
    return A


def bad(sig, su, sw, a, t, q, z):
    A, B = window(sig, su, a, t, q, z), window(sig, sw, a, t, q, z)
    ok = np.ones(sig.shape[0], dtype=bool)
    for r in range(a):
        for r2 in range(r + 1, a):
            ok &= (A[:, r] * B[:, r2] - A[:, r2] * B[:, r]) % q == 0
    Bnz = (B != 0).any(axis=1)
    return A, B, ok, Bnz


def gammas(A, B, idx, q):
    Bi, Ai = B[idx], A[idx]
    rs = np.argmax(Bi != 0, axis=1)
    b = Bi[np.arange(len(idx)), rs]; aa = Ai[np.arange(len(idx)), rs]
    return (-aa * modinv(b, q)) % q


def char0(su, sw, a):
    t = 8 - a
    g = root16(P0)
    zs = [pow(g, j, P0) for j in range(1, 16, 2)]
    res = []
    for z in zs:
        sig = sigma(P0, z, t)
        res.append(bad(sig, su, sw, a, t, P0, z))
    ok = np.all([r[2] for r in res], axis=0)
    Bnz_any = np.any([r[3] for r in res], axis=0)
    Bnz_all = np.all([r[3] for r in res], axis=0)
    bad0 = ok & Bnz_any
    assert not (bad0 & ~Bnz_all).any()
    idx = np.nonzero(bad0)[0]
    G = np.stack([gammas(r[0], r[1], idx, P0) for r in res], axis=1)
    return set(idx.tolist()), len(np.unique(G, axis=0)) if len(idx) else 0


if __name__ == "__main__":
    out = sys.argv[1]
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 2 ** 16
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 2 ** 18
    t0 = time.time()
    ref = {}
    for name, (su, sw, a) in LINES.items():
        S0, lam0 = char0(su, sw, a)
        ref[name] = (S0, lam0)
        print(f"{name}: char 0 bad sets {len(S0)}, Lambda_0 = {lam0}", flush=True)
    primes = [q for q in range(lo + (1 - lo) % 16, hi, 16) if isprime(q)]
    print(f"{len(primes)} primes = 1 mod 16 in ({lo}, {hi})", flush=True)
    rec = {name: {"lam0": ref[name][1], "sets0": len(ref[name][0]), "exceptional": []} for name in LINES}
    sigcache = {}
    for n_, q in enumerate(primes):
        g = root16(q)
        zs = [pow(g, j, q) for j in range(1, 16, 2)]
        for name, (su, sw, a) in LINES.items():
            t = 8 - a
            S0, lam0 = ref[name]
            for k, z in enumerate(zs):
                key = (z, t)
                if key not in sigcache:
                    sigcache[key] = sigma(q, z, t)
                sig = sigcache[key]
                A, B, ok, Bnz = bad(sig, su, sw, a, t, q, z)
                idx = np.nonzero(ok & Bnz)[0]
                lam = len(np.unique(gammas(A, B, idx, q))) if len(idx) else 0
                S = set(idx.tolist())
                if lam != lam0 or S != S0:
                    rec[name]["exceptional"].append({"p": q, "emb": 2 * k + 1, "lam": lam, "extra": len(S - S0), "lost": len(S0 - S)})
        sigcache.clear()
        if n_ % 100 == 0:
            print(f"  {n_}/{len(primes)} p={q} ({time.time() - t0:.0f}s)", flush=True)
            json.dump(rec, open(out, "w"), indent=1)
    json.dump(rec, open(out, "w"), indent=1)
    for name in LINES:
        ex = rec[name]["exceptional"]
        ps = sorted({e["p"] for e in ex})
        print(f"{name}: Lambda_0 = {rec[name]['lam0']}; exceptional primes {len(ps)}: {ps[:20]}{' ...' if len(ps) > 20 else ''}")
    print(f"done ({time.time() - t0:.0f}s)")
