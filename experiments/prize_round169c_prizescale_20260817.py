"""ROUND 169 section 3 -- prize-scale first-collision weight m* and relation supply.

Relations occur in Galois orbits of size 2h, so the first-moment parameter is (box)/(2h*p).
Compares the mu-exact criterion (mu(d) = ||d||_1/2 <= m, with o even by the parity lemma) against
the naive ||d||^2 <= 4m used in R166/168.  RESULT: m* = 50 (mu) vs 35 (naive), i.e. fibers are
exactly 1 for all m <= 49 at prize scale; and there are NO ternary relations (2^-60.1 orbits).
"""
from math import comb, log2

h, p, G = 128, 1 << 255, 256          # rank, prime, Galois orbit size 2h


def count_mu(M, parity=True):
    """# vectors with c coords +-2, o coords +-1, mu = c + o/2 <= M (o even if parity)."""
    tot = 0
    for c in range(0, M + 1):
        step = 2 if parity else 1
        for o in range(0, 2 * (M - c) + 1, step):
            tot += comb(h, c) * comb(h - c, o) * (1 << (c + o))
    return tot


def count_norm(M):
    """naive R166/168 criterion: ||d||^2 = 4c + o <= 4M."""
    tot = 0
    for c in range(0, M + 1):
        for o in range(0, 4 * M - 4 * c + 1):
            tot += comb(h, c) * comb(h - c, o) * (1 << (c + o))
    return tot


if __name__ == "__main__":
    print(f"prize: h={h}, p~2^255, orbit size {G}")
    print(f"box [-2..2]^h = 2^{h*log2(5):.1f}  -> orbits ~ 2^{h*log2(5)-255-log2(G):.1f}")
    print(f"ternary box 3^h = 2^{h*log2(3):.1f} -> orbits ~ "
          f"2^{h*log2(3)-255-log2(G):.1f}   (NONE: the doubled-ternary/crystal "
          f"collision mechanism is absent at prize scale)")
    first_mu = first_nv = None
    for m in range(1, 70):
        a = count_mu(m) / (p * G)
        b = count_norm(m) / (p * G)
        if a >= 1 and first_mu is None:
            first_mu = m
        if b >= 1 and first_nv is None:
            first_nv = m
        if 44 <= m <= 52:
            print(f"  m={m:>3}  orbits(mu<=m) = 2^{log2(a):>7.2f}")
        if first_mu and m > first_mu:
            break
    print(f"\n*** first-collision weight m* = {first_mu}  (naive ||d||^2<=4m gave {first_nv})")
    print(f"    => max_lambda N_m = 1 for all m <= {first_mu-1}")
    print("\nrelation-orbit supply at the binding weights:")
    for m in (60, 64, 72, 80, 92, 128):
        a, b = count_mu(m) / (p * G), count_norm(m) / (p * G)
        print(f"  m={m:>4}: mu-exact 2^{log2(a):>6.1f}   naive 2^{log2(b):>6.1f}   "
              f"(l1 correction worth {log2(b)-log2(a):>5.1f} bits)")
    print("\ndominant relation shape at the threshold:")
    for M in (50, 64):
        best, tot = None, 0
        for c in range(0, M + 1):
            for o in range(0, 2 * (M - c) + 1, 2):
                v = comb(h, c) * comb(h - c, o) * (1 << (c + o))
                tot += v
                if best is None or v > best[0]:
                    best = (v, c, o)
        v, c, o = best
        print(f"  mu<={M}: c={c} twos, o={o} ones, support={c+o}, l1={2*c+o}, "
              f"||d||^2={4*c+o}  (certificate is 15.83 -- not binding; SUPPLY binds)")
