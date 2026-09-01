"""O001 — the Boolean/ANF chart of the safety record.

Every claim of THE_BOOLEAN_CHART.md, checked here.

  (1) THE TWO STRUCTURES:  {a : x+a == x XOR a  for all x}  ==  {0, h}.
  (2) THE TRANSFORM:  depth in F2[Y]/(Y^N - 1) is the least integer j whose
      up-set (superset-XOR) parity is odd -- the Mobius transform IS the depth
      chart; the Hadamard/QFT is singular mod 2 and has no char-2 avatar.
  (3) THE ADDRESS ULTRAMETRIC:  v(1 + y^d) = 2^{v2(d)}.
  (4) THE ULTRAMETRIC ENERGY:  Delta(S) = sum_{i<j} 2^{v2(a_i - a_j)}
      = C(m,2) + sum_{t>=1} 2^{t-1} * (pairs congruent mod 2^t)
      = depth of the antichain determinant prod (y^{a_i} + y^{a_j}).
  (5) THE BOOLEAN FOLD IDENTITY:  with X_a = (1+z)^a and T split by its bottom
      bit into P (evens, halved) and Q (odds, halved),
          e3(X) = A(z^2) + (1+z) B(z^2),
          A = e3(P) + (1+w) e2(Q) e1(P),   B = e1(Q) e2(P) + (1+w) e3(Q),
      and  phase at conductor 2h  <=>  A = B = 0 mod w^{h/2}  -- two record
      conditions one octave down.
  (6) THE CENSUS:  phase shadows at h = 8, 16 (exhaustive), their ANF degree,
      their bit-slice parities, and THE EVEN-SPLIT LAW (n0, n1 both even).

Run: python3 experiments/o001_boolean_chart.py
"""
import itertools
import random
from collections import Counter
from math import comb


# ---------------------------------------------------------------- transforms
def upset(f, N):
    """F_j = XOR over i superset j of f_i -- the depth transform."""
    F = f[:]
    for b in range(N.bit_length() - 1):
        bit = 1 << b
        for i in range(N):
            if not (i & bit):
                F[i] ^= F[i | bit]
    return F


def subset(f, N):
    """a_j = XOR over i subset j of f_i -- the ANF transform."""
    A = f[:]
    for b in range(N.bit_length() - 1):
        bit = 1 << b
        for i in range(N):
            if i & bit:
                A[i] ^= A[i ^ bit]
    return A


def depth(f, N):
    F = upset(f, N)
    for j in range(N):
        if F[j]:
            return j
    return N


def anf_degree(S, kappa):
    h = 1 << kappa
    f = [0] * h
    for a in S:
        f[a] = 1
    A = subset(f, h)
    return max((bin(j).count("1") for j in range(h) if A[j]), default=-1)


# ------------------------------------------------------------------ the ring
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


def xpow(a, N):
    """(1 + z)^a mod z^N"""
    r, base, e = one(N), one(N), a
    if N > 1:
        base[1] = 1
    while e:
        if e & 1:
            r = mul(r, base, N)
        base = mul(base, base, N)
        e >>= 1
    return r


def elem(polys, k, N):
    acc = [0] * N
    for combo in itertools.combinations(range(len(polys)), k):
        t = one(N)
        for i in combo:
            t = mul(t, polys[i], N)
        acc = [x ^ y for x, y in zip(acc, t)]
    return acc


def poly_depth(f):
    for i, c in enumerate(f):
        if c:
            return i
    return len(f)


# --------------------------------------------------------------- the objects
def v2(x):
    x = abs(x)
    if x == 0:
        return 99
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def e3_bits(T, n):
    M = [0] * n
    for a, b, c in itertools.combinations(sorted(T), 3):
        M[(a + b + c) % n] ^= 1
    return M


def is_phase(S, h):
    return depth(e3_bits(list(S), 2 * h), 2 * h) >= h


def delta_direct(S):
    return sum(2 ** v2(a - b) for a, b in itertools.combinations(sorted(S), 2))


def delta_closed(S, kappa):
    tot = comb(len(S), 2)
    for t in range(1, kappa + 1):
        c = Counter(a % (2 ** t) for a in S)
        tot += 2 ** (t - 1) * sum(comb(v, 2) for v in c.values())
    return tot


def slice_parities(S, kappa):
    return tuple(sum(1 for a in S if not (a >> b) & 1) % 2 for b in range(kappa))


# ------------------------------------------------------------------- checks
def check_structures():
    for kappa in range(1, 7):
        h, n = 2 ** kappa, 2 ** (kappa + 1)
        agree = [a for a in range(n) if all((x + a) % n == (x ^ a) for x in range(n))]
        assert agree == [0, h], (kappa, agree)
    return "kappa = 1..6"


def check_transform():
    random.seed(1)
    for N in (8, 16, 32):
        for _ in range(200):
            f = [random.getrandbits(1) for _ in range(N)]
            assert upset(f, N) == [sum(f[i] * comb(i, j) for i in range(N)) % 2 for j in range(N)]
    return "up-set XOR == binomial transform [z^j] f, N = 8,16,32"


def check_ultrametric():
    for kappa in range(2, 7):
        h = 2 ** kappa
        for d in range(1, h):
            f = [0] * h
            f[0] ^= 1
            f[d] ^= 1
            assert depth(f, h) == 2 ** v2(d), (h, d)
    return "kappa = 2..6, every d"


def check_energy(trials=300):
    random.seed(3)
    capped = 0
    for kappa in (3, 4, 5):
        h = 2 ** kappa
        for _ in range(trials):
            S = random.sample(range(h), random.randint(2, min(h, 6)))
            d = delta_direct(S)
            assert d == delta_closed(S, kappa), S
            prod = one(h)
            for a, b in itertools.combinations(sorted(S), 2):
                f = [0] * h
                f[a] ^= 1
                f[b] ^= 1
                prod = [x ^ y for x, y in zip([0] * h, mulcyc(prod, f, h))]
            dd = depth(prod, h)
            if d >= h:
                capped += 1
            else:
                assert dd == d, (S, d, dd)
    return f"{3 * trials} sets, {capped} at the wall"


def mulcyc(a, b, h):
    r = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[(i + j) % h] ^= 1
    return r


def check_fold_identity(trials=400):
    random.seed(4)
    for kappa in (2, 3, 4):
        N = 2 ** (kappa + 1)
        for _ in range(trials):
            T = random.sample(range(N), random.randint(3, min(N, 9)))
            X = [xpow(a, N) for a in T]
            P = [xpow(a // 2, N) for a in T if a % 2 == 0]
            Q = [xpow((a - 1) // 2, N) for a in T if a % 2 == 1]
            wp = one(N)
            wp[1] ^= 1
            A = [x ^ y for x, y in zip(elem(P, 3, N), mul(mul(wp, elem(Q, 2, N), N), elem(P, 1, N), N))]
            B = [x ^ y for x, y in zip(mul(elem(Q, 1, N), elem(P, 2, N), N), mul(wp, elem(Q, 3, N), N))]
            z = [0] * N
            z[1] = 1
            lift = lambda f: [f[i // 2] if i % 2 == 0 else 0 for i in range(N)]
            rhs = [x ^ y for x, y in zip(lift(A), mul([a ^ b for a, b in zip(one(N), z)], lift(B), N))]
            assert elem(X, 3, N) == rhs, sorted(T)
    return "kappa = 2,3,4"


def check_fold_criterion(trials=3000):
    random.seed(5)
    for kappa in (3, 4):
        h, N = 2 ** kappa, 2 ** (kappa + 3)
        for _ in range(trials):
            S = random.sample(range(h), random.randint(3, min(h, 8)))
            T = [a + h * random.getrandbits(1) for a in S]
            lhs = poly_depth(elem([xpow(a, N) for a in T], 3, N)) >= h
            P = [xpow(a // 2, N) for a in T if a % 2 == 0]
            Q = [xpow((a - 1) // 2, N) for a in T if a % 2 == 1]
            wp = one(N)
            wp[1] ^= 1
            A = [x ^ y for x, y in zip(elem(P, 3, N), mul(mul(wp, elem(Q, 2, N), N), elem(P, 1, N), N))]
            B = [x ^ y for x, y in zip(mul(elem(Q, 1, N), elem(P, 2, N), N), mul(wp, elem(Q, 3, N), N))]
            assert lhs == (poly_depth(A) >= h // 2 and poly_depth(B) >= h // 2), sorted(T)
    return "kappa = 3,4"


def census(kappa):
    h = 2 ** kappa
    rows = []
    for m in range(3, h + 1):
        for S in itertools.combinations(range(h), m):
            if is_phase(S, h):
                rows.append((S, m, anf_degree(S, kappa), delta_direct(S), slice_parities(S, kappa)))
    return rows


if __name__ == "__main__":
    print("1. two group structures agree exactly on {0,h} :", check_structures())
    print("2. Mobius == depth transform             :", check_transform())
    print("   (Hadamard mod 2 = [[1,1],[1,1]], rank 1 -- the QFT has no char-2 avatar)")
    print("3. address ultrametric v(1+y^d)=2^{v2(d)} :", check_ultrametric())
    print("4. Delta(S) direct == closed == det depth :", check_energy())
    print("5. Boolean fold identity                  :", check_fold_identity())
    print("   phase(2h) <=> A,B = 0 mod w^(h/2)      :", check_fold_criterion())

    print("\n6. THE EXHAUSTIVE PHASE CENSUS, in ANF coordinates")
    for kappa in (3, 4):
        rows = census(kappa)
        print(f"   h={2**kappa}: {len(rows)} phase shadows | masses {sorted(set(r[1] for r in rows))}"
              f" | ANF degrees {sorted(set(r[2] for r in rows))} (kappa-1 = {kappa-1})")
        print(f"        bit-slice parity vectors: {dict(Counter(r[4] for r in rows))}")
        print(f"        n0 = |S cap evens| even on {sum(1 for r in rows if r[4][0]==0)}/{len(rows)}"
              f"   <- THE EVEN-SPLIT LAW")
        print(f"        Delta(S) spectrum: {dict(sorted(Counter(r[3] for r in rows).items()))}")


# ---------------------------------------------------------------------------
# 7. THE FALSIFIER for the even-split law: targeted search over n0 ODD.
#    Run with `python3 experiments/o001_boolean_chart.py --falsify [budget]`.
#    Recorded in THE_BOOLEAN_CHART.md 6: h=8,16 exhaustive (0 of 8,128 at h=16);
#    h=32 -> 1,428,051 targeted, 0 phase vs control 871/200,000 = 0.436% (~6,219
#    expected); h=64 -> 880,235 targeted, 0 phase vs control 222/200,000 (~977).
# ---------------------------------------------------------------------------
def falsify(kappa, budget, seed=31):
    h = 2 ** kappa
    ev = [a for a in range(h) if a % 2 == 0]
    od = [a for a in range(h) if a % 2 == 1]
    masses = [m for m in range(6, h + 1) if m % 4 == 2]
    random.seed(seed + kappa)
    ctrl = max(budget // 10, 1000)
    c = sum(1 for _ in range(ctrl)
            if is_phase(tuple(random.sample(range(h), random.choice(masses))), h))
    tested = hits = 0
    for _ in range(budget):
        m = random.choice(masses)
        n0 = random.randrange(1, min(m, len(ev)) + 1, 2)
        n1 = m - n0
        if n1 < 0 or n1 > len(od):
            continue
        tested += 1
        if is_phase(tuple(sorted(random.sample(ev, n0) + random.sample(od, n1))), h):
            hits += 1
    return tested, hits, c, ctrl


if __name__ == "__main__" and "--falsify" in __import__("sys").argv:
    import sys
    budget = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 200_000
    for kappa in (5, 6):
        t, hits, c, ctrl = falsify(kappa, budget)
        print(f"h={2**kappa}: control {c}/{ctrl} phase ({c/ctrl:.5f}); "
              f"targeted n0-odd {t} tested, {hits} phase "
              f"(expected if law false ~{t*c/ctrl:.0f})")
