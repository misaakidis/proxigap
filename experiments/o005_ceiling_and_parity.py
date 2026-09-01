"""O005 — the certificate ladder's ceiling, and what the bottom rung really is.

  (1) THE CERTIFICATE CEILING.  [Z^2] Psi(e_u) = (u mod 2) + a2 + b2 at
      m = 2 mod 4 with n1 even, where a2 = #{x in S : bit1(x)=1} and
      b2 = #{pairs of S : bit1(sum)=1}.  The (u mod 2) term is not constant on a
      mixed support, so a MIXED member cannot have d_S >= 3:
          every mixed phase member has d_S = 2 EXACTLY.
      (MK) quantifies over mixed members, so on the whole open case the ladder
      has exactly two rungs -- deepening d_S is not available there.

  (2) THE PARITY REDUCTION.  The digit lemma E_s = C(M_s,2) + C(M_{s+h},2)
      gives w = sum_s C(M_s,2) = |P1| + |P0| mod 2, where P1 / P0 are the
      equal-sum triple pairs sharing a vertex / disjoint.  And

          |P1| = (m - 4) * P22      EXACTLY over Z

      (one line: |P1| = sum_{a in S}(P22 - r(a)); every equal-sum 2-subset pair
      has 4 distinct elements so sum_a r(a) = 4*P22).  At even mass |P1| is even,
      hence

          w = |P0| mod 2

      -- the depth-0 certificate is EXACTLY the parity of the number of DISJOINT
      equal-sum triple pairs.  P0 is SAFETY_CHAIN 6's "last unstructured object
      of safety(3)"; only its parity is needed.

Run: python3 experiments/o005_ceiling_and_parity.py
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


def psi_e(S, u, h):
    e = [0] * h
    e[u] = 1
    e1, e2 = ek(S, 1, h), ek(S, 2, h)
    return [a ^ b ^ c for a, b, c in zip(conv(e2, e, h), conv(e1, dil(e, 2, h), h), dil(e, 3, h))]


def zco(v, h, M):
    F = sum(1 << i for i, c in enumerate(v) if c)
    for b in range(h.bit_length() - 1):
        F ^= (F >> (1 << b)) & M[b]
    return F


def triple_pairs(S, N):
    """(|P1|, |P0|): equal-sum distinct triple pairs sharing a vertex / disjoint."""
    by = {}
    for t in itertools.combinations(sorted(S), 3):
        by.setdefault(sum(t) % N, []).append(set(t))
    P1 = P0 = 0
    for ts in by.values():
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                if ts[i] & ts[j]:
                    P1 += 1
                else:
                    P0 += 1
    return P1, P0


def P22(S, N):
    by = {}
    for p in itertools.combinations(sorted(S), 2):
        by.setdefault(sum(p) % N, []).append(p)
    return sum(len(v) * (len(v) - 1) // 2 for v in by.values())


def is_phase(S, h, M2):
    F = 0
    for a, b, c in itertools.combinations(sorted(S), 3):
        F ^= 1 << ((a + b + c) % (2 * h))
    return dep(F, 2 * h, M2) >= h


def kill_weight(S, h):
    N = 2 * h
    M = [0] * N
    for a, b, c in itertools.combinations(sorted(S), 3):
        M[(a + b + c) % N] += 1
    return sum(((M[s] - M[s + h]) // 2) % 2 for s in range(h))


# --------------------------------------------------------------------- checks
def check_z2(trials=1500, seed=6):
    random.seed(seed)
    ok = n = 0
    for kappa in (3, 4, 5):
        h, M = 2 ** kappa, masks(2 ** kappa)
        for _ in range(trials):
            m = random.randint(3, h - 1)
            S = tuple(sorted(random.sample(range(h), m)))
            n0 = sum(1 for x in S if x % 2 == 0)
            n1 = m - n0
            if m % 4 != 2 or n1 % 2:
                continue
            a2 = sum(1 for x in S if (x >> 1) & 1) % 2
            b2 = sum(1 for x, y in itertools.combinations(S, 2) if (((x + y) % h) >> 1) & 1) % 2
            for u in S[:4]:
                F = zco(psi_e(S, u, h), h, M)
                n += 1
                ok += ((F >> 2) & 1) == ((u % 2) + a2 + b2) % 2
    return ok, n


def check_p1(trials=200, seed=1):
    random.seed(seed)
    ok = n = 0
    for kappa in (3, 4, 5):
        h, N = 2 ** kappa, 2 ** (kappa + 1)
        for _ in range(trials):
            m = random.randint(4, min(h, 11))
            S = sorted(random.sample(range(h), m))
            P1, _ = triple_pairs(S, N)
            n += 1
            ok += P1 == (m - 4) * P22(S, N)
    return ok, n


if __name__ == "__main__":
    ok, n = check_z2()
    print(f"1. [Z^2] Psi(e_u) = (u mod 2) + a2 + b2   (m=2 mod 4, n1 even) : {ok}/{n}")
    print("   => a MIXED support forces d_S = 2 exactly\n")

    print("   d_S by parity type, exhaustive census:")
    for kappa in (3, 4):
        h, M, M2 = 2 ** kappa, masks(2 ** kappa), masks(2 ** (kappa + 1))
        tab = Counter()
        for m in range(3, h + 1):
            for S in itertools.combinations(range(h), m):
                if not is_phase(S, h, M2):
                    continue
                dS = min(dep(sum(1 << i for i, c in enumerate(psi_e(S, u, h)) if c), h, M) for u in S)
                tab[(len(S), "mixed" if len({x % 2 for x in S}) == 2 else "mono", dS)] += 1
        print(f"     h={h}: {dict(sorted(tab.items()))}")

    ok, n = check_p1()
    print(f"\n2. |P1| = (m-4)*P22 exactly over Z : {ok}/{n}")
    print("   => at even mass |P1| is even, so w = |P0| mod 2\n")
    print("   the depth-0 certificate, exhaustive census:")
    for kappa in (3, 4):
        h, N, M2 = 2 ** kappa, 2 ** (kappa + 1), masks(2 ** (kappa + 1))
        tab = Counter()
        for m in range(3, h + 1):
            for S in itertools.combinations(range(h), m):
                if not is_phase(S, h, M2):
                    continue
                _, P0 = triple_pairs(S, N)
                w = kill_weight(S, h)
                tab[(m, w % 2, P0 % 2, w % 2 == P0 % 2)] += 1
        print(f"     h={h}: (mass, w mod 2, |P0| mod 2, agree) -> {dict(sorted(tab.items()))}")
