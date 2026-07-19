"""Target E: what ARE the excess solutions?

route1a_char0_theorem.md proves that over C the only non-diagonal solutions are
cube-root triples, via the self-inversive relations

    conj(e_1) = e_2/e_3,   conj(e_2) = e_1/e_3          (valid because |a_i| = 1)

Applying these to A and to B and using that e_1,e_2 are COMMON while e_3 differs
forces e_1 = e_2 = 0.  The step that fails mod p is that complex conjugation is a
field automorphism restricting to a -> 1/a on mu_s; over F_p the inversion map
a -> 1/a is still defined on mu_s but is NOT induced by a field automorphism.  So
the excess is exactly the set of solutions that exploit that failure.

Note the identities themselves are ALGEBRAIC and do hold mod p:
    e_1(A*) = e_2(A)/e_3(A),  e_2(A*) = e_1(A)/e_3(A),  e_3(A*) = 1/e_3(A),
where A* = {1/a : a in A}.  What is lost is only "e_1(A*) = conj(e_1(A))".

When 3 does not divide s there are NO char-0 non-diagonal solutions, so every
non-diagonal solution mod p is excess.  Those s give the cleanest view, so this
script uses them.

Prints, for each collision class, the multisets and a battery of candidate
structural relations, to see what the excess solutions actually are.
"""

from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def setup(p, s):
    g = find_gen(p)
    zeta = pow(g, (p - 1) // s, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    dlog = {pow(zeta, i, p): i for i in range(s)}
    return mu, dlog


def collisions(p, s):
    """Return groups (u,v) -> list of multisets, for groups with >1 multiset."""
    mu, dlog = setup(p, s)
    groups = defaultdict(set)
    for i in range(s):
        for j in range(i, s):
            for k in range(j, s):
                a, b, c = mu[i], mu[j], mu[k]
                e1 = (a + b + c) % p
                e2 = (a * b + a * c + b * c) % p
                groups[(e1, e2)].add(tuple(sorted((a, b, c))))
    return {k: sorted(v) for k, v in groups.items() if len(v) > 1}, mu, dlog


def report(p, s, show=6):
    cols, mu, dlog = collisions(p, s)
    print(f"=== p={p} s={s} (3|s: {s%3==0})  collision classes: {len(cols)} ===")
    sizes = defaultdict(int)
    for v in cols.values():
        sizes[len(v)] += 1
    print(f"    class sizes: {dict(sorted(sizes.items()))}")

    shown = 0
    for (e1, e2), sets in sorted(cols.items()):
        if shown >= show:
            break
        shown += 1
        print(f"  --- e1={e1} e2={e2}  ({len(sets)} multisets) ---")
        for S in sets:
            e3 = (S[0] * S[1] * S[2]) % p
            logs = tuple(sorted(dlog[x] for x in S))
            print(f"      logs={logs}  e3={e3} (log {dlog.get(e3)})")
        # candidate relation: are the sets related by inversion S -> S* ?
        inv = {tuple(sorted(pow(x, p - 2, p) for x in S)) for S in sets}
        print(f"      inversion-closed: {inv == set(sets)}")
        # candidate: related by scaling by a root of unity?
        rels = []
        for S in sets[1:]:
            for lam in mu:
                if tuple(sorted(x * lam % p for x in sets[0])) == S:
                    rels.append(dlog[lam])
        print(f"      scalings from first set: {rels}")


if __name__ == "__main__":
    for p, s in [(257, 16), (401, 20), (1601, 40)]:
        report(p, s)
        print()
