#!/usr/bin/env python3
r"""THE GAP SHAPE AS A FREQUENCY SET: profiles, two metrics, and what depends on what.

FRAME.  The gap is a set K of frequencies; A is a solution iff p_k(A) = 0 for all
k in K.  Equivalently 1_A lies in the CYCLIC CODE over F_p of length n with
defining zero set K -- and we are counting its BINARY vectors.  Two shapes:

    INTERVAL   K = {1..h}            <- the prize
    BALL_s     K = {nonzero multiples of 2^s}   <- exactly solvable

By Theorem T a condition at k = 2^t k' (k' odd) constrains level t = v_2(k)
alone.  So K decomposes into a LEVEL PROFILE
    c_t := #{k in K : v_2(k) = t},   capacity_t := #{k : v_2(k) = t} = n/2^{t+1},
    tau_t := c_t / capacity_t        (the SATURATION of level t).

THREE STRUCTURAL CLAIMS, TESTED HERE.

(P1) [PROVED] The CHAR-0 solution set depends only on the LEVEL SET
     T = v_2(K), not on the frequencies.  Proof: over Z, p_k(A) = 0 with
     k = 2^t k' says sum_y v_t(y) y^{k'} = 0 in Z[zeta_m], m = n/2^t; k' is odd
     hence invertible mod m, so y -> y^{k'} permutes mu_m and commutes with
     negation; writing in the basis with zeta^{m/2} = -1 forces v_t symmetric,
     independently of k'.  So char-0 rigidity cannot see anything finer than T.

(P2) [PROVED] N(K) = N(uK) for every odd u: dilation is an automorphism of the
     whole problem.  So counts are constant on dilation classes.

(P3) [OPEN, pre-registered] The accidental count relative to annealed should
     DEGRADE as the profile moves to deeper levels: BALLPLUS found level-0
     (odd) conditions annealed on the nose and deeper levels suppressed.  So
     ordering shapes by their profile should order their accidental ratios.

THE OBSERVATION THAT MOTIVATED THIS.  For the interval,
    c_t = #{k <= h : v_2(k) = t} ~ h/2^{t+1},   capacity_t = n/2^{t+1},
so  tau_t ~ h/n  -- CONSTANT ACROSS EVERY LEVEL IT TOUCHES.  The interval is the
FIXED POINT of the fold's action on gap shapes (K -> K/2 maps {1..h} to
{1..h/2}: same shape, half the size, half the domain).  That is exactly why the
height bite h*b vs (n/2)log s is scale-invariant under descent -- the recorded
no-go is a statement about the SHAPE of the interval, not about heights.
Equivalently: K = {1..h} is a ball in the ARCHIMEDEAN metric on Z/n while the
tower is the 2-ADIC one, and an archimedean ball is 2-adically generic.
BALL_s is the opposite extreme: tau_t = 1 for t >= s and 0 below -- saturated
levels, which force v_s constant with no arithmetic content at all.
"""
import math
from collections import Counter, defaultdict


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def gen(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    assert pow(w, n // 2, p) == p - 1
    return w


def zero_sets(n, p):
    """Zmask[A] = bitmask over k=1..n-1 of the frequencies where p_k(A) = 0."""
    w = gen(p, n)
    dom = [pow(w, e, p) for e in range(n)]
    N = 1 << n
    full = (1 << (n - 1)) - 1
    Z = [0] * N
    Z[0] = full          # the empty set satisfies EVERY condition (p_k(empty) = 0)
    for k in range(1, n):
        pw = [pow(dom[e], k, p) for e in range(n)]
        arr = [0] * N
        bit = 1 << (k - 1)
        for mask in range(1, N):
            low = mask & -mask
            arr[mask] = (arr[mask ^ low] + pw[low.bit_length() - 1]) % p
            if arr[mask] == 0:
                Z[mask] |= bit
    return Z


def sym_levels(n):
    """S[A] = bitmask over t of the levels where v_t is symmetric."""
    b = n.bit_length() - 1
    N = 1 << n
    S = [0] * N
    for t in range(b):
        m = n >> t
        half = m >> 1
        bit = 1 << t
        for mask in range(N):
            ok = True
            for e in range(half):
                a = c = 0
                for i in range(e, n, m):
                    a += (mask >> i) & 1
                for i in range(e + half, n, m):
                    c += (mask >> i) & 1
                if a != c:
                    ok = False
                    break
            if ok:
                S[mask] |= bit
    return S


def profile(K, n):
    c = Counter()
    for k in K:
        c[(k & -k).bit_length() - 1] += 1
    return tuple(c.get(t, 0) for t in range(n.bit_length() - 1))


def main():
    n = 16
    b = n.bit_length() - 1
    print("=" * 104)
    print(f"GAP SHAPES AS FREQUENCY SETS   (n = {n}, all K of size 1 and 2)")
    print("=" * 104)

    S = sym_levels(n)
    symcount = Counter(S)

    def char0(T):
        need = sum(1 << t for t in T)
        return sum(v for s, v in symcount.items() if s & need == need)

    for p in (17, 97, 193, 641):
        if (p - 1) % n:
            continue
        Z = zero_sets(n, p)
        zc = Counter(Z)
        print(f"\n  p = {p}   (distinct zero-sets: {len(zc)})")

        def NK(K):
            need = sum(1 << (k - 1) for k in K)
            return sum(v for z, v in zc.items() if z & need == need)

        # (P2) dilation invariance
        bad = 0
        for k1 in range(1, n):
            for k2 in range(k1 + 1, n):
                base = NK((k1, k2))
                for u in range(3, n, 2):
                    kk = tuple(sorted({(k1 * u) % n, (k2 * u) % n}))
                    if 0 in kk or len(kk) < 2:
                        continue
                    if NK(kk) != base:
                        bad += 1
        print(f"    (P2) dilation invariance N(K) = N(uK): "
              f"{'HOLDS' if bad == 0 else f'{bad} VIOLATIONS'}")

        # (P1) char-0 depends only on the level set
        byT = defaultdict(set)
        for k1 in range(1, n):
            for k2 in range(k1 + 1, n):
                T = frozenset(((k & -k).bit_length() - 1) for k in (k1, k2))
                byT[T].add(char0(T))
        print(f"    (P1) char-0 count is a function of T = v2(K) alone: "
              f"{'HOLDS by construction; values ' + str({tuple(sorted(t)): list(v)[0] for t, v in sorted(byT.items(), key=lambda z: sorted(z[0]))})}")

        # (P3) accidental ratio by profile, size-2 shapes
        rows = defaultdict(list)
        for k1 in range(1, n):
            for k2 in range(k1 + 1, n):
                K = (k1, k2)
                pr = profile(K, n)
                T = sorted({(k & -k).bit_length() - 1 for k in K})
                c0 = char0(T)
                tot = NK(K)
                assert tot >= c0, f"char-p count {tot} below char-0 count {c0} at K={K}"
                ann = ((1 << n) - c0) / p ** 2
                rows[pr].append((tot, c0, (tot - c0) / ann if ann > 0 else float("nan")))
        print(f"    {'profile (c_0..c_3)':>20} {'#shapes':>8} {'char-0':>9} {'N(K) min':>9}"
              f" {'N(K) max':>9} {'accidental max':>15} {'acc/annealed max':>17}")
        for pr in sorted(rows, key=lambda z: (-z[0], -z[1] if len(z) > 1 else 0)):
            v = rows[pr]
            T = sorted(t for t in range(b) if pr[t])
            print(f"    {str(pr):>20} {len(v):>8} {char0(T):>9}"
                  f" {min(x[0] for x in v):>9} {max(x[0] for x in v):>9}"
                  f" {max(x[0] - x[1] for x in v):>15} {max(x[2] for x in v):>17.3f}")

    # the prize-scale profile of the interval
    print("\n" + "=" * 104)
    print("THE INTERVAL'S SATURATION PROFILE AT THE PRIZE  (n = 2^20, rho = 1/2, mid-strip)")
    print("=" * 104)
    N, h = 2 ** 20, 21475
    print(f"  {'level t':>8} {'c_t = #{k<=h : v2(k)=t}':>24} {'capacity n/2^(t+1)':>20}"
          f" {'tau_t = c_t/capacity':>21}")
    for t in (0, 1, 2, 5, 10, 13, 14):
        c = sum(1 for kk in range(1, h + 1) if ((kk & -kk).bit_length() - 1) == t) \
            if h < 10 ** 6 else 0
        cap = N >> (t + 1)
        print(f"  {t:>8} {c:>24} {cap:>20} {c / cap:>21.6f}")
    print(f"\n  h/n = {h / N:.6f}  -- tau_t is CONSTANT at h/n across every level the")
    print("  interval touches.  The interval is the FIXED POINT of the fold on gap shapes")
    print("  (K -> K/2 sends {1..h} to {1..h/2}), which is exactly why the height bite is")
    print("  scale-invariant under descent.  Ball_s is the opposite: tau_t = 1 for t >= s.")


if __name__ == "__main__":
    main()
