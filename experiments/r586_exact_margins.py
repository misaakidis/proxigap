import itertools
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
def ring_mul(x, y, H):
    out = [0]*(2*H)
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj: out[i+j] += xi*yj
    for i in range(2*H-1, H-1, -1):
        if out[i]: out[i-H] -= out[i]; out[i] = 0
    return out[:H]
def evec(cells, H):
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s, H))
        coefs = new
    return coefs
def val(x, H):
    best = None
    for s in range(H):
        b = 0
        for r in range(s, H):
            if x[r]: b += comb(r, s)*x[r]
        if b:
            d = H*((b & -b).bit_length()-1) + s
            if best is None or d < best: best = d
        if best is not None and best <= s: break
    return best

# exact max over all pair-free configs at n=8, n=16
for n in (8, 16):
    h = n//2
    mx = (-1, None, None)
    for sigma in itertools.product((0,1,-1), repeat=h):
        cells = [(c, sigma[c]) for c in range(h) if sigma[c]]
        if not cells: continue
        ev = evec(cells, h)
        for j in range(1, len(cells)+1):
            v = val(ev[j], h)
            if v is None: print("VANISH", n, sigma, j)
            elif v > mx[0]: mx = (v, j, (sigma, len(cells)))
    print(f"n={n}: exhaustive max v = {mx[0]} at j={mx[1]}, m={mx[2][1]}; 2h={n}; ratio {mx[0]/n:.3f}")

# bracket decomposition of the v=30 witness at n=32
sigma = (0,-1,0,1,-1,1,1,0,-1,1,1,-1,0,1,0,0); n, h, H2 = 32, 16, 8
cells = [(c, sigma[c]) for c in range(h) if sigma[c]]
ev = evec(cells, h)
A = [(c//2, sigma[c]) for c in range(0, h, 2) if sigma[c]]
B = [(c//2, sigma[c]) for c in range(1, h, 2) if sigma[c]]
eA, eB = evec(A, H2), evec(B, H2)
j = 5
X = [0]*H2; Y = [0]*H2
for b in range(0, min(j, len(eB)-1)+1):
    a = j - b
    if a >= len(eA): continue
    term = ring_mul(eA[a], eB[b], H2)
    if b % 2 == 0: X = ring_add(X, mul_mono(term, b//2, 1, H2))
    else:          Y = ring_add(Y, mul_mono(term, (b-1)//2, 1, H2))
print(f"v=30 witness: m_A={len(A)}, m_B={len(B)}, j=5: v'(X_5)={val(X,H2)}, v'(Y_5)={val(Y,H2)}, v(c_5)={val(ev[5],h)}")
print(f"  term depths in X_5 (b even): ", [(b, val(ring_mul(eA[5-b], eB[b], H2), H2)) for b in (0,2,4) if 5-b < len(eA) and b < len(eB)])
print(f"  term depths in Y_5 (b odd):  ", [(b, val(ring_mul(eA[5-b], eB[b], H2), H2)) for b in (1,3,5) if 5-b < len(eA) and b < len(eB)])
print(f"  child e-depths A: ", [val(e, H2) for e in eA[1:]])
print(f"  child e-depths B: ", [val(e, H2) for e in eB[1:]])
