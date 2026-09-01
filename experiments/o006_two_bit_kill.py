"""O006 — the mixed-member kill, complete in the depth chart.

  THE LADDER.  [Z^j] for j < d_S := min_{u in S} v(Psi(e_u)) annihilates
  Psi(F2^S) BY DIRECT IDENTITY on the generators -- so each is an explicit
  instance of SAFETY.md S117's criterion (some lambda with (Psi^T lambda)|_S = 0).
  This is NOT the leading-depth argument S117 retracted: annihilation is verified
  as an identity, not inferred from an empty leading depth.

  THE GENERAL LAW.  [Z^1] Psi(f) = (C(m,2)+1) f_1 + (n0 n1 + n1) f_0  for ALL f.
  At m = 2 mod 4 this is n1(n0+1) * [Z^0]f, so the depth-1 functional annihilates
  ALL of im Psi exactly when n1 is even (the even-split law).

  THE CEILING.  [Z^2] Psi(e_u) = (u mod 2) + a2 + b2 (m = 2 mod 4, n1 even).
  The (u mod 2) term is not constant on a mixed support, so
      every mixed phase member has d_S = 2 EXACTLY.
  (MK) quantifies over mixed members, so the ladder is two rungs on the open case.

  THE TWO BITS.  With E_s = C(M_s,2) + C(M_{s+h},2) (digit lemma) and
  |P1| = (m-4) P22 exactly over Z (and its odd-sum analogue even under the
  even-split law):
      [Z^0] target = |P0|      mod 2
      [Z^1] target = |P0^odd|  mod 2
  where P0 = disjoint equal-sum triple pairs.  So darkness on a mixed member
  requires |P0^even| and |P0^odd| both even -- and by the ceiling, nothing else.

Run: python3 experiments/o006_two_bit_kill.py
"""
import itertools
import random
from collections import Counter
from math import comb


def masks(N):
    return [sum(1 << i for i in range(N) if not (i >> b) & 1) for b in range(N.bit_length() - 1)]


def dep(F, N, M):
    for b in range(N.bit_length() - 1):
        F ^= (F >> (1 << b)) & M[b]
    return N if F == 0 else (F & -F).bit_length() - 1


def zco(v, h, M):
    F = sum(1 << i for i, c in enumerate(v) if c)
    for b in range(h.bit_length() - 1):
        F ^= (F >> (1 << b)) & M[b]
    return F


def conv(a, b, h):
    r = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[(i + j) % h] ^= 1
    return r


def dil(f, r, h):
    g = [0] * h
    for i, c in enumerate(f):
        if c:
            g[(r * i) % h] ^= 1
    return g


def ek(S, k, h):
    f = [0] * h
    for c in itertools.combinations(sorted(S), k):
        f[sum(c) % h] ^= 1
    return f


def psi(S, f, h):
    e1, e2 = ek(S, 1, h), ek(S, 2, h)
    return [a ^ b ^ c for a, b, c in zip(conv(e2, f, h), conv(e1, dil(f, 2, h), h), dil(f, 3, h))]


def is_phase(S, h, M2):
    F = 0
    for a, b, c in itertools.combinations(sorted(S), 3):
        F ^= 1 << ((a + b + c) % (2 * h))
    return dep(F, 2 * h, M2) >= h


def bits_and_P0(S, h):
    """the two target bits, and the P0 parities they should equal."""
    N = 2 * h
    M = [0] * N
    for a, b, c in itertools.combinations(sorted(S), 3):
        M[(a + b + c) % N] += 1
    E = [((M[s] - M[s + h]) // 2) % 2 for s in range(h)]
    b0 = sum(E) % 2
    b1 = sum(E[s] for s in range(h) if s % 2) % 2
    by = {}
    for t in itertools.combinations(sorted(S), 3):
        by.setdefault(sum(t) % N, []).append(set(t))
    P0 = P0o = P1 = P1o = 0
    for s, ts in by.items():
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                if ts[i] & ts[j]:
                    P1 += 1
                    P1o += s % 2
                else:
                    P0 += 1
                    P0o += s % 2
    return b0, b1, P0 % 2, P0o % 2, P1 % 2, P1o % 2


def check_z1_general(trials=400, seed=11):
    random.seed(seed)
    ok = n = 0
    for kappa in (3, 4, 5):
        h, M = 2 ** kappa, masks(2 ** kappa)
        for _ in range(trials):
            m = random.randint(3, h - 1)
            S = tuple(sorted(random.sample(range(h), m)))
            n0 = sum(1 for x in S if x % 2 == 0)
            n1 = m - n0
            f = [random.getrandbits(1) for _ in range(h)]
            F, Ff = zco(psi(S, f, h), h, M), zco(f, h, M)
            n += 1
            ok += ((F >> 1) & 1) == ((comb(m, 2) + 1) * ((Ff >> 1) & 1)
                                     + (n0 * n1 + n1) * (Ff & 1)) % 2
    return ok, n


if __name__ == "__main__":
    ok, n = check_z1_general()
    print(f"general  [Z^1]Psi(f) = (C(m,2)+1)f_1 + (n0n1+n1)f_0, every f : {ok}/{n}\n")

    print("the two bits against their P0 reductions, exhaustive census")
    print("  h  mass  n     [Z^0]  |P0|   [Z^1]  |P0^odd|   |P1|  |P1^odd|   ok")
    for kappa in (3, 4):
        h, M2 = 2 ** kappa, masks(2 ** (kappa + 1))
        tab = Counter()
        for m in range(3, h + 1):
            for S in itertools.combinations(range(h), m):
                if is_phase(S, h, M2):
                    tab[(m,) + bits_and_P0(S, h)] += 1
        for k, c in sorted(tab.items()):
            m, b0, b1, P0, P0o, P1, P1o = k
            print(f" {h:>3} {m:>4}  {c:<4}   {b0}      {P0}      {b1}       {P0o}        "
                  f"{P1}      {P1o}     {b0 == P0 and b1 == P0o}")
