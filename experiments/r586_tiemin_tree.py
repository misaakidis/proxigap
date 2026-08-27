# R586: the TIE-CORRECTED MERKLE TREE computes the valuation.
# General law of the quadratic tower: for x = x0 + zeta*x1 (components in the half ring),
#   v(x) = 2*min(v'x0, v'x1) + [v'x0 == v'x1]     (finite case; single-sided: v = 2*v'(other))
# Iterated to the bottom: leaves are the INTEGER coordinates delta_r, leaf value v2(delta_r),
# and the tree pairing at level d splits index r by its d-th bit  =>
#   v(x) = TieMin-tree over (v2(delta_0), ..., v2(delta_{h-1})) in BIT-REVERSED pairing.
# Verify against the R585 mixed-radix formula on random elements, several conductors.
# Also verify the FRI composition: X(t) = F_A(t) * A_B(zeta' t^2), Y(t) = t F_A(t) * B_B(zeta' t^2).
import random
from math import comb

def val585(x, H):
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

INF = float('inf')
def tiemin_tree(x):
    # x: list of integers, length h = 2^d; pairing: split by LOW bit of index (even/odd) recursively
    vals = [ (INF if c == 0 else ((c & -c).bit_length() - 1)) for c in x ]
    while len(vals) > 1:
        nxt = []
        for i in range(len(vals)//2):
            a, b = vals[2*i], vals[2*i+1]   # after each round, order is preserved: see below
            m = min(a, b)
            nxt.append(2*m + (1 if a == b and a is not INF else 0) if m is not INF else INF)
        vals = nxt
    return None if vals[0] is INF else vals[0]

# but the recursion splits x into (even-index coords) and (odd-index coords):
#   x = sum delta_r zeta^r = [sum delta_{2s} zeta'^s] + zeta [sum delta_{2s+1} zeta'^s]
# so the tree at the TOP pairs (evens | odds); recursing, at each level the current vector
# splits again by low bit. Implement by explicit recursion:
def tiemin(x):
    if len(x) == 1:
        return None if x[0] == 0 else (x[0] & -x[0]).bit_length() - 1
    a = tiemin(x[0::2]); b = tiemin(x[1::2])
    if a is None and b is None: return None
    if a is None: return 2*b
    if b is None: return 2*a
    return 2*min(a, b) + (1 if a == b else 0)

random.seed(1)
for H in (2, 4, 8, 16, 32):
    bad = 0
    for _ in range(4000):
        x = [random.choice([0,0,1,-1,2,-2,3,4,-4,6,8,-8,12,16,-16,5,-3])*random.choice([1,1,1,2,4]) for _ in range(H)]
        v1, v2_ = val585(x, H), tiemin(x)
        if v1 != v2_: bad += 1; print("MISMATCH", H, x, v1, v2_)
    print(f"H={H}: tie-min tree vs mixed-radix formula, 4000 random elements, mismatches: {bad}")

# --- FRI composition check ---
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
def ring_add(x, y): return [a+b for a,b in zip(x,y)]
def evec(cells, H):
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s, H))
        coefs = new
    return coefs

random.seed(2)
mism = 0; trials = 0
for n in (16, 32):
    h, H2 = n//2, n//4
    for _ in range(300):
        sigma = [random.choice((0,1,-1)) for _ in range(h)]
        A = [(c//2, sigma[c]) for c in range(0, h, 2) if sigma[c]]
        B = [(c//2, sigma[c]) for c in range(1, h, 2) if sigma[c]]
        if not A or not B: continue
        eA, eB = evec(A, H2), evec(B, H2)
        m, mA, mB = len(A)+len(B), len(A), len(B)
        # A_B(u) = sum_i e_{2i}(B) u^i ; B_B(u) = sum_i e_{2i+1}(B) u^i  (FRI halves of F_B)
        # X(t) = F_A(t)*A_B(zeta' t^2): coeff_j = sum_i e_{j-2i}(A) * e_{2i}(B) * zeta'^i
        for j in range(1, m+1):
            X = [0]*H2; Y = [0]*H2
            for b in range(0, min(j, mB)+1):
                a = j - b
                if a > mA: continue
                term = ring_mul(eA[a], eB[b], H2)
                if b % 2 == 0: X = ring_add(X, mul_mono(term, b//2, 1, H2))
                else:          Y = ring_add(Y, mul_mono(term, (b-1)//2, 1, H2))
            Xf = [0]*H2; Yf = [0]*H2
            for i in range(0, mB//2 + 1):
                if j-2*i >= 0 and j-2*i <= mA and 2*i <= mB:
                    Xf = ring_add(Xf, mul_mono(ring_mul(eA[j-2*i], eB[2*i], H2), i, 1, H2))
                if j-1-2*i >= 0 and j-1-2*i <= mA and 2*i+1 <= mB:
                    Yf = ring_add(Yf, mul_mono(ring_mul(eA[j-1-2*i], eB[2*i+1], H2), i, 1, H2))
            trials += 1
            if X != Xf or Y != Yf: mism += 1; print("FRI-COMP MISMATCH", n, sigma, j)
print(f"FRI composition X=F_A*A_B(z t^2), Y=t F_A*B_B(z t^2): {trials} coefficient checks, mismatches: {mism}")
