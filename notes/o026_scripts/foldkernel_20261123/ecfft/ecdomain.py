"""Build an ecFFT-type domain of size 8 over F_p: L = x(Q + <G>), G of order 8 on E: y^2 = x^3 + A x + B, Q chosen so
that x is injective on the coset (coset disjoint from its negative). Fibres of the 2-isogeny with kernel <4G> are
{x(R), x(R + 4G)}. Prints 'p A B : x_1 ... x_8' for several p.
usage: python3 ecdomain.py p1 p2 ...
"""
import sys, random

def add(P, Q, A, p):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q: l = (3 * x1 * x1 + A) * pow(2 * y1, p - 2, p) % p
    else: l = (y2 - y1) * pow(x2 - x1, p - 2, p) % p
    x3 = (l * l - x1 - x2) % p
    return (x3, (l * (x1 - x3) - y1) % p)

def mul(k, P, A, p):
    R = None
    while k:
        if k & 1: R = add(R, P, A, p)
        P = add(P, P, A, p); k >>= 1
    return R

def points(A, B, p):
    sq = {}
    for y in range(p): sq.setdefault(y * y % p, []).append(y)
    return [(x, y) for x in range(p) for y in sq.get((x ** 3 + A * x + B) % p, [])]

for p in map(int, sys.argv[1:]):
    rng = random.Random(p)
    done = False
    for _ in range(400):
        A, B = rng.randrange(p), rng.randrange(p)
        if (4 * A ** 3 + 27 * B * B) % p == 0: continue
        pts = points(A, B, p)
        n = len(pts) + 1
        for G in pts:
            if mul(8, G, A, p) is None and mul(4, G, A, p) is not None:
                H = [mul(i, G, A, p) for i in range(8)]
                for Q in rng.sample(pts, min(60, len(pts))):
                    C = [add(Q, h, A, p) for h in H]
                    if any(c is None for c in C): continue
                    xs = [c[0] for c in C]
                    if len(set(xs)) == 8 and 0 not in xs:
                        print(f"{p} {A} {B} : " + " ".join(map(str, xs)), flush=True); done = True; break
                if done: break
        if done: break
