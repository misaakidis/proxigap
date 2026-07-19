"""Target E': does the anomaly RECURSE down the FRI tower?

targetEprime.md Sec 6.1: R_3 counts pairs matching in first moment at level v
whose folds match in first moment at level v-1.  Sec 6.4 located the anomaly in
the LIFTING RATE: too many level-(v-1) matches admit a level-v lift.

If the anomaly is a property of the PRIME (some p are "bad" for first-moment
matching among roots of unity, at every level), then the same prime should be
anomalous at level v-1 as well, and the phenomenon recurses -- which would make
the FRI tower recursion the right proof structure.

If instead the anomaly lives only in the PAIRING of two consecutive levels, then
r1 at level v-1 will look normal at the spike primes and the recursion buys
nothing.

Measures, for the same prime p:
    r1(v)   = excess_1(s)   / (s^6/p)          first-moment excess at level v
    r1(v-1) = excess_1(s/2) / ((s/2)^6/p)      ... at level v-1
    r1(v-2) = excess_1(s/4) / ((s/4)^6/p)      ... at level v-2
against the spike/control classification from targetEprime_decomposition.py.
"""

from experiments.targetEprime_decomposition import E_first, primes_mod


def char0_E(s):
    """E_C = min over large p (excess for the first condition is >= 0)."""
    big = primes_mod(s, 60 * s * s, 400 * s * s, cap=6)
    return min(E_first(p, s) for p in big)


if __name__ == "__main__":
    levels = [64, 32, 16]
    EC = {s: char0_E(s) for s in levels}
    print("E_C by level:", EC)
    print()
    # p=7937 is the s=64 spike (r2=22.25); others are controls / mild
    tagged = [(7937, "SPIKE  r2=22.25"), (2113, "control r2=0.95"),
              (3329, "mild   r2=2.31"), (9473, "mild   r2=6.42"),
              (5953, "mild   r2=5.33"), (2689, "mild   r2=1.99")]
    print(f"{'p':>7}  {'tag':<16}" + "".join(f"{'r1(s='+str(s)+')':>13}" for s in levels))
    for p, tag in tagged:
        cells = []
        for s in levels:
            if (p - 1) % s:
                cells.append("   n/a")
                continue
            e1 = E_first(p, s) - EC[s]
            base = s ** 6 / p
            cells.append(f"{e1/base:>13.2f}")
        print(f"{p:>7}  {tag:<16}" + "".join(cells))
