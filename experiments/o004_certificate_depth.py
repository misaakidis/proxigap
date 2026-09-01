"""O004 — the kill as a depth comparison.

  d_S := min_{u in S} v(Psi(e_u))   -- the CERTIFICATE DEPTH.
  Every depth coordinate j < d_S annihilates im Psi|_S, so each is a
  certificate, and darkness requires v(gamma+Q) >= d_S.

  THE TWO CERTIFICATE IDENTITIES (exact):
      [Z^0] Psi(e_u) = C(m,2) + m + 1
      [Z^1] Psi(e_u) = (C(m,2) + 1)(u mod 2) + n1(n0+1)
  so, at m = 2 mod 4 (the mass theorem), the second is u-free and equals
  n1(n0+1):
      d_S >= 1  <=>  THE MASS THEOREM      (m = 2 mod 4)      [P, S142]
      d_S >= 2  <=>  THE EVEN-SPLIT LAW    (n1 even)          [M, O001]

  THE MEASUREMENT: on every exhaustive family, v(target) < d_S kills
      h=8   4/4      h=16  32/40      h=32  64/80
  and every survivor has v(e1) = h/2, i.e. is a PACKET.

Run: python3 experiments/o004_certificate_depth.py
"""
import itertools
import random
from collections import Counter
from math import comb


def masks(N):
    return [sum(1 << i for i in range(N) if not (i >> b) & 1) for b in range(N.bit_length() - 1)]


def dep(F, N, M):
    for b in range(N.bit_length() - 1):
        F ^= (F >> (1 << b)) & M[b]
    return N if F == 0 else (F & -F).bit_length() - 1


def bits(v):
    return sum(1 << i for i, c in enumerate(v) if c)


def conv(a, b, h):
    r = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[(i + j) % h] ^= 1
    return r


def dil(f, r, h):
    g = [0] * h
    for i, c in enumerate(f):
        if c:
            g[(r * i) % h] ^= 1
    return g


def ek(S, k, h):
    f = [0] * h
    for c in itertools.combinations(sorted(S), k):
        f[sum(c) % h] ^= 1
    return f


def psi(S, f, h):
    e1, e2 = ek(S, 1, h), ek(S, 2, h)
    return [a ^ b ^ c for a, b, c in zip(conv(e2, f, h), conv(e1, dil(f, 2, h), h), dil(f, 3, h))]


def cert_depth(S, h, Mh):
    out = h
    for u in S:
        e = [0] * h
        e[u] = 1
        out = min(out, dep(bits(psi(S, e, h)), h, Mh))
    return out


def target(S, h):
    n = 2 * h
    M = [0] * n
    for a, b, c in itertools.combinations(sorted(S), 3):
        M[(a + b + c) % n] += 1
    return [((M[s] - M[s + h]) // 2) % 2 for s in range(h)]


# ---------------------------------------------------- the two identities
def check_identities(trials=600, seed=3):
    random.seed(seed)
    n = ok0 = ok1 = 0
    for kappa in (3, 4, 5):
        h, M = 2 ** kappa, masks(2 ** kappa)
        for _ in range(trials):
            m = random.randint(3, h - 1)
            S = tuple(sorted(random.sample(range(h), m)))
            n0 = sum(1 for x in S if x % 2 == 0)
            n1 = m - n0
            for u in S[:3]:
                e = [0] * h
                e[u] = 1
                F = bits(psi(S, e, h))
                for b in range(h.bit_length() - 1):
                    F ^= (F >> (1 << b)) & M[b]
                n += 1
                ok0 += ((F >> 0) & 1) == (comb(m, 2) + m + 1) % 2
                ok1 += ((F >> 1) & 1) == ((comb(m, 2) + 1) * (u % 2) + n1 * (n0 + 1)) % 2
    return ok0, ok1, n


# ---------------------------------------------------- the census families
def cm(a, b, n):
    r, x, i = 0, a, 0
    while x:
        if x & 1:
            r ^= (((b << i) | (b >> (n - i))) & ((1 << n) - 1)) if i else b
        x >>= 1
        i += 1
    return r


def emask(S, n, k):
    F = 0
    for c in itertools.combinations(sorted(S), k):
        F ^= 1 << (sum(c) % n)
    return F


def census_complement(h, tsize):
    """phase shadows of mass h - tsize, via the complement identity."""
    n, M, full = 2 * h, masks(2 * h), list(range(h))
    E = [1 if k == 0 else emask(full, n, k) for k in range(4)]
    out = []
    for T in itertools.combinations(range(h), tsize):
        e1, e2, e3 = emask(T, n, 1), emask(T, n, 2), emask(T, n, 3)
        h1 = e1
        h2 = cm(e1, e1, n) ^ e2
        h3 = cm(e1, h2, n) ^ cm(e2, h1, n) ^ e3
        if dep(E[3] ^ cm(E[2], h1, n) ^ cm(E[1], h2, n) ^ h3, n, M) >= h:
            Tt = set(T)
            out.append(tuple(x for x in range(h) if x not in Tt))
    return out


def families(h):
    M2 = masks(2 * h)
    if h <= 16:
        return [S for m in range(3, h + 1) for S in itertools.combinations(range(h), m)
                if dep(emask(S, 2 * h, 3), 2 * h, M2) >= h]
    return ([S for S in itertools.combinations(range(32), 6)
             if dep(emask(S, 64, 3), 64, M2) >= 32]
            + census_complement(32, 6) + census_complement(32, 2))


if __name__ == "__main__":
    ok0, ok1, n = check_identities()
    print(f"identity [Z^0] Psi(e_u) = C(m,2)+m+1                     : {ok0}/{n}")
    print(f"identity [Z^1] Psi(e_u) = (C(m,2)+1)(u%2) + n1(n0+1)     : {ok1}/{n}")
    print("   => d_S >= 1 <=> mass theorem ;  d_S >= 2 <=> even-split law\n")

    print("the depth comparison, on every exhaustive family")
    print("   h   mass   n    v(e1)  d_S  v(target)  verdict")
    for h in (8, 16, 32):
        Mh = masks(h)
        tab = Counter()
        killed = total = 0
        for S in families(h):
            V = dep(bits(ek(S, 1, h)), h, Mh)
            dS = cert_depth(S, h, Mh)
            vt = dep(bits(target(S, h)), h, Mh)
            tab[(len(S), V, dS, vt)] += 1
            total += 1
            killed += vt < dS
        for (m, V, dS, vt), c in sorted(tab.items()):
            print(f"  {h:>3}  {m:>4}  {c:<4} {V:>5}  {dS:>3}  {vt:>8}    "
                  f"{'KILLED' if vt < dS else 'survives (packet)'}")
        print(f"      -> h={h}: {killed}/{total} killed by depth alone\n")
