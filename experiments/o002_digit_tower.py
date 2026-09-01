"""O002 — the w-digits of the level-below criterion: what they are, what
generates them, and what they force.

  (1) LOCALIZATION.  digit i of phase = #{triples of T whose sum (mod 2h)
      contains i bitwise} mod 2, and it depends ONLY on the occupancy of the
      residue classes mod 2^bitlen(i).  Digits climb the 2-adic tree, one
      level per bit of i; phase = the whole tree down to depth kappa.

  (2) THE GENERATOR.  The record-vector fold: for k = 1,2,3,
          e_k(X) = A_k(z^2) + (1 + z) B_k(z^2),
          A1 = e1(U),                      B1 = e1(V)
          A2 = e2(U) + (1+w) e2(V),        B2 = e1(U) e1(V)
          A3 = e3(U) + (1+w) e2(V) e1(U),  B3 = e1(V) e2(U) + (1+w) e3(V)
      with U = evens halved, V = (odds-1) halved.  The digits are not a list
      to grind: they are this one map iterated.

  (3) PAIR-FREENESS AT EVERY DEPTH.  A class mod 2^t inside Z/2h holds
      2^(kappa+1-t) points forming 2^(kappa-t) antipodal pairs, so pair-freeness
      caps every depth-t class count at 2^(kappa-t).

  (4) WHAT THEY FORCE.  Bounded depth does not force the even-split law; with
      the cap at t = kappa-1 it is forced at mass 14 (kappa=4) but not at mass
      6 or 10 -- the low-mass law is a LAST-OCTAVE statement.

Run: python3 experiments/o002_digit_tower.py
"""
import itertools
import random
from math import comb


# --------------------------------------------------------------- (1) digits
def triple_counts(c, M):
    """N[s] = # 3-subsets with class-sum = s (mod M), from class counts c."""
    N = [0] * M
    nz = [p for p in range(len(c)) if c[p]]
    for p in nz:
        if c[p] >= 3:
            N[(3 * p) % M] += comb(c[p], 3)
        if c[p] >= 2:
            for q in nz:
                if q != p:
                    N[(2 * p + q) % M] += comb(c[p], 2) * c[q]
    for p, q, r in itertools.combinations(nz, 3):
        N[(p + q + r) % M] += c[p] * c[q] * c[r]
    return N


def digits_from_counts(c, t):
    M = 1 << t
    N = triple_counts(c, M)
    return [sum(N[s] for s in range(M) if (s & i) == i) % 2 for i in range(M)]


def digits_from_config(T, h, t):
    n = 2 * h
    N = [0] * n
    for a, b, c in itertools.combinations(sorted(T), 3):
        N[(a + b + c) % n] += 1
    return [sum(N[s] for s in range(n) if (s & i) == i) % 2 for i in range(1 << t)]


def check_localization(trials=300):
    random.seed(2)
    tot = 0
    for kappa in (3, 4, 5):
        h, n = 2 ** kappa, 2 ** (kappa + 1)
        for _ in range(trials):
            T = random.sample(range(n), random.randint(3, min(n, 12)))
            for t in (1, 2, 3):
                if (1 << t) > n:
                    continue
                c = [0] * (1 << t)
                for a in T:
                    c[a % (1 << t)] += 1
                assert digits_from_counts(c, t) == digits_from_config(T, h, t)
                tot += 1
    return tot


# ------------------------------------------------------------ (2) generator
def mul(a, b, N):
    r = [0] * N
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj and i + j < N:
                    r[i + j] ^= 1
    return r


def one(N):
    r = [0] * N
    r[0] = 1
    return r


def xp(a, N):
    r, base, e = one(N), one(N), a
    if N > 1:
        base[1] = 1
    while e:
        if e & 1:
            r = mul(r, base, N)
        base = mul(base, base, N)
        e >>= 1
    return r


def elem(P, k, N):
    acc = [0] * N
    for c in itertools.combinations(range(len(P)), k):
        t = one(N)
        for i in c:
            t = mul(t, P[i], N)
        acc = [x ^ y for x, y in zip(acc, t)]
    return acc


def add(*fs):
    r = [0] * len(fs[0])
    for f in fs:
        r = [x ^ y for x, y in zip(r, f)]
    return r


def check_generator(trials=400):
    random.seed(8)
    tot = 0
    for kappa in (2, 3, 4):
        N = 2 ** (kappa + 1)
        for _ in range(trials):
            T = random.sample(range(N), random.randint(3, min(N, 9)))
            X = [xp(a, N) for a in T]
            P = [xp(a // 2, N) for a in T if a % 2 == 0]
            Q = [xp((a - 1) // 2, N) for a in T if a % 2 == 1]
            w1 = one(N)
            w1[1] ^= 1
            z = [0] * N
            z[1] = 1
            z1 = add(one(N), z)
            lift = lambda f: [f[i // 2] if i % 2 == 0 else 0 for i in range(N)]
            pairs = [
                (elem(P, 1, N), elem(Q, 1, N)),
                (add(elem(P, 2, N), mul(w1, elem(Q, 2, N), N)), mul(elem(P, 1, N), elem(Q, 1, N), N)),
                (add(elem(P, 3, N), mul(mul(w1, elem(Q, 2, N), N), elem(P, 1, N), N)),
                 add(mul(elem(Q, 1, N), elem(P, 2, N), N), mul(w1, elem(Q, 3, N), N))),
            ]
            for k, (A, B) in enumerate(pairs, start=1):
                assert elem(X, k, N) == add(lift(A), mul(z1, lift(B), N)), (sorted(T), k)
                tot += 1
    return tot


# ------------------------------------------------------------- (4) forcing
def capped_vectors(m, K, cap):
    def rec(i, rem, acc):
        if i == K - 1:
            if rem <= cap:
                yield acc + [rem]
            return
        for v in range(min(cap, rem) + 1):
            yield from rec(i + 1, rem - v, acc + [v])
    yield from rec(0, m, [])


def forcing(kappa, m):
    """at t = kappa-1 with the pair-free cap 2^(kappa-t) = 2: passing vectors,
    and how many of them have n0 odd (0 => the law is forced there)."""
    t = kappa - 1
    K, cap = 1 << t, 2 ** (kappa - t)
    passing = odd = 0
    for c in capped_vectors(m, K, cap):
        if any(digits_from_counts(c, t)):
            continue
        passing += 1
        odd += sum(c[q] for q in range(K) if q % 2 == 0) % 2
    return passing, odd


if __name__ == "__main__":
    print("1. digit i depends only on the mod-2^bitlen(i) occupancy :",
          f"{check_localization()} checks, 0 failures")
    print("2. record-vector fold e_k(X) = A_k(z^2)+(1+z)B_k(z^2), k=1,2,3 :",
          f"{check_generator()} checks, 0 failures")
    print("\n4. forcing at t = kappa-1 with the pair-free cap")
    print("   kappa  mass   vectors passing digits<2^t   of which n0 odd")
    for kappa in (4,):
        for m in (6, 10, 14):
            p, o = forcing(kappa, m)
            print(f"     {kappa}     {m:>2}    {p:>10}                {o:>10}"
                  f"{'   <- FORCED' if o == 0 else ''}")
