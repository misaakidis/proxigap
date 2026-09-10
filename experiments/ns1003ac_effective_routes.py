#!/usr/bin/env python3
"""
NS1003 section 60 -- the effective routes to (C_p), mapped; and a correction to the
Coleman reading of section 54.

Validation only.  Part A checks, exhaustively at small (h, p), the two effective routes
of the note: (1) the INJECTIVE-SUBFAMILY route -- the certificate map v -> sum v_i g^i is
injective on all ternary vectors supported on an index set I iff the sublattice
L_I = P cap Z^I has no nonzero point in [-2,2]^I, which is implied by lambda_1(L_I) > 2 sqrt|I|
-- and (2) the DOUBLE-DIVISIBILITY term B = #(box cap P_a P_a'), which is what separates the
per-prime count from the norm-form count (section 59).  Part B checks the exact polynomial
identity E_T(-Y^2) = E_T~(Y) E_T~(-Y) and shows that E_T~(-Y) is NOT the Galois conjugate of
E_T~(Y) whenever T~ has an even element: the norm in section 54's identity is taken in the
EVALUATION variable Y, not in the tower parameter zeta - 1.  Part C is the prize arithmetic.
"""
import itertools, math
from math import log2, lgamma, pi, sqrt, comb

# ------------------------------------------------------------------ small parameters
def roots_of_order(p, h):
    return [x for x in range(1, p) if pow(x, h, p) == p-1 and pow(x, 2*h, p) == 1]

def lattice_min_and_box(p, ys, box=2, search=None):
    """Exact lambda_1^2 of L = {u : sum u_i ys_i = 0 mod p} restricted to a brute-force window,
    and whether L has a nonzero point in [-box, box]^d.  d is small here."""
    d = len(ys); best = None; inbox = False
    W = search if search is not None else box
    for u in itertools.product(range(-W, W+1), repeat=d):
        if not any(u): continue
        if sum(c*y for c, y in zip(u, ys)) % p == 0:
            e = sum(c*c for c in u)
            if best is None or e < best: best = e
            if max(abs(c) for c in u) <= box: inbox = True
    return best, inbox

def GH(d, logdet): return sqrt(d/(2*pi*math.e)) * 2**(logdet/d)

def part_A():
    print("A. small-parameter validation of the two effective routes")
    for h, p in ((4, 17), (4, 41), (4, 73), (8, 17), (8, 97), (8, 113)):
        roots = roots_of_order(p, h); g = roots[0]
        ys_all = [pow(g, i, p) for i in range(h)]
        # (1) injective-subfamily route on every index set I of size d = h-1 and h-2
        for d in (h-1, h-2):
            if d < 2: continue
            certified = tried = injective = 0
            for I in itertools.combinations(range(h), d):
                ys = [ys_all[i] for i in I]
                lam2, inbox = lattice_min_and_box(p, ys, box=2, search=3)
                # injectivity of ternary vectors on I  <=>  no nonzero [-2,2]-point in L_I
                # (verify directly on ternary pairs for the first few I)
                if tried < 3:
                    seen = {}; inj = True
                    for v in itertools.product((-1, 0, 1), repeat=d):
                        s = sum(c*y for c, y in zip(v, ys)) % p
                        if s in seen: inj = False; break
                        seen[s] = v
                    assert inj == (not inbox), "injectivity must equal box-emptiness of L_I"
                    tried += 1
                if not inbox: injective += 1
                if lam2 is not None and lam2 > 4*d: certified += 1          # lambda_1 > 2 sqrt d
                if lam2 is not None and lam2 > 4*d: assert not inbox      # the certificate is sound
            tot = comb(h, d)
            print(f"  (h,p)=({h},{p}) d={d}: injective on {injective}/{tot} index sets; "
                  f"lambda_1-certified {certified}/{tot}; GH lambda_1 = {GH(d, log2(p)):.2f} vs 2 sqrt d = {2*sqrt(d):.2f}")
        # (2) the B-term: box points in P_a P_a' for the first two primes
        g2 = roots[1]
        B = sum(1 for v in itertools.product(range(-2, 3), repeat=h) if any(v)
                and sum(c*pow(g, i, p) for i, c in enumerate(v)) % p == 0
                and sum(c*pow(g2, i, p) for i, c in enumerate(v)) % p == 0)
        thresh = p**(4/h)
        print(f"  (h,p)=({h},{p}): B(P_1 P_2) = {B}; energy floor for double divisibility p^(4/h) = {thresh:.1f}"
              f"{' > 4h => B must be 0' if thresh > 4*h else ''}")
        if thresh > 4*h: assert B == 0

# ------------------------------------------------------------------ exact polynomial identity
def part_B():
    print("\nB. the norm in section 54's identity is in the evaluation variable")
    n = 8; N = 2*n                      # zeta_16 in Z[x]/(x^8+1); coefficients as length-8 int vectors
    L = N//2
    def zmul(a, b):
        r = [0]*L
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i+j
                        if k < L: r[k] += x*y
                        else: r[k-L] -= x*y
        return r
    def zpow_root(t):                  # zeta_16^t as a vector
        v = [0]*L; t %= N
        if t < L: v[t] = 1
        else: v[t-L] = -1
        return v
    def pmul(A, B):                    # polynomials in Y with coefficients in Z[zeta_16]
        R = [[0]*L for _ in range(len(A)+len(B)-1)]
        for i, a in enumerate(A):
            for j, b in enumerate(B):
                m = zmul(a, b)
                R[i+j] = [x+y for x, y in zip(R[i+j], m)]
        return R
    def E(T, scale=1, sign=1):         # prod (1 + sign * zeta_16^{scale t} Y)
        P = [[1]+[0]*(L-1)]
        for t in T:
            fac = [[1]+[0]*(L-1), [sign*c for c in zpow_root(scale*t)]]
            P = pmul(P, fac)
        return P
    def galois(P, b):                  # sigma_b on coefficients: zeta -> zeta^b
        Q = []
        for coef in P:
            w = [0]*L
            for i, c in enumerate(coef):
                if c:
                    v = zpow_root(b*i); w = [x + c*y for x, y in zip(w, v)]
            Q.append(w)
        return Q
    ok_identity = 0; conj_differs = 0
    for T in ([0, 1, 2, 5], [1, 3, 5], [0, 2, 4, 7], [1, 2, 3]):
        ET = E(T, scale=2)                        # conductor 8 record, zeta_8 = zeta_16^2, variable X
        lhs = [c for c in ET]                     # E_T(X); substitute X = -Y^2 below
        lhsY = []
        for j, c in enumerate(lhs):               # X^j -> (-1)^j Y^{2j}
            lhsY += [[0]*L] if j else []
            lhsY.append([(-1)**j * x for x in c]) if j == 0 else None
        # rebuild cleanly:
        lhsY = [[0]*L for _ in range(2*len(lhs)-1)]
        for j, c in enumerate(lhs): lhsY[2*j] = [(-1)**j * x for x in c]
        rhs = pmul(E(T, 1, 1), E(T, 1, -1))        # E_T~(Y) E_T~(-Y) at conductor 16
        assert lhsY == rhs; ok_identity += 1
        conj = galois(E(T, 1, 1), 9)              # sigma_9: zeta_16 -> zeta_16^9 = -zeta_16
        if conj != E(T, 1, -1): conj_differs += 1
        else: assert all(t % 2 for t in T), "conjugate equals E(-Y) only when all elements are odd"
    print(f"  identity E_T(-Y^2) = E_T~(Y)E_T~(-Y) holds on {ok_identity}/4 sets;"
          f" Galois conjugate sigma(E_T~(Y)) differs from E_T~(-Y) on {conj_differs}/4 (exactly those with an even element)")
    assert ok_identity == 4 and conj_differs == 3

# ------------------------------------------------------------------ prize arithmetic
def part_C():
    print("\nC. prize arithmetic")
    r = 52435875175126190479447740508185965837690552500527637822603658699938581184513
    lg = log2(r); need = 126.857
    def logV(d, R): return (d/2)*log2(pi) - lgamma(d/2+1)/math.log(2) + d*log2(R)
    # injective-subfamily route
    w0 = min(w for w in range(60, 128) if log2((3**w-1)/2) >= need)          # parity-restricted, no sign tax
    w1 = min(w for w in range(60, 128) if log2((3**w-1)/2) - 8 >= need)      # with the 2n/a = 2^8 sign tax
    for w, lab in ((w0, "no sign tax"), (w1, "with the 2^8 sign tax of s46(c)")):
        R = 2*sqrt(w); gh = GH(w, lg)
        print(f"  w = {w} ({lab}): box radius {R:.2f}, GH lambda_1(L_I) = {gh:.2f}, ratio {gh/R:.3f},"
              f" expected points in the certifying ball 2^{logV(w,R)-lg:.1f}")
    assert w0 == 81 and w1 == 86
    assert GH(81, lg) > 2*sqrt(81) and GH(86, lg) < 2*sqrt(86)
    # weight-restricted family on all 128 coordinates: the sqrt(p) threshold
    t = min(t for t in range(1, 128) if log2(sum(comb(128, j)*2**j for j in range(t+1))) >= need)
    print(f"  weight <= {t} on 128 coordinates: |F| >= 2^{need}, difference radius {2*sqrt(t):.2f}"
          f" vs GH lambda_1(P) = {GH(128, lg):.2f}  (ratio {GH(128, lg)/(2*sqrt(t)):.3f})")
    # B-term
    print(f"  B-term: GH lambda_1(P_a P_a') = {GH(128, 2*lg):.1f} vs box radius {2*sqrt(128):.1f};"
          f" expected box points 2^{128*log2(5)-2*lg:.1f}, expected ball points 2^{logV(128, 2*sqrt(128))-2*lg:.1f}")
    assert GH(128, 2*lg) > 2*sqrt(128)

if __name__ == "__main__":
    part_A(); part_B(); part_C(); print("\nPASS")
