# R586: THE DEPTH RECURSION  v(c_j) = 2*min(v'X, v'Y) + [v'X == v'Y]
# Claim (one-line proof): q' = 1-zeta' has v=2; if v'X != v'Y ultrametric gives min;
# if v'X = v'Y = v, then X + zeta*Y = q'^v (u + zeta*w) with u,w units == 1 mod q'^1 (residue F_2),
# and u + zeta*w == 2 - q == -q mod q^2, so exactly one extra step.
# Verify exhaustively at n=8,16 and by sample at n=32.
import itertools, random
from math import comb

def mul_mono(x, c, sgn, H):
    out = [0]*H
    for i, xi in enumerate(x):
        if xi:
            p = i + c; s = sgn
            while p >= H: p -= H; s = -s
            out[p] += s*xi
    return out

def ring_mul(x, y, H):
    out = [0]*(2*H)
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj: out[i+j] += xi*yj
    for i in range(2*H-1, H-1, -1):
        if out[i]: out[i-H] -= out[i]; out[i] = 0
    return out[:H]

def ring_add(x, y): return [a+b for a, b in zip(x, y)]

def val(x, H):
    best = None
    for s in range(H):
        b = 0
        for r in range(s, H):
            if x[r]: b += comb(r, s)*x[r]
        if b:
            v2 = (b & -b).bit_length() - 1
            d = H*v2 + s
            if best is None or d < best: best = d
    return best

def evec(cells, H):
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s, H))
        coefs = new
    return coefs

def brackets(sigma, n):
    h, H2 = n//2, n//4
    A = [(c//2, sigma[c]) for c in range(0, h, 2) if sigma[c]]
    B = [(c//2, sigma[c]) for c in range(1, h, 2) if sigma[c]]
    eA, eB = evec(A, H2), evec(B, H2)
    m = len(A)+len(B)
    out = []
    for j in range(1, m+1):
        X = [0]*H2; Y = [0]*H2
        for b in range(0, min(j, len(eB)-1)+1):
            a = j - b
            if a >= len(eA): continue
            term = ring_mul(eA[a], eB[b], H2)
            if b % 2 == 0: X = ring_add(X, mul_mono(term, b//2, 1, H2))
            else:          Y = ring_add(Y, mul_mono(term, (b-1)//2, 1, H2))
        out.append((j, X, Y, len(A), len(B)))
    return out

def check(n, sigmas, tag):
    h, H2 = n//2, n//4
    viol = 0; tested = 0; jointmax = {}; indiv_cells = {}
    for sigma in sigmas:
        m = sum(1 for s in sigma if s)
        if m == 0: continue
        eU = evec([(c, sigma[c]) for c in range(h) if sigma[c]], h)
        for (j, X, Y, mA, mB) in brackets(sigma, n):
            vX, vY = val(X, H2), val(Y, H2)
            vc = val(eU[j], h)
            if vX is None and vY is None:
                print("JOINT VANISH!!", n, sigma, j); viol += 1; continue
            if vX is None or vY is None:
                fin = vY if vX is None else vX
                # exact claim also here: v(c_j) = 2*fin (single component)
                if vc != 2*fin + (1 if False else 0):
                    if vc != 2*fin: print("SINGLE-COMP DEPTH MISMATCH", n, sigma, j, vX, vY, vc); viol += 1
                # genuine (non-structural) individual vanishing: sum was nonempty
                nz_terms_X = sum(1 for b in range(0, min(j, mB)+1, 2) if j-b <= mA)
                nz_terms_Y = sum(1 for b in range(1, min(j, mB)+1, 2) if j-b <= mA)
                dead = 'X' if vX is None else 'Y'
                nt = nz_terms_X if dead == 'X' else nz_terms_Y
                if nt > 0:
                    indiv_cells[(mA, mB, j)] = indiv_cells.get((mA, mB, j), 0) + 1
                tested += 1
                continue
            pred = 2*min(vX, vY) + (1 if vX == vY else 0)
            if vc != pred:
                print("DEPTH RECURSION VIOLATED", n, sigma, j, "vX,vY,vc,pred=", vX, vY, vc, pred); viol += 1
            tested += 1
            jm = min(vX, vY)
            if jm > jointmax.get(j, -1): jointmax[j] = jm
    print(f"n={n} [{tag}]: tested {tested}, violations {viol}")
    print(f"  max joint depth by j: {dict(sorted(jointmax.items()))}   (child ring height H'={H2})")
    if indiv_cells:
        print(f"  GENUINE individual bracket vanishings (mA,mB,j):")
        for k in sorted(indiv_cells): print("     ", k, indiv_cells[k])

check(8,  itertools.product((0,1,-1), repeat=4),  "full")
check(16, itertools.product((0,1,-1), repeat=8),  "full")
random.seed(586)
sig32 = [tuple(random.choice((0,1,-1)) for _ in range(16)) for _ in range(30000)]
check(32, sig32, "30k random")
