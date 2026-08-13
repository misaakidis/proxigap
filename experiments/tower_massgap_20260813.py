#!/usr/bin/env python3
r"""THE TOWER DIAGONALIZATION AND THE ASYMMETRY MASS GAP -- exhaustive verification.

Objects.  A subset A of mu_n (n = 2^b) inside F_p, n | p-1.  Fold tower:
    v_0 = 1_A  on mu_n,      v_{l+1}(y) = sum_{a: a^2 = y} v_l(a)  on mu_{n/2^{l+1}},
    d_l(a)   = v_l(a) - v_l(-a)      (the antisymmetric difference at level l).
d_l is antisymmetric: d_l(-a) = -d_l(a); entries bounded by 2^l.

(T) DIAGONALIZATION [exact identity, any p].
        p_k(A) = 0 for k = 1..h
    <=> for every level l >= 0 and every odd k with k*2^l <= h:
            sum_{a in mu_{n/2^l}} d_l(a) a^k  =  0   in F_p.
    Reason: p_{2k'}(v_l) = p_{k'}(v_{l+1}) (push-forward along squaring), and for
    odd k the symmetric part of v_l drops out, leaving the d_l sum.  Every
    frequency k <= h factors uniquely as (odd)*2^l.  Verified below on ALL masks
    (solutions and non-solutions) at n = 16.

(U'') NEWTON FLOOR AT THE FIRST ASYMMETRIC LEVEL [elementary].
    S := A \ (-A) satisfies p_k(S) = 0 for ALL odd k <= h (the symmetric part
    A cap -A has zero odd power sums).  Newton-Girard (char p > |S|) then kills
    e_1, e_3, ... in turn: if |S| <= h (|S| odd) or |S| <= h+1 (|S| even) the
    locator P_S becomes even or odd, contradicting S cap -S = empty and 0 not in S.
        =>  |S| = 0  or  |S| >= h+1, with |S| = h+1 only when h is even.
    (Sharpens Proposition U' "0 or >= 3"; same statement at each first-asymmetric
    level l with h replaced by h_l = floor(h/2^l).)

(S) ASYMMETRY MASS GAP [height/integrality per level].
    Fix l with h_l >= 1 and suppose d_l != 0.  Write m = n/2^l, and let
    E(x) = sum_{e < m/2} d_e x^e in Z[x]  (d_e = d_l(w_l^e), integer lift;
    antisymmetry puts the full d in (1 - x^{m/2}) E).  Then:
      - deg E < m/2 = deg Phi_m  and  E != 0, so alpha = E(zeta_m) != 0;
      - each odd k <= h_l gives a distinct prime (p, zeta_m - w_l^k) of Q(zeta_m)
        dividing alpha  (the level condition is E(w_l^k) = 0 mod p), and p splits
        completely, so  p^{ceil(h_l/2)} | N(alpha);
      - Parseval + AM-GM over the m/2 conjugates:
            |N(alpha)|  <=  ( ||d_l||_2^2 )^{m/4}
        (sum over ALL m residues of |E(zeta^u)|^2 = m * sum_{e<m/2} d_e^2
         = (m/2) ||d_l||_2^2, and the odd-u subsum is at most that).
    Hence  ||d_l||_2^2  >=  p^{4 ceil(h_l/2) / m}.
    At the first asymmetric level d is (+-1 on S u -S), so ||d||_2^2 = 2|S|:
        |S| >= (1/2) p^{4 ceil(h_l/2)/m}.
    PREDICTIONS TESTED HERE:
      n=16, h=1, p=65537:  2|S| >= 65537^{1/4} > 16 = n  =>  |S| > 8 = max
        =>  d_0 = 0 forced: EVERY solution is antipodally symmetric.
      n=16, h=1, p=12289:  2|S| >= 12289^{1/4} = 10.53   =>  |S| >= 6.
      n=32, h=3, p=65537:  2|S| >= 65537^{1/4}           =>  |S| >= 9.
      n=32, h=3, p=786433: 2|S| >= 786433^{1/4} = 29.77  =>  |S| >= 15 (max 16).

(R) SYMMETRIC RECURSION [exact bijection].
    A symmetric (d_0 = 0)  <->  B = A^2 subset mu_{n/2}, gap floor(h/2);
    so  N(n, h)_sym = N(n/2, floor(h/2)) and the census telescopes into
    asymmetric-at-top counts across scales.  Verified by direct count.
"""
import sys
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


def domain(p, n):
    w = pow(primitive_root(p), (p - 1) // n, p)
    return w, [pow(w, e, p) for e in range(n)]


def moment_tables(p, n, kmax):
    """T[k][mask_byte] for low/high byte of the mask -> partial p_k sums."""
    w, dom = domain(p, n)
    halves = []
    for base in range(0, n, 8):
        tab = [[0] * 256 for _ in range(kmax + 1)]
        for k in range(1, kmax + 1):
            row = tab[k]
            pw = [pow(dom[base + i], k, p) for i in range(8)]
            for mbyte in range(256):
                s, mm = 0, mbyte
                i = 0
                while mm:
                    if mm & 1:
                        s += pw[i]
                    mm >>= 1
                    i += 1
                row[mbyte] = s % p
        halves.append(tab)
    return w, halves


def tower(mask, n):
    """Return list of (m, d_l as tuple over e < m/2, v_l norm data)."""
    v = [(mask >> e) & 1 for e in range(n)]
    out = []
    m = n
    while m >= 2:
        half = m // 2
        d = tuple(v[e] - v[e + half] for e in range(half))
        out.append((m, d))
        v = [v[e] + v[e + half] for e in range(half)]
        m = half
    return out


def check_levels(tw, w, p, h):
    """(T) conditions: for each level l, odd k <= h>>l: sum d_e w_l^{ek} = 0."""
    for l, (m, d) in enumerate(tw):
        hl = h >> l
        if hl < 1:
            break
        wl = pow(w, 1 << l, p)
        for k in range(1, hl + 1, 2):
            wk = pow(wl, k, p)
            s, x = 0, 1
            for e in range(m // 2):
                if d[e]:
                    s += d[e] * x
                x = (x * wk) % p
            if s % p:
                return False
    return True


def census_n16():
    n, kmax = 16, 4
    print("=" * 100)
    print("(A) n = 16 EXHAUSTIVE CENSUS -- diagonalization, Newton floor, mass gap, recursion")
    print("=" * 100)
    primes = [17, 97, 193, 257, 12289, 65537, 786433]
    # recursion reference counts: N(8, h') for h' = 0, 1, 2 -- brute force
    ref = {}
    for hp in (0, 1, 2):
        for p in primes:
            w8, dom8 = domain(p, 8)
            cnt = 0
            for mask in range(1, 256):
                ok = True
                for k in range(1, hp + 1):
                    if sum(pow(dom8[e], k, p) for e in range(8) if (mask >> e) & 1) % p:
                        ok = False
                        break
                if ok:
                    cnt += 1
            ref[(hp, p)] = cnt
    ufl = "U'' floor"
    hdr = (f"  {'p':>7} {'h':>2} {'N':>6} {'sym':>5} {'asym':>5} {'N(8,h/2)':>9}"
           f" {'min|S|':>7} {ufl:>9} {'S thr |S|>=':>11} {'T ok':>5} {'S ok':>5}")
    print(hdr)
    for p in primes:
        w, halves = moment_tables(p, n, kmax)
        # all masks' moments
        sums = []
        for k in range(1, kmax + 1):
            lo, hi = halves[0][k], halves[1][k]
            sums.append([(lo[mask & 255] + hi[mask >> 8]) % p for mask in range(65536)])
        for h in (1, 2, 3, 4):
            sols = [mask for mask in range(1, 65536)
                    if all(sums[k - 1][mask] == 0 for k in range(1, h + 1))]
            nsym = nasym = 0
            minS = None
            t_ok = s_ok = True
            for mask in sols:
                tw = tower(mask, n)
                if not check_levels(tw, w, p, h):
                    t_ok = False
                d0 = tw[0][1]
                S = sum(1 for x in d0 if x)
                if S == 0:
                    nsym += 1
                else:
                    nasym += 1
                    minS = S if minS is None else min(minS, S)
                # mass gap at every level with h_l >= 1 and d_l != 0
                for l, (m, d) in enumerate(tw):
                    hl = h >> l
                    if hl < 1:
                        break
                    n2 = 2 * sum(x * x for x in d)
                    if n2 and n2 ** (m // 4) < p ** ((hl + 1) // 2):
                        s_ok = False
                # Newton floor U'' at level 0
                if 0 < S <= h and not (S == h + 1 and h % 2 == 0):
                    if S <= h:                      # violates |S| >= h+1
                        s_ok = s_ok and False
            thr = 0
            while (2 * (thr + 1)) ** (n // 4) < p ** ((h + 1) // 2):
                thr += 1
            thr += 1        # smallest |S| allowed by the mass gap
            print(f"  {p:>7} {h:>2} {len(sols):>6} {nsym:>5} {nasym:>5}"
                  f" {ref[(h // 2, p)]:>9} {str(minS):>7} {h + 1:>9} {thr:>11}"
                  f" {'YES' if t_ok else 'NO':>5} {'YES' if s_ok else 'NO':>5}")
        # full equivalence of (T) on ALL masks, h = 2, this p
        if p == 17:
            bad = 0
            for mask in range(1, 65536):
                gap = sums[0][mask] == 0 and sums[1][mask] == 0
                tw = tower(mask, n)
                if gap != check_levels(tw, w, p, 2):
                    bad += 1
            print(f"        [T equivalence on all 65535 masks, h=2, p=17: "
                  f"{'0 mismatches' if bad == 0 else f'{bad} MISMATCHES'}]")
    print("\n  Columns: sym = solutions with d_0 = 0; N(8,h/2) = recursion reference"
          " (must equal sym);\n  min|S| over asymmetric solutions vs the two floors"
          " (Newton h+1; mass gap p^{4ceil(h/2)/n}/2).")


def census_n32():
    n, kmax = 32, 3
    print("\n" + "=" * 100)
    print("(B) n = 32 MEET-IN-THE-MIDDLE CENSUS -- the mass-gap window at larger p")
    print("=" * 100)
    print(f"  {'p':>7} {'h':>2} {'N':>7} {'sym':>6} {'asym':>6} {'min|S|':>7}"
          f" {'S thr |S|>=':>11} {'T ok':>5} {'S ok':>5}")
    for p in (12289, 65537, 786433):
        w, dom = domain(p, n)
        for h in (1, 2, 3):
            # low half: exponents 0..15, high half: 16..31
            lowsum = defaultdict(list)
            pw = [[pow(dom[e], k, p) for e in range(n)] for k in range(kmax + 1)]
            for mask in range(65536):
                key = tuple(sum(pw[k][e] for e in range(16) if (mask >> e) & 1) % p
                            for k in range(1, h + 1))
                lowsum[key].append(mask)
            sols = []
            for mask in range(65536):
                key = tuple((-sum(pw[k][e + 16] for e in range(16) if (mask >> e) & 1)) % p
                            for k in range(1, h + 1))
                for lo in lowsum.get(key, ()):
                    full = lo | (mask << 16)
                    if full:
                        sols.append(full)
            nsym = nasym = 0
            minS = None
            t_ok = s_ok = True
            for mask in sols:
                tw = tower(mask, n)
                if not check_levels(tw, w, p, h):
                    t_ok = False
                d0 = tw[0][1]
                S = sum(1 for x in d0 if x)
                if S == 0:
                    nsym += 1
                else:
                    nasym += 1
                    minS = S if minS is None else min(minS, S)
                for l, (m, d) in enumerate(tw):
                    hl = h >> l
                    if hl < 1:
                        break
                    n2 = 2 * sum(x * x for x in d)
                    if n2 and n2 ** (m // 4) < p ** ((hl + 1) // 2):
                        s_ok = False
            thr = 0
            while (2 * (thr + 1)) ** (n // 4) < p ** ((h + 1) // 2):
                thr += 1
            thr += 1
            print(f"  {p:>7} {h:>2} {len(sols):>7} {nsym:>6} {nasym:>6} {str(minS):>7}"
                  f" {thr:>11} {'YES' if t_ok else 'NO':>5} {'YES' if s_ok else 'NO':>5}")
    print("\n  Predictions: (65537, h=3) asymmetric-at-0 needs |S| >= 9;"
          " (786433, h=3) needs |S| >= 15 of max 16.")


def prize_scale():
    print("\n" + "=" * 100)
    print("(C) THE MASS GAP AT THE PRIZE  (n = 2^20, b = 255): |S| >= p^{2h/n}/2 per level")
    print("=" * 100)
    from math import log2
    n, b = 2 ** 20, 255

    def H2(x):
        return -x * log2(x) - (1 - x) * log2(1 - x) if 0 < x < 1 else 0.0

    print(f"  {'rho':>7} {'delta':>8} {'h':>7} {'2hb/n':>7} {'|S| floor':>12}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        for name, delta in (("delta_B", {0.5: 0.46296, 0.25: 0.71433, 0.125: 0.84099,
                                         0.0625: 0.90494}[rho]),
                            ("mid", None), ("r_E", {0.5: 0.49608, 0.25: 0.74680,
                                                    0.125: 0.87284, 0.0625: 0.93616}[rho])):
            if delta is None:
                lo = {0.5: 0.46296, 0.25: 0.71433, 0.125: 0.84099, 0.0625: 0.90494}[rho]
                hi = {0.5: 0.49608, 0.25: 0.74680, 0.125: 0.87284, 0.0625: 0.93616}[rho]
                delta = (lo + hi) / 2
            h = round(n * (1 - rho - delta))
            expo = 2 * h * b / n
            print(f"  {rho:>7.4f} {delta:>8.5f} {h:>7} {expo:>7.2f} 2^{expo - 1:<10.1f}")
    print("\n  Reading: every non-crystal solution on the strip carries, at each level")
    print("  where it is asymmetric at all, an antisymmetric mass of at least p^{2h/n}.")
    print("  Scale-invariant (h_l/m = h/n), so the same floor at every fold depth.")


def main():
    census_n16()
    census_n32()
    prize_scale()


if __name__ == "__main__":
    main()
