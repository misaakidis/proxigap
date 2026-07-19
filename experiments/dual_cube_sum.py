"""New angle: bound the +-1-codeword count by the DUAL character sum (MacWilliams
over the cube), which is only w-dimensional.

Identity (verified):  |C cap {-1,0,1}^s| = (1/p^w) sum_{xi in F_p^w} prod_i
   (1 + 2 cos(2 pi phi_xi(zeta^i)/p)),   phi_xi(x) = sum_{j=1}^w xi_j x^j,
C = [s, s-w, w+1] RS code. Main term xi=0: 3^s/p^w = annealed |cube cap C|.

KEY structural fact: the local factor 1+2cos(theta) has MAHLER MEASURE 1 (roots
e^{+-2pi i/3} on the unit circle), so mean_theta log|1+2cos theta| = 0. If
phi_xi(zeta^i) equidistributes on mu_s (Weil, degree-w phase), the xi!=0 products
are subexponential and the sum is MAIN-DOMINATED => +-1 syndromes equidistribute.

Tests: (a) verify identity (direct 3^s enumeration, small s);
       (b) main-dominance: sum_{xi!=0} prod  vs  main 3^s;  and max resonance
           prod over xi!=0 (which xi = structured phi resonate?).
"""
import itertools, cmath, math
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def dual_sum(p, s, w, verify=False):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    zpow = [[powmod(zeta, (i * j) % s, p) for j in range(1, w + 1)] for i in range(s)]
    cosv = [1 + 2 * math.cos(2 * math.pi * t / p) for t in range(p)]
    main = 3.0 ** s / p ** w
    total = 0.0
    off = 0.0
    maxprod = 0.0; maxxi = None
    for xi in itertools.product(range(p), repeat=w):
        prod = 1.0
        for i in range(s):
            t = 0
            for j in range(w): t += xi[j] * zpow[i][j]
            prod *= cosv[t % p]
        total += prod
        if any(xi):
            off += prod
            if abs(prod) > maxprod: maxprod = abs(prod); maxxi = xi
    count = total / p ** w
    print(f"  RS[s={s},k={s-w},d={w+1}]/F_{p}: |C cap cube| = {count:.1f}  "
          f"main 3^s/p^w = {main:.1f}  off/main = {off/main:+.4f}  "
          f"max|prod(xi!=0)|/3^s = {maxprod/3.0**s:.2e} at xi={maxxi}")
    if verify:
        # direct count of +-1 vectors (all of {-1,0,1}^s) in C=ker H
        col = [tuple(zpow[i][j] for j in range(w)) for i in range(s)]
        cnt = 0
        for v in itertools.product((-1, 0, 1), repeat=s):
            ok = True
            for j in range(w):
                if sum(v[i] * col[i][j] for i in range(s)) % p != 0:
                    ok = False; break
            if ok: cnt += 1
        print(f"      verify: direct |C cap cube| = {cnt}  ({'MATCH' if abs(cnt-count)<0.5 else 'MISMATCH'})")


if __name__ == "__main__":
    dual_sum(13, 12, 2, verify=True)
    dual_sum(17, 16, 2)
    dual_sum(17, 16, 3)
    dual_sum(97, 32, 2)
    dual_sum(97, 32, 3)
    dual_sum(193, 64, 2)
    print()
    print("Main-dominated (|off/main| << 1, max|prod|/3^s tiny) => +-1 syndromes")
    print("equidistribute, |C cap cube| ~ 3^s/p^w annealed. Large resonances would")
    print("localize the obstruction to specific structured phi_xi.")
