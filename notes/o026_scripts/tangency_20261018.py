"""2-adic tangency test (model L = 16 labels, r = 6, bases P = 5-subsets): integer pencils on F[Y]_{<=7};
first-turn line n0 = phi1((Y-1)^5-data) x phi2(...) mod 2; classes: n0 = 0 (degenerate), tangent (n0 ~ (1,0,1)), q0(1) odd (empty),
else (one-completion).  For each pencil count bases with 0/1/2 S-dependent completions exactly (two 31-bit proxy primes)."""
import itertools, collections, numpy as np
from math import comb
from sympy import nextprime
L, r = 16, 6
def primes():
    q, out = 2**31, []
    while len(out) < 2:
        q = nextprime(q)
        if (q - 1) % 32 == 0: out.append(q)
    return out
PR = primes()
def tables(p):
    for a in range(2, 10**6):
        rt = pow(a, (p - 1) // 32, p)
        if pow(rt, 16, p) != 1: break
    lab = [pow(rt, 2 * m, p) for m in range(L)]
    bases = list(itertools.combinations(range(L), r - 1))
    V = np.zeros((len(bases), r + 2), dtype=np.int64)   # V_P degree 5, padded to 8 coeffs
    for i, P in enumerate(bases):
        w = [1]
        for m in P:
            nw = [0] * (len(w) + 1)
            for j, c in enumerate(w):
                nw[j + 1] = (nw[j + 1] + c) % p; nw[j] = (nw[j] - c * lab[m]) % p
            w = nw
        V[i, :r] = w
    YV = np.roll(V, 1, axis=1); YV[:, 0] = 0
    Y2V = np.roll(V, 2, axis=1); Y2V[:, :2] = 0
    return lab, bases, V, YV, Y2V
TB = [(p,) + tables(p) for p in PR]
base0 = [((-1) ** (r - 1 - j)) * comb(r - 1, j) for j in range(r)] + [0, 0]   # (Y-1)^5
def shift(v, s): return [0] * s + v[:len(v) - s]
rng = np.random.default_rng(3)
stats = collections.defaultdict(collections.Counter)
for trial in range(3000):
    c1 = rng.integers(-2, 3, size=r + 2); c2 = rng.integers(-2, 3, size=r + 2)
    f = lambda c, v: int(sum(int(a) * b for a, b in zip(c, v)))
    phib = [[f(c, base0), f(c, shift(base0, 1)), f(c, shift(base0, 2))] for c in (c1, c2)]
    n0 = np.cross(phib[0], phib[1]) % 2
    if not n0.any(): cls = "degenerate"
    elif tuple(n0) == (1, 0, 1): cls = "tangent"
    elif (n0[0] + n0[1] + n0[2]) % 2: cls = "empty"
    else: cls = "one-completion"
    # exact completions per base: x in mu_16 \ P with q_P(x) = 0 at both primes, excluding fixed-functional captures
    counts = None
    for p, lab, bases, V, YV, Y2V in TB:
        a1 = np.stack([(V @ (c1 % p)) % p, (YV @ (c1 % p)) % p, (Y2V @ (c1 % p)) % p], axis=1)
        a2 = np.stack([(V @ (c2 % p)) % p, (YV @ (c2 % p)) % p, (Y2V @ (c2 % p)) % p], axis=1)
        n = np.stack([(a1[:, 1] * a2[:, 2] - a1[:, 2] * a2[:, 1]) % p, (a1[:, 2] * a2[:, 0] - a1[:, 0] * a2[:, 2]) % p,
                      (a1[:, 0] * a2[:, 1] - a1[:, 1] * a2[:, 0]) % p], axis=1)
        X = np.array(lab, dtype=np.int64)
        q = (n[:, 0:1] + n[:, 1:2] * X[None, :] % p + n[:, 2:3] * (X * X % p)[None, :]) % p   # bases x labels
        member = np.zeros_like(q, dtype=bool)
        for i, P in enumerate(bases):
            member[i, list(P)] = True
        fixed = (n == 0).all(axis=1)   # n = 0: the two projected functionals are dependent: a fixed functional pierces all completions
        z = (q == 0) & ~member & ~fixed[:, None]
        counts = z if counts is None else counts & z
    per = counts.sum(axis=1)
    stats[cls].update(per.tolist())
for cls, c in stats.items():
    tot = sum(c.values())
    print(f"{cls}: bases by number of completions {dict(sorted(c.items()))}; mean {sum(k * v for k, v in c.items()) / tot:.4f}")
