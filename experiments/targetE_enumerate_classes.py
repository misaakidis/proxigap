"""Enumerate the associate classes explicitly (no inference).

targetE_associate_test.py reported "4 of 28 associate pairs" for the norm class
|N| = 2*p*65537 at s=64, p=7937, and I INFERRED a split into four 2-element
classes because 4 * C(2,2) = 4.  That is arithmetic, not enumeration: 4 pairs is
also consistent with, e.g., one 3-element class (3 pairs) plus one 2-element class
(1 pair) plus three singletons.  This settles it.

"Associate" is an equivalence relation here: within a fixed norm, x2 | x1 implies
the quotient has norm +-1, hence is a unit, hence x1 | x2 too; and divisibility
composes.  So the classes are the CONNECTED COMPONENTS of the associate graph,
computed by union-find and printed with an explicit representative for each.
"""

from collections import defaultdict
from itertools import combinations

from experiments.targetE_orbits import orbits
from experiments.targetE_factor_invariants import norm_of_logs
from experiments.targetE_associate_test import poly_of_logs, divides


class UF:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb


def run(p, s):
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    byN = defaultdict(list)
    for la, lb in free:
        N = abs(norm_of_logs(list(la), list(lb), s))
        byN[N].append((la, lb))

    print(f"=== p={p} s={s}: {len(free)} orbits, {len(byN)} norm values ===")
    total_classes = 0
    for N, items in sorted(byN.items(), key=lambda kv: -len(kv[1])):
        n = len(items)
        polys = [poly_of_logs(list(la), list(lb), s) for la, lb in items]
        uf = UF(n)
        for i, j in combinations(range(n), 2):
            if divides(polys[j], polys[i], s):
                uf.union(i, j)
        comp = defaultdict(list)
        for i in range(n):
            comp[uf.find(i)].append(i)
        sizes = sorted((len(v) for v in comp.values()), reverse=True)
        total_classes += len(comp)
        print(f"  |N|={N}: {n} orbits -> {len(comp)} classes, sizes {sizes}")
        for root, members in sorted(comp.items(), key=lambda kv: -len(kv[1])):
            la, lb = items[members[0]]
            print(f"      class size {len(members)}: rep A_logs={tuple(la)} "
                  f"B_logs={tuple(lb)}")
    print(f"  TOTAL associate classes: {total_classes}")


if __name__ == "__main__":
    run(7937, 64)
