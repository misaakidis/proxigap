"""Exact committee form (DISCUSSION 38.4) in Z[zeta_2n], cleared of denominators:
   D * G = i^(N-5) sum_S G(S) prod_{t not in S} c(x_t) prod_{S x S^c}(x_s + x_t) * (D / prod_{S x S^c}(x_s - x_t)),
   D = prod_{a<b}(x_a - x_b).  Returns the list of cleared committee terms D*T_S (numpy int64 vectors) and D."""
import itertools
import numpy as np
from fastcyc import Fast


def cleared_terms(F, ks):
    n, N = F.n, len(ks)
    X = [F.mono(k) for k in ks]
    m = lambda a, b: F.mul(a, b)
    one = F.mono(0)
    D = one
    for a, b in itertools.combinations(range(N), 2):
        D = m(D, X[a] - X[b])
    c = [F.mono(2 * k) + F.mono(-2 * k) for k in ks]
    ipow = F.mono((N - 5) * (n // 2))
    terms = {}
    for S in itertools.combinations(range(N), 5):
        Sc = [t for t in range(N) if t not in S]
        t_ = F.G([ks[s] for s in S])
        for t in Sc:
            t_ = m(t_, c[t])
        sign = 1
        for s in S:
            for t in Sc:
                t_ = m(t_, X[s] + X[t])
                if s > t:
                    sign = -sign
        for a, b in itertools.combinations(range(N), 2):
            if (a in S) == (b in S):
                t_ = m(t_, X[a] - X[b])
        terms[S] = sign * m(ipow, t_)
    return terms, D


if __name__ == "__main__":
    import random, sys, time
    for n in (64, 128):
        F = Fast(n); rng = random.Random(n)
        t0 = time.time()
        for _ in range(4):
            cs = rng.sample(range(1, n, 4), 7)
            ks = [c + n * rng.randrange(2) for c in cs]
            terms, D = cleared_terms(F, ks)
            tot = sum(terms.values())
            assert list(tot) == list(F.mul(D, F.G(ks))), (n, ks)
            vD = F.val(D)
            E = lambda S: sum(2 ** ((((ks[a] - ks[b]) % (2 * n)) & -((ks[a] - ks[b]) % (2 * n))).bit_length() - 1) for a, b in itertools.combinations(S, 2))
            assert all(F.val(T) - vD == 28 + n + E(S) for S, T in terms.items())
        print(n, 'exact committee form verified (D*G = sum of cleared terms) and v(T_S) = 4N + n + E(S) on 4 lifted sets', round(time.time() - t0, 1), 's')
