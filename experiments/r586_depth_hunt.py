# R586: hill-climb hunt for maximal v_q(e_j) over pair-free configs.
# Target: refute or survive "one halving suffices" (v < 2h) at n = 32, 64.
import random, time
from math import comb

def mul_mono(x, c, sgn, H):
    out = [0]*H
    for i, xi in enumerate(x):
        if xi:
            p = i + c; s = sgn
            while p >= H: p -= H; s = -s
            out[p] += s*xi
    return out
def ring_add(x, y): return [a+b for a,b in zip(x,y)]
def evec(cells, H):
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s, H))
        coefs = new
    return coefs

CMB = {}
def val(x, H):
    best = None
    for s in range(H):
        b = 0
        for r in range(s, H):
            if x[r]:
                key = (r, s)
                c = CMB.get(key)
                if c is None: c = CMB[key] = comb(r, s)
                b += c*x[r]
        if b:
            v2 = (b & -b).bit_length() - 1
            d = H*v2 + s
            if best is None or d < best: best = d
            if best == s: break  # cannot do better than s at larger s? no: larger s only larger. s increases; h*v2>=0 so d>=s; once best <= current s, stop
        if best is not None and best <= s: break
    return best

def fitness(sigma, h):
    cells = [(c, sigma[c]) for c in range(h) if sigma[c]]
    if not cells: return -1, None, None
    ev = evec(cells, h)
    best = -1; bj = None
    for j in range(1, len(cells)+1):
        v = val(ev[j], h)
        if v is None:
            return 10**9, j, len(cells)   # e_j = 0 : counterexample to the prize itself
        if v > best: best = v; bj = j
    return best, bj, len(cells)

def hunt(n, seconds, seed):
    h = n//2
    random.seed(seed)
    t0 = time.time()
    gbest = (-1, None, None, None)
    while time.time() - t0 < seconds:
        sigma = [random.choice((0,1,-1)) for _ in range(h)]
        f, j, m = fitness(sigma, h)
        improved = True
        while improved and time.time() - t0 < seconds:
            improved = False
            order = list(range(h)); random.shuffle(order)
            for c in order:
                old = sigma[c]
                for new in (0, 1, -1):
                    if new == old: continue
                    sigma[c] = new
                    f2, j2, m2 = fitness(sigma, h)
                    if f2 > f:
                        f, j, m = f2, j2, m2; improved = True; break
                else:
                    sigma[c] = old; continue
                break
        if f > gbest[0]:
            gbest = (f, j, m, list(sigma))
            print(f"  n={n}: v={f} at j={j}, m={m}, 2h={2*h}  {'*** >= 2h ***' if f>=2*h else ''}")
    f, j, m, s = gbest
    print(f"n={n} FINAL: max v found = {f} (j={j}, m={m}); bound 2h = {2*h}; config {s}")

hunt(32, 75, 3)
hunt(64, 100, 4)
