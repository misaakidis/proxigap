#!/usr/bin/env python3
"""Mixed cell: order-4 gcd, Fourier (1+i^k), odd moments of G_U.

Checks the identities in notes/MIXED_odd_moments_20260813.md at n=16.
"""
from collections import Counter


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


def psum(A, k, n, p, w):
    return sum(pow(w, (k * a) % n, p) for a in A) % p


def solutions(n, p, w, h):
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(1, h + 1)]
    out = []
    for mask in range(1 << n):
        idx = [a for a in range(n) if mask >> a & 1]
        if idx and all(sum(pw[i][a] for a in idx) % p == 0 for i in range(h)):
            out.append(idx)
    return out


def split_mixed(A, n):
    """Fully unpaired A → D (bases of {a,ia}), C (rest). None if not mixed."""
    S = set(A)
    half, qtr = n // 2, n // 4
    if any((a + half) % n in S for a in A):
        return None  # has antipodes
    D, used = [], set()
    for a in A:
        if a in used:
            continue
        if (a + qtr) % n in S:
            D.append(a)
            used.add(a)
            used.add((a + qtr) % n)
    if not D or len(used) == len(A):
        return None  # unpaired-G or even-G
    C = [a for a in A if a not in used]
    return D, C


def main():
    n = 16
    print("Lemma O (algebra): deg 4, p1=p3=0 ⇒ e1=e3=0 ⇒ even. "
          "deg 3, p1=p3=0 ⇒ 3e3=p3=0 ⇒ e3=0 ⇒ product of roots 0. OK")
    cells = [(17, 1), (17, 2), (97, 1)]
    for p, h in cells:
        w = root_of_order(p, n)
        i_exp = n // 4  # ω^{n/4} = i
        M = M_of(h)
        fourier_ok = odd_pred_ok = 0
        fourier_fail = 0
        n_mix = 0
        c_hist = Counter()
        gU_p1_zero = 0
        for A in solutions(n, p, w, h):
            if is_coset_union(A, n, M):
                continue
            sp = split_mixed(A, n)
            if sp is None:
                continue
            D, C = sp
            n_mix += 1
            c_hist[len(C)] += 1
            # Fourier: p_k(A) = p_k(C) + (1+i^k) p_k(D)
            ok = True
            for k in range(1, h + 1):
                ik = pow(w, (i_exp * k) % n, p)
                lhs = psum(A, k, n, p, w)
                rhs = (psum(C, k, n, p, w) + (1 + ik) * psum(D, k, n, p, w)) % p
                if lhs != rhs:
                    ok = False
            if ok:
                fourier_ok += 1
            else:
                fourier_fail += 1
            # automatic: k≡2 (mod 4) ⇒ p_k(C)=p_k(A)=0 (since p_k(B)=0)
            pred = True
            for k in range(2, h + 1, 4):
                if psum(C, k, n, p, w) != 0:
                    pred = False
            if pred:
                odd_pred_ok += 1
            # p1(G_U)=p2(C)
            if psum(C, 2, n, p, w) == 0:
                gU_p1_zero += 1
        ch = " ".join(f"{s}:{c}" for s, c in sorted(c_hist.items())) or "—"
        print(f"p={p} h={h} mixed={n_mix}  Fourier {fourier_ok}/{n_mix} fail={fourier_fail}  "
              f"auto k≡2(mod4) on C: {odd_pred_ok}/{n_mix}  p1(G_U)=0: {gU_p1_zero}/{n_mix}")
        print(f"      |C| hist {ch}")


if __name__ == "__main__":
    main()
