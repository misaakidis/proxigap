"""Image of the barycenter at the unique radius.

N = 8, p = 17, degree < 4, distance exactly 2, which is the unique radius.
A pullback pencil's bad challenges are fibre challenges. Of 40, 24 have image
size 4, 10 have size 3, one has size 16, five have none; no non-fibre occurs.
Of 80 pencils that are not pullbacks, 69 have an exact-distance-2 bad
challenge. The image sizes are 1 (34), 2 (19), 3 (13), 4 (1), 5 (2). Two
non-fibres never share a challenge. Four of the 69 happen to use only fibres.

The square sum of the window residuals is nonzero for a non-fibre witness,
just as it is for a fibre. The average vanishes for both.

Runtime a few seconds.
"""

import itertools
import random

N, p, k = 8, 17, 4
om = 2
X = [pow(om, i, p) for i in range(N)]
centres = [pow(om, i, p) for i in range(N // 2)]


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


def is_fibre(T):
    a, b = T
    return b % p == (-a) % p


def supports(f, tt):
    if tt == 0:
        return [()] if agrees(f, X, k) else []
    return [T for T in itertools.combinations(X, tt)
            if agrees(f, [x for x in X if x not in set(T)], k)]


def pencil(kind, rng):
    rawu = {x: rng.randrange(p) for x in X}
    rawv = {x: rng.randrange(p) for x in X}
    if kind == "pull":
        u = {x: rawu[min(x, (-x) % p)] for x in X}
        v = {x: rawv[min(x, (-x) % p)] for x in X}
    else:
        u, v = rawu, rawv
    return u, v


def census(kind, trials, seed):
    rng = random.Random(seed)
    sizes, shared, examined, max_non, fibre_only = [], 0, 0, 0, 0
    for _ in range(trials):
        u, v = pencil(kind, rng)
        nb, only = 0, True
        for z in range(p):
            f = {x: (u[x] + z * v[x]) % p for x in X}
            if supports(f, 0) or supports(f, 1):
                continue
            hits = supports(f, 2)
            if not hits:
                continue
            nb += 1
            non = [T for T in hits if not is_fibre(T)]
            max_non = max(max_non, len(non))
            if len(non) >= 2:
                shared += 1
            if non:
                only = False
        if nb:
            examined += 1
            sizes.append(nb)
            if only:
                fibre_only += 1
    return {s: sizes.count(s) for s in sizes}, shared, examined, max_non, fibre_only


def win(f, c, freq):
    return (f[c] * pow(c, freq, p) + f[(-c) % p] * pow((-c) % p, freq, p)) % p


def witness():
    rng = random.Random(1)
    u, v = pencil("random", rng)
    z, T = 9, (8, 15)
    f = {x: (u[x] + z * v[x]) % p for x in X}
    hits = supports(f, 2)
    assert hits == [T] and not is_fibre(T)
    # locator (X-8)(X-15) = X^2 + ... low to high
    r, s = T
    lam = [(r * s) % p, (-r - s) % p, 1]
    Es, Qs = [], []
    for j in range(2):
        terms = []
        for c in centres:
            acc = 0
            for i, li in enumerate(lam):
                acc = (acc + li * win(f, c, 1 + j + i)) % p
            terms.append(acc)
        Es.append(sum(terms) % p)
        Qs.append(sum(t * t for t in terms) % p)
    assert Es == [0, 0] and all(q != 0 for q in Qs)
    return Qs


def main():
    hist, shared, examined, max_non, fibre_only = census("random", 80, 1)
    assert hist == {1: 34, 2: 19, 3: 13, 4: 1, 5: 2}
    assert shared == 0 and max_non == 1 and fibre_only == 4 and examined == 69
    hist, shared, examined, max_non, fibre_only = census("pull", 40, 2)
    assert hist == {4: 24, 3: 10, 16: 1}
    assert shared == 0 and max_non == 0 and fibre_only == 35 and examined == 35
    Qs = witness()
    print("PASS", "nonfibre square", Qs)


if __name__ == "__main__":
    main()
