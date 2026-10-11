"""Shared tools for the lift-law analysis: orbit expansion, handedness, frames, F_2-affine fitting."""
import itertools
import pickle
from collections import defaultdict

v2 = lambda x: (x & -x).bit_length() - 1
bit = lambda x, j: (x >> j) & 1


def setup(n):
    return n.bit_length() - 1


def orient(k, kp, n):
    M = n.bit_length() - 1
    return (((k + kp + 2) % (2 * n)) >> M) & 1


def pairs(cs, n):
    return [(x, y) for x, y in itertools.combinations(sorted(cs), 2) if (y - x) % n == n // 2]


def lifted(cs, L, n):
    return [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]


def hand_ks(ks, n):
    cl = {k % n: k for k in ks}
    p, q = pairs(list(cl), n)
    return orient(cl[p[0]], cl[p[1]], n) ^ orient(cl[q[0]], cl[q[1]], n)


def expand(rows, n):
    """Galois orbits: yield (cs_sorted, {L: fe}) for every class set of every orbit (32-element orbits, all lifts)."""
    for r in rows:
        cs, fe = r["cs"], r["fe"]
        for a in range(1, n, 4):
            img = {}
            for L in range(128):
                ks = [(a * k) % (2 * n) for k in lifted(cs, L, n)]
                order = sorted(range(7), key=lambda i: ks[i] % n)
                cs2 = tuple(ks[i] % n for i in order)
                L2 = sum((ks[i] >= n) << j for j, i in enumerate(order))
                img[L2] = fe[L]
            yield cs2, img, r


def load(n):
    return pickle.load(open(f"c{n}.pkl", "rb"))


def lift_profile(cs, img, sk, n):
    """('free', u) or ('h', u_lo, u_hi, hstar) or ('multi', ...)."""
    us = {L: f - sk for L, f in img.items()}
    if len(set(us.values())) == 1:
        return ("free", next(iter(us.values())))
    byh = defaultdict(set)
    for L, u in us.items():
        byh[hand_ks(lifted(cs, L, n), n)].add(u)
    if all(len(v) == 1 for v in byh.values()) and len(byh) == 2:
        u0, u1 = min(byh[0]), min(byh[1])
        return ("h", min(u0, u1), max(u0, u1), 0 if u0 > u1 else 1)
    return ("multi", tuple(sorted(set(us.values()))))


def fit_affine(samples, names, maxw=3):
    """samples: list of (feature bit tuple, target bit). Find the smallest XOR of features (+ constant) equal to the target on all."""
    m = len(names)
    found = []
    for w in range(0, maxw + 1):
        for S in itertools.combinations(range(m), w):
            for c in (0, 1):
                if all((c ^ (sum(f[i] for i in S) & 1)) == t for f, t in samples):
                    found.append((c, [names[i] for i in S]))
        if found:
            return found
    return found
