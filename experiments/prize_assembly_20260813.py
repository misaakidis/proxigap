#!/usr/bin/env python3
r"""THE PRIZE ASSEMBLED: exact constants for the unconditional two-sided pin.

P1 (freeze flank).  Level l of the fold tower (m = n/2^l, h_l = floor(h/2^l))
is FROZEN -- its imbalance d_l is forced to 0 for every admissible field with
log2 p = b -- when the arithmetic cost of a nonzero imbalance exceeds its
maximal archimedean height:
        ceil(h_l/2) * b  >  (m/4) * (log2(m/2) + 2l)
[proof chain: power-basis => alpha_{d_l} != 0; the ceil(h_l/2) odd demands are
evaluations at distinct primitive m-th roots mod p => distinct split primes
divide alpha => |Norm| >= p^{ceil(h_l/2)}; Parseval gives sum |sigma(alpha)|^2
= (m/2)||d||_2^2 <= (m/2)^2 4^l; AM-GM caps log2|Norm| by the RHS].
If EVERY level with h_l >= 1 is frozen, the configuration is a union of
mu_{2^{L+1}}-cosets (L = floor(log2 h)), i.e. a crystal, and every such union
is dark to depth h.  delta_frozen(b, rho) = the largest delta with all levels
frozen (monotone in h => binary search).

P4 (irreducibility).  Level l admits a NONZERO admissible imbalance whenever
        (m/2) * log2(2^{l+1} + 1)  >  ceil(h_l/2) * b
(pigeonhole on the syndrome map from the box [-2^l, 2^l]^{m/2}; every such d is
realizable as the level-l difference of an upstairs configuration).  At such
levels NO per-level rigidity statement can hold: the strip is irreducibly a
COUNTING problem.

Also computed: the gas/budget radius r_E' (annealed count under 2^-128), the
rung values, and the final bracket.
"""
import math


def freeze_ok(h, n, b):
    """all levels with h_l >= 1 frozen?"""
    l = 0
    while (h >> l) >= 1:
        m = n >> l
        if m < 2:
            return False
        odd = ((h >> l) + 1) // 2
        rhs = (m / 4) * (math.log2(m / 2) + 2 * l)
        if odd * b <= rhs:
            return False
        l += 1
    return True


def delta_frozen(n, b, rho):
    lo, hi = 1, n  # h range; freeze_ok monotone increasing in h
    if not freeze_ok(n // 2, n, b):
        pass
    # find minimal h with all-frozen
    lo, hi = 1, int(n * (1 - rho))
    if not freeze_ok(hi, n, b):
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if freeze_ok(mid, n, b):
            hi = mid
        else:
            lo = mid + 1
    return 1 - rho - lo / n, lo


def level_table(h, n, b):
    rows = []
    l = 0
    while (h >> l) >= 1:
        m = n >> l
        odd = ((h >> l) + 1) // 2
        cost = odd * b
        cap = (m / 4) * (math.log2(m / 2) + 2 * l)
        box = (m / 2) * math.log2(2 ** (l + 1) + 1)
        rows.append((l, m, h >> l, cost, cap, cost > cap, box, box > cost))
        l += 1
    return rows


def main():
    n, b = 2 ** 20, 255
    print("=" * 106)
    print("(A) P1: the freeze flank delta_frozen(b, rho) -- all-levels-frozen"
          " => crystal => exact count")
    print("=" * 106)
    print(f"  n = 2^20;  freeze condition per level:"
          f" ceil(h_l/2)*b > (m/4)(log2(m/2)+2l)")
    print(f"    {'rho':>6} {'b':>4} {'delta_frozen':>13} {'h*':>8}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        for bb in (255, 192, 128):
            res = delta_frozen(n, bb, rho)
            if res:
                d, hmin = res
                print(f"    {rho:>6} {bb:>4} {d:>13.5f} {hmin:>8,}")
            else:
                print(f"    {rho:>6} {bb:>4} {'NONE':>13}")

    print("\n" + "=" * 106)
    print("(B) THE LEVEL TABLE at rho = 1/2, b = 255: the binding level, and"
          " P4's pigeonhole-guaranteed accidents")
    print("=" * 106)
    for name, dlt in (("delta_frozen + eps (just above the flank)", None),
                      ("mid-strip", 0.47952), ("strip floor delta_B'", 0.46472)):
        if dlt is None:
            _, hmin = delta_frozen(n, b, 0.5)
            h = hmin - 1     # one step above the flank: first failure visible
            dlt = 0.5 - h / n
            name = f"just above the flank (h = h* - 1, delta = {dlt:.5f})"
        else:
            h = round(n * (0.5 - dlt))
        print(f"\n  --- {name}:  h = {h:,} ---")
        print(f"    {'l':>3} {'m':>9} {'h_l':>7} {'cost=odd*b':>11}"
              f" {'height cap':>11} {'frozen':>7} {'pigeonhole box':>15}"
              f" {'accidents?':>11}")
        for l, m, hl, cost, cap, fr, box, acc in level_table(h, n, b):
            if l <= 3 or not fr or acc or (h >> (l + 1)) < 1:
                print(f"    {l:>3} {m:>9,} {hl:>7,} {cost:>11,.0f}"
                      f" {cap:>11,.0f} {'YES' if fr else 'NO':>7}"
                      f" {box:>15,.0f} {'GUARANTEED' if acc else '-':>11}")
        binding = [l for l, m, hl, cost, cap, fr, box, acc
                   in level_table(h, n, b) if not fr]
        forced = [l for l, m, hl, cost, cap, fr, box, acc
                  in level_table(h, n, b) if acc]
        print(f"    unfrozen levels: {binding};  pigeonhole-guaranteed"
              f" accident levels: {forced}")

    print("\n" + "=" * 106)
    print("(C) THE KNIFE EDGE: pigeonhole box vs demand cost at the deep"
          " levels, mid-strip (bits)")
    print("=" * 106)
    h = round(n * (0.5 - 0.47952))
    for l, m, hl, cost, cap, fr, box, acc in level_table(h, n, b):
        if l >= 11:
            print(f"    l = {l:>2}: box = {box:>8.1f} bits vs cost ="
                  f" {cost:>8.1f} bits   margin = {box - cost:+9.1f}"
                  f"   {'ACCIDENTS GUARANTEED' if acc else ''}")
    print("  the prize parameters sit ON the pigeonhole edge of the deep"
          " tower (margins of a few bits either way).")

    print("\n" + "=" * 106)
    print("(D) THE OTHER FLANK AND THE BRACKET (rho = 1/2, b = 255,"
          " budget 2^-128)")
    print("=" * 106)
    r_gas = 0.5 - (n + 128) / (b * n)
    print(f"  gas/budget radius: annealed 2^n/p^h <= 2^-128 <=> h >= (n+128)/b"
          f"  =>  r_E' = {r_gas:.6f}")
    df, _ = delta_frozen(n, b, 0.5)
    print(f"  freeze flank (this round, unconditional):  delta_frozen ="
          f" {df:.5f}")
    print(f"\n  THE PIN:  delta*(prize point) is in"
          f" [{df:.5f}, {r_gas:.5f}]  --")
    print(f"    below {df:.5f}: PROVED  (all-levels freeze => crystals only"
          f" => exact census => within budget);")
    print(f"    above {r_gas:.5f}: PROVED  (banked ladder conflicts + counting"
          f" push epsilon_mca past the budget);")
    print(f"    in between: the strip, width {r_gas - df:.5f}"
          f" ({(r_gas - df) * n:,.0f} rows), IRREDUCIBLY a counting problem"
          f" by P4.")


if __name__ == "__main__":
    main()
