# R586: the MERGE frame.
# Ring ZZ[zeta_M] as vectors length H=M/2 with zeta^H = -1.
# Parent config on mu_n  <->  (A, B) pair-free children on mu_{n/2} via cell-parity split.
#   F_U(t) = F_A(t) * F_B(zeta_n t);  c_j = X_j + zeta_n Y_j,
#   X_j = sum_{b even} zeta'^{b/2} e_{j-b}(A) e_b(B),  Y_j = sum_{b odd} zeta'^{(b-1)/2} e_{j-b}(A) e_b(B).
# Census at n = 8, 16 (full): joint bracket vanishing (expect NEVER), individual vanishing,
# joint depth min(v'(X_j), v'(Y_j)), cross-component carry v(c_j) vs min(2v'X, 2v'Y).
import itertools
from math import comb

def mul_mono(x, c, sgn, H):
    out = [0]*H
    for i, xi in enumerate(x):
        if xi:
            p = i + c; s = sgn
            while p >= H:
                p -= H; s = -s
            out[p] += s*xi
    return out

def ring_mul(x, y, H):
    out = [0]*(2*H)
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj: out[i+j] += xi*yj
    for i in range(2*H-1, H-1, -1):
        if out[i]:
            out[i-H] -= out[i]; out[i] = 0
    return out[:H]

def ring_add(x, y):
    return [a+b for a, b in zip(x, y)]

def val(x, H):
    # v_q(x), q = 1 - zeta; R585 formula: min_s (H*v2(b_s) + s), b_s = sum_r C(r,s) x_r (sign irrelevant)
    best = None
    for s in range(H):
        b = 0
        for r in range(s, H):
            if x[r]: b += comb(r, s)*x[r]
        if b:
            v2 = (b & -b).bit_length() - 1
            d = H*v2 + s
            if best is None or d < best: best = d
    return best   # None means x == 0

def evec(cells, H):
    # cells: list of (cell_index c < H, sign s in {+1,-1}); locator coefficients e_0..e_m as ring vecs
    coefs = [[0]*H]; coefs[0][0] = 1
    for (c, s) in cells:
        new = [list(v) for v in coefs] + [[0]*H]
        for j in range(len(coefs), 0, -1):
            new[j] = ring_add(new[j], mul_mono(coefs[j-1], c, s, H))
        coefs = new
    return coefs

def run(n, tag):
    h, H2 = n//2, n//4        # parent ring height h; child ring height h/2
    zp = n//4                 # zeta' = zeta_{n/2}
    joint = 0; indiv = {}; jointdepth_max = {}; carry_max = 0; carry_ex = None
    tot_pairs = 0; bad_rigid = 0
    for sigma in itertools.product((0, 1, -1), repeat=h):
        m = sum(1 for s in sigma if s)
        if m == 0: continue
        A = [(c//2, sigma[c]) for c in range(0, h, 2) if sigma[c]]
        B = [(c//2, sigma[c]) for c in range(1, h, 2) if sigma[c]]
        eA = evec(A, H2); eB = evec(B, H2)
        eU = evec([(c, sigma[c]) for c in range(h) if sigma[c]], h)
        for j in range(1, m+1):
            X = [0]*H2; Y = [0]*H2
            for b in range(0, j+1):
                if b > len(B)-1+1 or b >= len(eB): break
            for b in range(0, min(j, len(eB)-1)+1):
                a = j - b
                if a >= len(eA): continue
                term = ring_mul(eA[a], eB[b], H2)
                if b % 2 == 0:
                    X = ring_add(X, mul_mono(term, (b//2) % (2*H2) if H2 else 0, 1, H2))
                else:
                    Y = ring_add(Y, mul_mono(term, ((b-1)//2) % (2*H2), 1, H2))
            # NOTE zeta'^{p}: zeta' has index... in child ring ZZ[zeta_{n/2}], zeta' IS the generator:
            # mul by zeta'^p = mul_mono(term, p, 1, H2) with wraparound handled inside. p < j <= h fine? p may exceed 2*H2? j<=h=2*H2 -> p<=h/2=H2 ok.
            # verify recombination: c_j[2i] = X[i], c_j[2i+1] = Y[i]
            cj = eU[j]
            ok = all(cj[2*i] == X[i] for i in range(H2)) and all(cj[2*i+1] == Y[i] for i in range(H2))
            if not ok:
                print("MERGE FORMULA MISMATCH", n, sigma, j); return
            vX, vY = val(X, H2), val(Y, H2)
            tot_pairs += 1
            if vX is None and vY is None:
                joint += 1
                print("JOINT VANISH (rigidity fails!)", n, sigma, j)
            elif vX is None or vY is None:
                key = (len(A), len(B), j)
                indiv[key] = indiv.get(key, 0) + 1
            else:
                jm = min(vX, vY)
                if jm > jointdepth_max.get(j, -1): jointdepth_max[j] = jm
                vc = val(cj, h)
                excess = vc - min(2*vX, 2*vY)
                if excess > carry_max:
                    carry_max = excess; carry_ex = (sigma, j, vX, vY, vc)
            if val(cj, h) is None: bad_rigid += 1
    print(f"== n={n} ({tag}) ==")
    print(f"(config,j) pairs checked: {tot_pairs}; joint bracket vanishings: {joint}; e_j(U)=0 events: {bad_rigid}")
    print(f"individual bracket vanishings (mA,mB,j -> count), nonempty-both-children only:")
    both = {k: v for k, v in indiv.items() if k[0] > 0 and k[1] > 0}
    for k in sorted(both): print("   ", k, both[k])
    print(f"  (with an empty child: {sum(v for k,v in indiv.items() if k[0]==0 or k[1]==0)})")
    print(f"max joint depth min(v'X,v'Y) by j: {dict(sorted(jointdepth_max.items()))}")
    print(f"max cross-component carry v(c_j) - min(2v'X,2v'Y): {carry_max}  at {carry_ex}")

run(8, "full 3^4")
run(16, "full 3^8")
