#!/usr/bin/env python3
"""Gap-halving under squaring of an unpaired locator.

Proposition G: P | x^n-1, gcd(P(x), P(-x))=1, e_1=...=e_h=0.
Then P(x)P(-x) = (±) G(x^2) with G | y^{n/2}-1, deg G = deg P, and
e_1(G)=...=e_{floor(h/2)}(G)=0.

Equivalently: A ⊂ ℤ/n with no antipodes, Φ_h(A)=0 ⇒ A₂ = {2a mod n}
has |A₂|=|A| and Φ_{⌊h/2⌋}(A₂)=0 on μ_{n/2}.

Tests the identity and measures the first doubling-collision depth.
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


def phi(A, n, p, w, h):
    return all(
        sum(pow(w, (k * a) % n, p) for a in A) % p == 0
        for k in range(1, h + 1)
    )


def injective_double(A, n, r=1):
    """A injects under a ↦ 2^r a mod n  iff it meets each μ_{2^r}-coset in ≤1 point."""
    seen = set()
    for a in A:
        img = (a * (1 << r)) % n
        if img in seen:
            return False
        seen.add(img)
    return True


def image_double(A, n, r=1):
    return sorted({(a * (1 << r)) % n for a in A})


def first_collision_depth(A, n):
    """Smallest r≥1 at which doubling collides; None if injective all the way to μ_1."""
    b = n.bit_length() - 1
    for r in range(1, b + 1):
        if not injective_double(A, n, r):
            return r
    return None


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
    cells = [(17, 1), (17, 2), (17, 3), (17, 4), (97, 1), (97, 2), (193, 1)]
    print(f"{'p':>5} {'h':>3} {'res':>5} {'P=P_U':>6}  "
          f"{'G-gap':>7} {'G U/E/M':>12} {'coll depth':<24} {'inj r*':>6}  note")
    for p, h in cells:
        w = root_of_order(p, n)
        M = M_of(h)
        h2 = h // 2
        res = []
        for A in solutions(n, p, w, h):
            if not is_coset_union(A, n, M):
                res.append(A)
        gap_ok = gap_fail = 0
        g_unp = g_even = g_mix = 0
        depth_hist = Counter()
        size_cell = Counter()
        size_gunp = Counter()
        size_gmix = Counter()
        size_geven = Counter()
        inj_through = 0
        n_cell = 0  # fully unpaired residual = the P_U cell
        r_star = 0 if h < 2 else h.bit_length() - 1  # floor(log2 h)
        for A in res:
            S = set(A)
            half = n // 2
            if any((a + half) % n in S for a in A):
                continue  # mixed: still has pairs; not the last-line cell
            n_cell += 1
            size_cell[len(A)] += 1
            assert injective_double(A, n, 1)
            A2 = image_double(A, n, 1)
            # tautological if Φ_h(A)=0: p_k(A2)=p_{2k}(A)=0 for k≤h2
            if h2 == 0 or phi(A2, n, p, w, h2):
                gap_ok += 1
            else:
                gap_fail += 1
            qtr = n // 4
            n_pairs_G = sum(1 for a in A if (a + qtr) % n in S)
            # unpaired A: each order-4 pair counted once (the +n/2 partner is absent)
            if n_pairs_G * 2 == len(A):
                g_even += 1
                size_geven[len(A)] += 1
            elif n_pairs_G == 0:
                g_unp += 1
                size_gunp[len(A)] += 1
            else:
                g_mix += 1
                size_gmix[len(A)] += 1
            d = first_collision_depth(A, n)
            depth_hist[d] += 1
            if r_star >= 1 and injective_double(A, n, r_star):
                inj_through += 1
        dh = " ".join(f"{k}:{v}" for k, v in sorted(depth_hist.items())) or "—"
        note = ""
        if r_star >= 1:
            bound = n >> r_star
            note = f"s≤{bound} vs h+1={h+1}"
            if bound < h + 1:
                note += " EMPTY if inj"
        print(f"{p:>5} {h:>3} {len(res):>5} {n_cell:>6}  "
              f"{gap_ok}/{gap_ok+gap_fail:<5} {g_unp}/{g_even}/{g_mix:<5} {dh:<24} "
              f"{inj_through:>6}  {note}")
        if n_cell:
            sc = " ".join(f"{s}:{c}" for s, c in sorted(size_cell.items()))
            su = " ".join(f"{s}:{c}" for s, c in sorted(size_gunp.items())) or "—"
            se = " ".join(f"{s}:{c}" for s, c in sorted(size_geven.items())) or "—"
            sm = " ".join(f"{s}:{c}" for s, c in sorted(size_gmix.items())) or "—"
            print(f"      |P_U| {sc}")
            print(f"      G unp {su}  even {se}  mix {sm}")


if __name__ == "__main__":
    main()
