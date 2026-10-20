"""T4_primes.py -- prime-ideal statistics of the minor at N = 16 (all 7712 nonzero), N = 32 (2000 random, seeded):
K(T) = number of degree-one prime ideals P = (p, zeta - omega), p = 1 mod N, p <= 2^20, with D(T) in P (distinct ideals);
compared with Poisson(mu), mu = n * sum_{p = 1 (N), p <= 2^20} 1/p (Mertens in the progression, all n ideals per prime), and with the
norm-wall mixture Poisson(mu_T), mu_T = n * sum_{p <= min(2^20, |N_odd(D(T))|)} 1/p.  The 2-adic part v_q(D) = v_2(N(D)) separately.
Output: T4_N{N}.npz, T4.out.  Runtime: ~1-2 min."""
import random, itertools, math
from collections import Counter
import numpy as np
import minor_core as M

LIM = 1 << 20
def primes_1modN(N, hi):
    sieve = bytearray([1]) * (hi + 1); sieve[0:2] = b'\x00\x00'
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
    return [p for p in range(N + 1, hi + 1, N) if sieve[p]]

def roots(N, p):
    g = 2
    while True:
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) == p - 1: break
        g += 1
    return [pow(w, k, p) for k in range(1, N, 2)]

out = open('T4.out', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')

for N in (16, 32):
    n = N // 2; t = N // 2 - 2
    P = primes_1modN(N, LIM)
    mu = n * sum(1.0 / p for p in P)
    cum = np.cumsum([n / p for p in P]); Parr = np.array(P)
    rt = {}
    rng = random.Random(99 + N)
    sets = [list(T) for T in itertools.combinations(range(N), t)] if N == 16 else [M.random_T(N, t, rng) for _ in range(2000)]
    K = []; V2 = []; MUT = []; OB = []
    for T in sets:
        c = M.minor(N, T)
        if not any(c): continue
        nm = abs(M.norm(c)); v = M.v2(nm); odd = nm >> v
        k = 0; rem = odd
        for p in P:
            if p > rem: break
            if rem % p == 0:
                while rem % p == 0: rem //= p
                if p not in rt: rt[p] = roots(N, p)
                k += sum(1 for w in rt[p] if sum(ci * pow(w, i, p) for i, ci in enumerate(c)) % p == 0)
        K.append(k); V2.append(v); OB.append(odd.bit_length())
        idx = np.searchsorted(Parr, min(odd, LIM), side='right')
        MUT.append(float(cum[idx - 1]) if idx > 0 else 0.0)
    K = np.array(K); MUT = np.array(MUT)
    say(f"N={N}: {len(K)} nonzero minors, {len(P)} primes = 1 mod {N} up to 2^20, Mertens mean mu = n*sum 1/p = {mu:.4f}")
    say(f"  observed mean K = {K.mean():.4f}, var = {K.var():.4f}; norm-wall mixture mean = {MUT.mean():.4f}")
    obs = Counter(K.tolist())
    pois = {k: len(K) * math.exp(-mu) * mu ** k / math.factorial(k) for k in range(max(obs) + 2)}
    mix = {k: float(np.sum(np.exp(-MUT) * MUT ** k / math.factorial(k))) for k in range(max(obs) + 2)}
    say("  K: observed / Poisson(mu) / norm-wall mixture: " + "; ".join(f"{k}: {obs.get(k,0)} / {pois[k]:.1f} / {mix[k]:.1f}" for k in range(max(obs) + 1)))
    say(f"  2-adic part v_q(D) = v_2(N(D)): {dict(sorted(Counter(V2).items()))}")
    say(f"  log2 of the odd part of |N(D)|: median {np.median(OB):.0f}, min {min(OB)}, max {max(OB)}")
    np.savez(f"T4_N{N}.npz", K=K, v2=np.array(V2), mut=MUT, mu=mu, odd_bits=np.array(OB))
out.close()
