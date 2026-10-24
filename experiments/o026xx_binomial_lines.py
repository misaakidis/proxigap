"""o026xx: bad challenges on binomial lines at n = 16 — the corrected (G0') against exact counts (notes/ETHEREUM_STARK_PROVED_DELTA_20261024.md 10).

Lines (x^a, x^b + c x^d) on mu_16, a, b, d in [k, 16), c in mu_16 or 0, RS[F_p, mu_16, k], p = 1073741857, witnesses of the single size m
(terminal-lean Chain/Shrink), syndromes sigma_A(x^t)_i = M_A[t + i], M_A[r] = sum_{a in A} a^r / z_A'(a).

Claims [T] (full scan in notes/o026_scripts/per_line_20261024/binomial_lines.py, output binomial_lines_output.txt beside it, 531 s; this harness re-runs rate 1/2):
  1. Rate 1/2 (k = 8): m = 10 (h = 2): the maximum is 448, attained at (x^8, x^9 + x^15), against 40 for monomial lines; 448 = (n/2) * C(8, 5),
     an orbit factor times the rung count, inside the corrected (G0') bound n * Gamma_rung = 16 * 56 = 896.
  2. Rate 1/2, m = 11 (h = 3): the maximum is 4, equal to the monomial maximum (the orbit count of Theorem 7).
  3. Full scan (log): for every h >= 3 at rates 1/2 and 1/4 the binomial maximum equals the monomial maximum.

Runtime: about 25 s.
"""
import itertools, math
import numpy as np


def is_prime(n):
    if n < 2:
        return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a % n == 0:
            continue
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


def setup(n, bits):
    p = (1 << bits) // n * n + 1
    while not is_prime(p):
        p += n
    g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return p, [pow(w, i, p) for i in range(n)]


def moments(n, m, h, p, D):
    sets = list(itertools.combinations(range(n), m))
    R = n + h
    M = np.zeros((len(sets), R), dtype=np.int64)
    for row, A in enumerate(sets):
        xs = [D[i] for i in A]
        acc = [0] * R
        for a in xs:
            z = 1
            for b in xs:
                if b != a:
                    z = z * (a - b) % p
            c = pow(z, p - 2, p)
            pw = 1
            for r in range(R):
                acc[r] = (acc[r] + c * pw) % p
                pw = pw * a % p
        M[row] = acc
    return M


def count_bad(M, p, a, b, d, c, h):
    s1 = M[:, a:a + h]
    s2 = (M[:, b:b + h] + c * M[:, d:d + h]) % p
    ok = np.any(s2 != 0, axis=1)
    for i in range(h):
        for j in range(i + 1, h):
            ok &= ((s1[:, i] * s2[:, j] - s1[:, j] * s2[:, i]) % p) == 0
    gam = set()
    for r in np.nonzero(ok)[0]:
        j = int(np.nonzero(s2[r])[0][0])
        gam.add((-int(s1[r, j])) * pow(int(s2[r, j]), p - 2, p) % p)
    return len(gam)


def scan(n, k, m, p, D):
    h = m - k
    M = moments(n, m, h, p, D)
    best, mono, arg = 0, 0, None
    for a in range(k, n):
        for b in range(k, n):
            for d in range(k, n):
                if d == b:
                    continue
                for ci in range(n + 1):
                    c = 0 if ci == n else D[ci]
                    if c == 0 and d < b:
                        continue
                    cnt = count_bad(M, p, a, b, d, c, h)
                    if c == 0:
                        mono = max(mono, cnt)
                    if cnt > best:
                        best, arg = cnt, (a, b, d, c)
    return best, mono, arg


def main():
    n = 16
    p, D = setup(n, 30)
    assert p == 1073741857
    best, mono, arg = scan(n, 8, 10, p, D)
    assert (best, mono) == (448, 40), (best, mono)
    assert best == (n // 2) * math.comb(8, 5) and best <= n * math.comb(8, 5)
    assert arg[0] == 8 and arg[3] != 0
    best3, mono3, _ = scan(n, 8, 11, p, D)
    assert (best3, mono3) == (4, 4), (best3, mono3)
    print(f"rate 1/2, h = 2: binomial max {best} at (x^{arg[0]}, x^{arg[1]} + c x^{arg[2]}) = (n/2) C(8,5), monomial max {mono}; h = 3: {best3} = monomial {mono3}")
    print("o026xx: binomial lines within the corrected (G0') bound n * Gamma_rung")


if __name__ == "__main__":
    main()
