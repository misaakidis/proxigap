#!/usr/bin/env python3
"""Mixed: |D| vs |C|, Newton inverse of one chord, collision depth of leftover C.

Continues MIXED_odd_moments: one-chord cell and the 2-tower on C.
"""
from collections import Counter
from fractions import Fraction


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


def solutions(n, p, w, h):
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(1, h + 1)]
    out = []
    for mask in range(1 << n):
        idx = [a for a in range(n) if mask >> a & 1]
        if idx and all(sum(pw[i][a] for a in idx) % p == 0 for i in range(h)):
            out.append(idx)
    return out


def split_mixed(A, n):
    S = set(A)
    half, qtr = n // 2, n // 4
    if any((a + half) % n in S for a in A):
        return None
    D, used = [], set()
    for a in A:
        if a in used:
            continue
        if (a + qtr) % n in S:
            D.append(a)
            used.add(a)
            used.add((a + qtr) % n)
    if not D or len(used) == len(A):
        return None
    C = [a for a in A if a not in used]
    return D, C


def first_collision_depth(A, n):
    b = n.bit_length() - 1
    for r in range(1, b + 1):
        seen = set()
        for a in A:
            img = (a * (1 << r)) % n
            if img in seen:
                return r
            seen.add(img)
    return None


def newton_e_from_p(ps, m):
    """First m elementary symmetric from p_1..p_m. Field Q(i) as Q[x]/(x^2+1)."""
    # represent as (re, im) Fractions; i^2 = -1
    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def divk(a, k):
        return (a[0] / k, a[1] / k)

    def i_pow(k):
        k %= 4
        return [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)),
                (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(-1))][k]

    # p_k = -(1 + i^k)  (d=1)
    def pk(k):
        one = (Fraction(1), Fraction(0))
        return mul((-Fraction(1), Fraction(0)), add(one, i_pow(k)))

    e = [(Fraction(1), Fraction(0))]  # e_0
    for k in range(1, m + 1):
        acc = (Fraction(0), Fraction(0))
        for j in range(1, k + 1):
            sign = (Fraction(1), Fraction(0)) if (j % 2 == 1) else (Fraction(-1), Fraction(0))
            term = mul(sign, mul(e[k - j], pk(j)))
            acc = add(acc, term)
        e.append(divk(acc, k))
    return e[1:]  # e_1..e_m


def main():
    print("=== Newton inverse of one chord, d=1, p_k=-(1+i^k) ===")
    print("If e_m=0 the degree-m candidate is not a genuine m-set.")
    for m in range(1, 9):
        es = newton_e_from_p(None, m)
        em = es[-1]
        zeros = [k + 1 for k, e in enumerate(es) if e == (0, 0)]
        print(f"  m={m}: e_m={em}  vanishing e_k at {zeros or '—'}")

    n = 16
    print("\n=== Does the m=4 Newton polynomial split on μ_16 over F_p? ===")
    # P(x)=x^4 - e1 x^3 + e2 x^2 - e3 x + e4 with e from Q(i), reduce mod p
    for p in (17, 97, 193):
        w = root_of_order(p, n)
        i = pow(w, n // 4, p)  # primitive 4th root
        # e1=-(1+i), e2=i, e3=0, e4=1  (from Newton over Q(i))
        e1 = (-(1 + i)) % p
        e2 = i % p
        e3 = 0
        e4 = 1
        roots = []
        for a in range(n):
            x = pow(w, a, p)
            val = (pow(x, 4, p) - e1 * pow(x, 3, p) + e2 * pow(x, 2, p) - e3 * x + e4) % p
            if val == 0:
                roots.append(a)
        print(f"  p={p}: deg4 Newton roots (exponents) {roots}")
    cells = [(17, 1), (17, 2), (97, 1), (193, 1)]
    print("\n=== mixed |D|×|C| and collision depth of C ===")
    for p, h in cells:
        w = root_of_order(p, n)
        M = M_of(h)
        joint = Counter()
        c_depth = Counter()
        n_mix = n_D1 = 0
        for A in solutions(n, p, w, h):
            if is_coset_union(A, n, M):
                continue
            sp = split_mixed(A, n)
            if sp is None:
                continue
            D, C = sp
            n_mix += 1
            joint[(len(D), len(C))] += 1
            if len(D) == 1:
                n_D1 += 1
            d = first_collision_depth(C, n) if C else 0
            c_depth["none" if d is None else d] += 1
        if not n_mix:
            print(f"p={p} h={h} mixed=0")
            continue
        jh = " ".join(f"D{d}C{c}:{n}" for (d, c), n in sorted(joint.items()))
        dh = " ".join(f"{k}:{v}" for k, v in sorted(c_depth.items(), key=lambda kv: str(kv[0])))
        print(f"p={p} h={h} mixed={n_mix}  |D|=1: {n_D1}")
        print(f"      joint {jh}")
        print(f"      C coll-depth {dh}")


if __name__ == "__main__":
    main()
