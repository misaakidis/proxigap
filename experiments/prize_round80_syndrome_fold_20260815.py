#!/usr/bin/env python3
"""
ROUND 80 -- the exact syndrome fold recursion.

  fold(S) = {y : BOTH preimages of y lie in S}      S1 = {y : EXACTLY ONE does}, preimage x_y

    E10   p_{2r}(S)   = 2 p_r(fold S) + p_r(S1^2)
    E11   p_{2r+1}(S) = sum_{y in S1} x_y^{2r+1}          (every 'both' fibre cancels)

  So band-vanishing at (n,w) splits along parity: the ODD rows constrain S1 alone; the EVEN rows
  pin the syndrome of fold(S) GIVEN S1.  That is the (n,w) -> (n/2, floor(w/2)) recursion with a
  source term, in closed form.

  Also: a whole coset has p_r = 0 for r <= w, so toggling one leaves the syndrome fixed --
  c (crystal content) and syn are INDEPENDENT coordinates.
"""
import random


def prim(p):
    m, d, f = p-1, 2, []
    while d*d <= m:
        if m % d == 0:
            f.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        f.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in f):
            return g


def section_syn_blind():
    print("="*100)
    print("§1  syn is blind to WHOLE cosets  =>  c and syn are independent coordinates")
    print("="*100)
    for (p, n, w) in [(97, 16, 2), (193, 16, 3), (257, 32, 4), (193, 64, 3)]:
        assert (p-1) % n == 0
        z = pow(prim(p), (p-1)//n, p)
        mu = [pow(z, i, p) for i in range(n)]
        d0 = 1
        while d0 <= w:
            d0 <<= 1
        step, rng, ok, tried = n//d0, random.Random(0), True, 0
        for _ in range(3000):
            S = {i for i in range(n) if rng.random() < 0.4}
            r = rng.randrange(step)
            cos = {(r+t*step) % n for t in range(d0)}
            if cos & S and not cos <= S:
                continue
            S2 = (S-cos) if cos <= S else (S | cos)
            tried += 1
            ok &= (tuple(sum(pow(mu[i], rr, p) for i in S) % p for rr in range(1, w+1))
                   == tuple(sum(pow(mu[i], rr, p) for i in S2) % p for rr in range(1, w+1)))
        print(f"  p={p:<5} n={n:<4} w={w} d0={d0} | {tried:>5} whole-coset moves | "
              f"syn unchanged: {ok}")


def section_recursion():
    print()
    print("="*100)
    print("§2  E10 and E11, exact")
    print("="*100)
    print(f"  {'p':>6} {'n':>4} | {'trials':>7} {'E10':>7} {'E11':>7}")
    for (p, n) in [(97, 16), (193, 16), (257, 32), (769, 32), (193, 64), (257, 64), (769, 128)]:
        assert (p-1) % n == 0
        z = pow(prim(p), (p-1)//n, p)
        mu = [pow(z, i, p) for i in range(n)]
        h, rng, e10, e11, T = n//2, random.Random(1), 0, 0, 300
        for _ in range(T):
            S = {i for i in range(n) if rng.random() < rng.choice([0.2, 0.5, 0.8])}
            F = {y for y in range(h) if y in S and (y+h) in S}
            S1 = {y for y in range(h) if (y in S) != ((y+h) in S)}
            one = {y: (y if y in S else y+h) for y in S1}
            okA = okB = True
            for r in range(1, 6):
                okA &= (sum(pow(mu[i], 2*r, p) for i in S) % p
                        == (2*sum(pow(mu[(2*y) % n], r, p) for y in F)
                            + sum(pow(mu[(2*one[y]) % n], r, p) for y in S1)) % p)
                okB &= (sum(pow(mu[i], 2*r+1, p) for i in S) % p
                        == sum(pow(mu[one[y]], 2*r+1, p) for y in S1) % p)
            e10 += okA
            e11 += okB
        print(f"  {p:>6} {n:>4} | {T:>7} {e10:>7} {e11:>7}")


if __name__ == "__main__":
    section_syn_blind()
    section_recursion()
