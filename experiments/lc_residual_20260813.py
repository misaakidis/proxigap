#!/usr/bin/env python3
"""Residual locators at n=16: Games-Chan LC_2, unpaired size, leftover of d_1.

Tests the two 'proceed' moves from INSPIRE_five_fields:
  (GC)  residual => LC_2 >= n/2
  (St)  residual d_1(A) / p^{v_p} is a power of 2  (Stickelberger hope)
  (Pol) residual unpaired size is o(n) / unpolarised, not Theta(n)
"""
from collections import Counter
from math import comb, gcd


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


def root_of_order(p, n):
    return pow(primitive_root(p), (p - 1) // n, p)


def M_of(h):
    M = 1
    while M <= h:
        M *= 2
    return M


def is_coset_union(A, n, M):
    S = set(A)
    step = n // M
    return all(((a + step) % n) in S for a in A)


def games_chan(bits):
    """Linear complexity over F_2 of a period-2^b binary sequence."""
    s = list(bits)
    N = len(s)
    L = 0
    while N > 1:
        half = N // 2
        left, right = s[:half], s[half:]
        diff = [(a + b) & 1 for a, b in zip(left, right)]
        if any(diff):
            L += half
            s = diff
        else:
            s = left
        N = half
    if s[0]:
        L += 1
    return L


def unpaired_size(A, n):
    S = set(A)
    half = n // 2
    return sum(1 for a in A if (a + half) % n not in S)


def fold_eps(A, n):
    half = n // 2
    S = set(A)
    return [int(a in S) - int((a + half) % n in S) for a in range(half)]


def int_det(M):
    from fractions import Fraction
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    det = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        inv = Fraction(1) / A[c][c]
        for r in range(c + 1, n):
            if A[r][c]:
                f = A[r][c] * inv
                for cc in range(c, n):
                    A[r][cc] -= f * A[c][cc]
    assert det.denominator == 1
    return int(det)


def d1_norm(A, n):
    half = n // 2
    eps = fold_eps(A, n)
    M = [[0] * half for _ in range(half)]
    for m in range(half):
        for b, e in enumerate(eps):
            if e:
                r, wrap = (b + m) % half, (b + m) // half
                M[r][m] += e * ((-1) ** wrap)
    return abs(int_det(M))


def v_p(x, p):
    if x == 0:
        return None
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v, x  # leftover


def is_power_of_two(x):
    return x > 0 and x & (x - 1) == 0


def factor(x):
    fac = []
    d = 2
    while d * d <= x:
        while x % d == 0:
            fac.append(d)
            x //= d
        d += 1
    if x > 1:
        fac.append(x)
    return fac


def n_dft_zeros(A, n, p, w):
    z = 0
    for i in range(n):
        s = sum(pow(w, (i * a) % n, p) for a in A) % p
        if s == 0:
            z += 1
    return z


def solutions(n, p, w, h):
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(1, h + 1)]
    out = []
    for mask in range(1 << n):
        idx = [a for a in range(n) if mask >> a & 1]
        if idx and all(sum(pw[i][a] for a in idx) % p == 0 for i in range(h)):
            out.append(idx)
    return out


def main():
    n = 16
    cells = [(17, 1), (17, 2), (97, 1), (97, 2), (193, 1), (641, 1)]
    print(f"{'p':>5} {'h':>3} {'M':>3} {'N':>6} {'cryst':>6} {'res':>6}  "
          f"{'GC>=n/2':>8} {'s hist':<28} {'St 2-smooth leftover':>20} {'LC2 res min/med':>16}")
    for p, h in cells:
        w = root_of_order(p, n)
        M = M_of(h)
        sols = solutions(n, p, w, h)
        cryst, res = [], []
        for A in sols:
            if is_coset_union(A, n, M):
                cryst.append(A)
            else:
                res.append(A)
        gc_ok = 0
        s_hist = Counter()
        lc2s = []
        st_yes = st_no = st_zero = 0
        for A in res:
            bits = [1 if i in set(A) else 0 for i in range(n)]
            lc = games_chan(bits)
            lc2s.append(lc)
            if lc >= n // 2:
                gc_ok += 1
            s = unpaired_size(A, n)
            s_hist[s] += 1
            d = d1_norm(A, n)
            if d == 0:
                st_zero += 1
            else:
                vp, leftover = v_p(d, p)
                # leftover may still have other odd primes; strip only this p
                if is_power_of_two(leftover):
                    st_yes += 1
                else:
                    st_no += 1
        lc2s.sort()
        med = lc2s[len(lc2s) // 2] if lc2s else None
        mn = lc2s[0] if lc2s else None
        sh = " ".join(f"{s}:{c}" for s, c in sorted(s_hist.items())[:8])
        st = f"yes={st_yes} no={st_no} d1=0:{st_zero}"
        print(f"{p:>5} {h:>3} {M:>3} {len(sols):>6} {len(cryst):>6} {len(res):>6}  "
              f"{gc_ok}/{len(res):<6} {sh:<28} {st:>20} {str(mn):>5}/{str(med):<5}")
        # polarisation: mixed-fibre fraction at level 1
        if res:
            mixed_fracs = []
            for A in res:
                s = unpaired_size(A, n)
                mixed_fracs.append(s / n)
            mixed_fracs.sort()
            print(f"      unpaired/n: min={mixed_fracs[0]:.3f} med={mixed_fracs[len(mixed_fracs)//2]:.3f} "
                  f"max={mixed_fracs[-1]:.3f}  (typical random ~ 0.5 at j=n/2)")
        # dump Stickelberger failures (leftover not 2-smooth)
        fails = []
        for A in res:
            d = d1_norm(A, n)
            if d == 0:
                continue
            leftover = v_p(d, p)[1]
            if not is_power_of_two(leftover):
                fails.append((A, d, leftover, unpaired_size(A, n), games_chan(
                    [1 if i in set(A) else 0 for i in range(n)])))
        if fails:
            leftover_hist = Counter(leftover for _, _, leftover, _, _ in fails)
            print(f"      St-fail leftovers: {dict(leftover_hist)}")
            for A, d, leftover, s, lc in fails[:8]:
                print(f"        A={A}  |A|={len(A)} s={s} LC2={lc} d1={d} leftover={leftover} "
                      f"fac={factor(leftover)}")


if __name__ == "__main__":
    main()
