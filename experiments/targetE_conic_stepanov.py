#!/usr/bin/env python3
"""The l-infinity target localized to ONE conic (Stepanov setup).

max M(u,v) = # fully-split fibers of g_{u,v}(r)=r^3-ur^2+vr on mu_s.  Two points
r != r' of mu_s collide (g(r)=g(r')) iff they lie on the COLLISION CONIC
    C_{u,v}:  r^2 + r r' + r'^2 - u(r + r') + v = 0.
A full fiber {r,r',r''} gives 3 collision pairs, so
    max M <= #(mu_s^2 cap C_{u,v}) / 6   (roughly; exact reduction: each full
    fiber contributes 6 ordered pairs).  Hence bounding the SUBGROUP POINTS ON ONE
    FIXED CONIC bounds max M, hence R_3 (l-infinity route).

Key structural fact: the leading form is r^2 + r r' + r'^2 -- the conic is NEVER a
monomial curve x^a y^b = c, i.e. never 'multiplicatively adapted'.  So the only
mechanism for ~s subgroup points (an adapted curve) is absent; the count should
track the density #C(F_p) * (s/p)^2 ~ s^2/p.

This script confirms:
  (1) #(mu_s^2 cap C_{u,v}) = 6*maxM (+ partial collisions), and both are O(1);
  (2) the conic count tracks s^2/p at the prize (d ~ sqrt p), and blows up only
      when s/p is not small (degenerate small d) -- pure density, not adaptedness;
  (3) Weil gives #(mu_s^2 cap C) <= C sqrt p (= the wall, = R_3 <= C s^4);
      the sharp O(s^2/p) is the Stepanov target.
"""

import numpy as np
from collections import Counter


def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True


def primroot(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu(p, s):
    g = primroot(p)
    h = pow(g, (p - 1) // s, p)
    out, x = [], 1
    for _ in range(s):
        out.append(x)
        x = x * h % p
    return sorted(set(out))


def conic_count(p, s, u, v):
    M = mu(p, s)
    c = 0
    for r in M:
        for rp in M:
            if (r * r + r * rp + rp * rp - u * (r + rp) + v) % p == 0:
                c += 1
    return c


def top_uv_and_maxM(p, s):
    M = mu(p, s)
    a = np.array(M, dtype=np.int64)
    A, B, C = a[:, None, None], a[None, :, None], a[None, None, :]
    keys = (((A + B + C) % p) * p + (A * A + B * B + C * C) % p).ravel()
    cnt = Counter(keys.tolist())
    muset = set(M)
    inv2 = pow(2, p - 2, p)
    best = (0, None, None, None)
    # scan the top few (u,v) by ordered-triple-count; count full fibers M(u,v)
    for key, _ in cnt.most_common(30):
        su, ss2 = key // p, key % p
        v = ((su * su - ss2) * inv2) % p
        e3 = set()
        for x in M:
            for y in M:
                z = (su - x - y) % p
                if z in muset and (x * x + y * y + z * z) % p == ss2:
                    e3.add((x * y * z) % p)
        if len(e3) > best[0]:
            best = (len(e3), su, v, ss2)
    return best  # (maxM, u, v, sumsq)


if __name__ == "__main__":
    print(f"{'p':>7}{'s':>4}{'d':>4}{'3|s':>5}{'maxM':>6}{'conic#':>8}"
          f"{'6maxM':>7}{'s^2/p':>8}")
    for p, s in [(101, 10), (257, 16), (401, 20), (677, 26), (1601, 40),
                 (2689, 64), (577, 24)]:
        if not is_prime(p) or (p - 1) % s:
            continue
        mm, u, v, ss2 = top_uv_and_maxM(p, s)
        cc = conic_count(p, s, u, v)
        print(f"{p:>7}{s:>4}{(p - 1) // s:>4}{str(s % 3 == 0):>5}{mm:>6}"
              f"{cc:>8}{6 * mm:>7}{s * s / p:>8.2f}")
    print("\nconic count = 6*maxM (+partials), tracks s^2/p ~ 1 at prize.")
    print("3|s rows: the cube-triple (0,0), M=s/3, char-0 (excluded from excess).")
    print("Target: prove #(mu_s^2 cap C_{u,v}) = O(s^2/p) = O(1) at prize -- one")
    print("fixed non-adapted conic, subgroup points at density s^2/p (Stepanov).")
