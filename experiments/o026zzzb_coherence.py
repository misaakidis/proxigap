"""Coherence across windows versus coherence on the quotient.

N = 8, p = 17, k = 4. Words are pullbacks along x |-> x^2 of
util = {1: 7, 4: 4, 16: 11, 13: 15}, vtil = {1: 2, 4: 0, 16: 15, 13: 8}.
A fibre locator X^2 - beta has one quotient challenge. That challenge is bad
for the fibre and for no other pair. The size-2 windows do not share it.

Runtime under a second.
"""

import itertools

N, p, k = 8, 17, 4
om = 2
X = [pow(om, i, p) for i in range(N)]
assert pow(om, N, p) == 1 and pow(om, N // 2, p) == p - 1
util = {1: 7, 4: 4, 16: 11, 13: 15}
vtil = {1: 2, 4: 0, 16: 15, 13: 8}
Y = list(util)
u = {x: util[pow(x, 2, p)] for x in X}
v = {x: vtil[pow(x, 2, p)] for x in X}
neg = p - 1
centres = [pow(om, i, p) for i in range(N // 2)]


def qsum(ft, m):
    return sum(ft[y] * pow(y, m, p) for y in Y) % p


def z_of(beta):
    A = (-beta * qsum(util, 1) + qsum(util, 2)) % p
    B = (-beta * qsum(vtil, 1) + qsum(vtil, 2)) % p
    if B == 0:
        return None
    return (-A * pow(B, -1, p)) % p


def fibre(beta):
    return [x for x in X if pow(x, 2, p) == beta]


def win(f, c, freq):
    return (f[c] * pow(c, freq, p) + f[(-c) % p] * pow(((-c) % p), freq, p)) % p


def row(beta, f, c):
    # X^2 - beta, even powers 2 and 4
    return ((-beta) * win(f, c, 2) + win(f, c, 4)) % p


def agrees(f, off, deg):
    base = off[:deg]

    def ev(q):
        s = 0
        for i in base:
            num = den = 1
            for l in base:
                if l != i:
                    num = num * (q - l) % p
                    den = den * (i - l) % p
            s = (s + f[i] * num * pow(den, -1, p)) % p
        return s

    return all(ev(q) == f[q] for q in off[deg:])


def is_bad(z, T):
    f = {x: (u[x] + z * v[x]) % p for x in X}
    off = [x for x in X if x not in set(T)]
    return agrees(f, off, k)


def main():
    bad = []
    for beta in Y:
        z = z_of(beta)
        T = fibre(beta)
        assert z is not None and is_bad(z, T)
        ratios = []
        total_a = total_b = 0
        for c in centres:
            a, b = row(beta, u, c), row(beta, v, c)
            total_a = (total_a + a) % p
            total_b = (total_b + b) % p
            if a == 0 and b == 0:
                ratios.append(None)
            elif b == 0:
                ratios.append("pole")
            else:
                ratios.append((-a * pow(b, -1, p)) % p)
        assert (total_a + z * total_b) % p == 0
        live = [r for r in ratios if isinstance(r, int)]
        assert live and any(r != z for r in live)
        bad.append(z)
        if beta == 4:
            assert z == 15 and set(T) == {2, 15}
            assert ratios == [5, None, 14, 13]
            assert total_a == 8 and total_b == 4
    assert sorted(bad) == [1, 7, 11, 15]

    fibre_sets = {tuple(sorted(fibre(beta))) for beta in Y}
    for z in bad:
        for T in itertools.combinations(X, 2):
            if tuple(sorted(T)) in fibre_sets:
                continue
            assert not is_bad(z, T)
    print("PASS", sorted(bad))


if __name__ == "__main__":
    main()
