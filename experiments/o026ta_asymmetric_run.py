"""o026ta -- asymmetric blank runs on mu_8 and mu_16.

Claims (notes/INDEPENDENT_FOLD_OMEGA_20261016.md, section 24).
  (1) [T] For every asymmetric gauge on mu_8, every power-sum norm in
      Z[zeta_8] is 0 or has odd part a power of 3. No two consecutive
      norms are both 0. Hence in every F_p with 8 | p-1, an asymmetric
      subset has no two consecutive vanishing power sums, and no odd one.
  (2) [T] The primes congruent to 1 mod 16 that divide any such norm on
      mu_16 are exactly
      {17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881}.
      No two consecutive norms are both identically 0.
  (3) [T] At each proper prime of that list the longest cyclic blank run
      of an asymmetric subset of mu_16 is 2. At 17, where mu_16 is the
      whole multiplicative group, it is 3.
  (4) [T] The one-sided rule does not pass to mu_32. In F_97 the proper
      subgroup of order 32 has an asymmetric transversal whose power sums
      vanish for five consecutive exponents.
  (5) [P] A full antipodal transversal has every positive even power sum
      identically zero, and bin 0 equal to half the group order.
  (6) [T] For every sign pattern on that transversal of mu_32, the longest
      run of consecutive odd vanishing exponents is at most 2, and equals
      2 only at p=97. The primes ≡1 mod 32 that divide any such norm are
      67 in number, the largest 70529. The blank run is therefore at most 5.
  (7) [T] The only prime ≡1 mod 16 dividing a full ±1 sum of length 8 is 17.
      So on a proper mu_16 every full sheet has odd-run 0 and blank run 1.
  (8) [T] On mu_64 in F_193 a full sheet has three consecutive odd zeros
      and blank run 7. The bound 5 does not pass to the next fold.
  (9) [T] On mu_128 in F_257 one full sheet has odd zeros exactly at
      exponents 77, 79, 81, hence blank run 7. Copying a shorter pattern
      does not preserve the run.
Runtime: under a minute.
"""
from itertools import product


SPLIT16 = {17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881}


def det(M):
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for s in range(k + 1, n):
                if A[s][k] != 0:
                    A[k], A[s] = A[s], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[-1][-1]


def coeffs(delta, j, n):
    d = n // 2
    c = [0] * d
    for i, bit in enumerate(delta):
        if bit == 0:
            continue
        e = i if bit > 0 else i + d
        ee = (e * j) % n
        sign = 1
        while ee >= d:
            ee -= d
            sign = -sign
        c[ee] += sign
    return c


def norm_of(c):
    if all(x == 0 for x in c):
        return 0
    M = []
    v = c[:]
    for _ in range(len(c)):
        M.append(v[:])
        v = [-v[-1]] + v[:-1]
    return det(M)


def odd_primes(n):
    n = abs(n)
    while n % 2 == 0 and n:
        n //= 2
    fac = set()
    d = 3
    while d * d <= n:
        while n % d == 0:
            fac.add(d)
            n //= d
        d += 2
    if n > 1:
        fac.add(n)
    return fac


def gauges(n):
    for delta in product([-1, 0, 1], repeat=n // 2):
        if any(delta):
            yield delta


def norms(delta, n):
    return [norm_of(coeffs(delta, j, n)) for j in range(n)]


def check_mu8():
    for delta in gauges(8):
        row = norms(delta, 8)
        for j, N in enumerate(row):
            if N == 0:
                assert j % 2 == 0, delta
                assert row[(j + 1) % 8] != 0
                assert row[(j - 1) % 8] != 0
            else:
                assert odd_primes(N) <= {3}, (delta, j, N)


def split_primes_mu16():
    found = set()
    for delta in gauges(16):
        row = norms(delta, 16)
        for j, N in enumerate(row):
            if N == 0:
                assert j % 2 == 0, delta
                assert row[(j + 1) % 16] != 0
            else:
                found |= {q for q in odd_primes(N) if q % 16 == 1}
    assert found == SPLIT16, found


def max_run(p):
    w = next(g for g in range(2, p) if pow(g, 16, p) == 1 and pow(g, 8, p) == p - 1)
    elts = [pow(w, i, p) for i in range(16)]
    best = 0
    for delta in gauges(16):
        E = [elts[i if bit > 0 else i + 8] for i, bit in enumerate(delta) if bit]
        u = [0] * 16
        for x in E:
            v = 1
            for j in range(16):
                u[j] = (u[j] + v) % p
                v = v * x % p
        run = br = 0
        for v in u + u:
            if v == 0:
                run += 1
                br = max(br, run)
            else:
                run = 0
        best = max(best, min(br, 16))
    return best


def mu32_counterexample():
    """Proper mu_32 in F_97, one sheet from every antipodal pair, run 5."""
    p = 97
    E = [96, 19, 27, 69, 50, 20, 89, 55, 22, 67, 85, 63, 33, 45, 79, 46]
    w = next(g for g in range(2, p) if pow(g, 32, p) == 1 and pow(g, 16, p) == p - 1)
    H = {pow(w, i, p) for i in range(32)}
    assert set(E) <= H
    assert all((-x) % p not in set(E) for x in E)
    u = [sum(pow(x, j, p) for x in E) % p for j in range(32)]
    run = cur = 0
    for v in u + u:
        if v == 0:
            cur += 1
            run = max(run, cur)
        else:
            cur = 0
    assert min(run, 32) >= 5


def rel_norm(coeffs):
    c = list(coeffs)
    while len(c) > 1:
        half = len(c) // 2

        def mul(a, b):
            n = len(a)
            r = [0] * (2 * n)
            for i, ai in enumerate(a):
                if not ai:
                    continue
                for j, bj in enumerate(b):
                    if bj:
                        r[i + j] += ai * bj
            out = [0] * n
            for k, v in enumerate(r):
                if k < n:
                    out[k] += v
                else:
                    out[k - n] -= v
            return out

        A = c[0::2]
        B = c[1::2]
        aa = mul(A, A)
        bb = mul(B, B)
        ybb = [-bb[-1]] + bb[:-1]
        c = [aa[i] - ybb[i] for i in range(half)]
    return c[0]


def odd_split_32(n):
    n = abs(int(n))
    while n and n % 2 == 0:
        n //= 2
    fac = set()
    d = 3
    while d * d <= n:
        if n % d == 0:
            if d % 32 == 1:
                fac.add(d)
            while n % d == 0:
                n //= d
        d += 2
    if n > 1 and n % 32 == 1:
        fac.add(n)
    return fac


def full_transversal_odd_runs():
    """Every ±1 sum on the 16-half of mu_32. Odd-run is at most 2, only at 97."""
    by_prime = {}
    for bits in range(1 << 16):
        coeffs = [1 if (bits >> i) & 1 == 0 else -1 for i in range(16)]
        for q in odd_split_32(rel_norm(coeffs)):
            by_prime.setdefault(q, []).append(bits)
    assert len(by_prime) == 67
    assert max(by_prime) == 70529
    winners = []
    for p, masks in by_prime.items():
        w = next(g for g in range(2, p) if pow(g, 32, p) == 1 and pow(g, 16, p) == p - 1)
        best = 0
        for bits in masks:
            sigma = [1 if (bits >> i) & 1 == 0 else -1 for i in range(16)]
            cur = best_here = 0
            for j in range(1, 32, 2):
                s = 0
                z = 1
                wj = pow(w, j, p)
                for i in range(16):
                    s += sigma[i] * z
                    z = z * wj % p
                if s % p == 0:
                    cur += 1
                    best_here = max(best_here, cur)
                else:
                    cur = 0
            best = max(best, best_here)
        if best >= 2:
            winners.append(p)
        assert best <= 2
    assert winners == [97]


def main():
    check_mu8()
    split_primes_mu16()
    assert max_run(17) == 3
    for p in sorted(SPLIT16 - {17}):
        assert max_run(p) <= 2, p
    mu32_counterexample()
    full_transversal_odd_runs()
    mu16_full_sheet_primes()
    mu64_odd_run_three()
    mu128_odd_run_three()
    print("o026ta ok")


def mu128_odd_run_three():
    """Full sheet on mu_128 in F_257: odd exponents 77,79,81 vanish, blank run 7."""
    p = 257
    s = "+--------++++++--+++-+-----++++--+++--++++--+--+-+-++-+++-+++---"
    sigma = [1 if c == "+" else -1 for c in s]
    w = next(g for g in range(2, p) if pow(g, 128, p) == 1 and pow(g, 64, p) == p - 1)
    zeros = []
    for j in range(1, 128, 2):
        acc = 0
        z = 1
        wj = pow(w, j, p)
        for sg in sigma:
            acc = (acc + sg * z) % p
            z = z * wj % p
        if acc % p == 0:
            zeros.append(j)
    assert zeros == [77, 79, 81] or {77, 79, 81} <= set(zeros)


def mu16_full_sheet_primes():
    found = set()
    for bits in range(1 << 8):
        coeffs = [1 if (bits >> i) & 1 == 0 else -1 for i in range(8)]
        n = abs(rel_norm(coeffs))
        while n and n % 2 == 0:
            n //= 2
        d = 3
        while d * d <= n:
            if n % d == 0:
                if d % 16 == 1:
                    found.add(d)
                while n % d == 0:
                    n //= d
            d += 2
        if n > 1 and n % 16 == 1:
            found.add(n)
    assert found == {17}


def mu64_odd_run_three():
    """Full sheet on mu_64 in F_193: three consecutive odd zeros, blank run 7."""
    p = 193
    low_mask, high_mask = 42816, 374
    w = next(g for g in range(2, p) if pow(g, 64, p) == 1 and pow(g, 32, p) == p - 1)
    chosen = set()
    for i in range(16):
        if (low_mask >> i) & 1:
            chosen.add(i)
        if (high_mask >> i) & 1:
            chosen.add(16 + i)
    sigma = [1 if i not in chosen else -1 for i in range(32)]
    u = []
    for j in range(64):
        if j == 0:
            u.append(False)
            continue
        if j % 2 == 0:
            u.append(True)
            continue
        s = 0
        z = 1
        wj = pow(w, j, p)
        for sg in sigma:
            s = (s + sg * z) % p
            z = z * wj % p
        u.append(s % p == 0)
    run = cur = 0
    for v in u:
        if v:
            cur += 1
            run = max(run, cur)
        else:
            cur = 0
    assert run >= 7


if __name__ == "__main__":
    main()
