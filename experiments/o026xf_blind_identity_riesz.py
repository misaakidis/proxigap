"""o026xf: what would prove that nothing additive follows from the unit identity, and what an accident entails
(notes/CONDITIONAL_THEOREM_20261022.md 9.25).

Setting: h window frequencies W, d columns v_e in F_p^h, direction function F(xi) = prod_e eps(<xi, v_e>) with eps(u) = 1 + 2 cos(2 pi u/p),
count NN = #{t in {0,+-1}^d : sum_e t_e v_e = 0} (t = 0 included).  The orbit configuration is v_e = (a^(ke))_(k in W).

Claims.
  1. [P] Matroid blindness.  The identity prod over a punctured line of F = 3^((p-1)|Z|) (and the even number of negative terms) holds for
     every configuration of columns, not only the orbit: checked on 30 random configurations (d = 8, h = 2, p = 97) whose counts range over
     the values printed.  Two configurations with identical multiplicative data and different counts: h = 1, d = 2, columns (1, lambda) at
     p = 97 have Z empty on every line and line product 1 for every lambda, with count 3 for lambda = 1 and count 1 for lambda = 2; and
     h = 2, three columns in general position with v_3 = v_1 + v_2 (uniform matroid) have count 3 against 1 for generic columns.  So no
     function of the unit structure is the count: an additive consequence of the identity does not exist.
  2. [P] Riesz product and the digit system.  F_N(xi) = F_d(xi) F_d(A xi) with A = diag(a^k)_(k in W), F_d the level-d direction function on
     the nodes b^k = a^(2k) and exponents e' < d/2; iterated, F_N(xi) = prod_(i<d) eps(<A^i xi, 1>): the Fourier transform of the Minkowski sum
     S_N = sum_(i<d) A^i {0, +-1_vec}, a digit expansion in base A with digit set {0, +-1_vec}; NN = #{(t_0, t_1) : V_d t_0 + A V_d t_1 = 0}.
     Checked for all xi and all t at p = 97, 113 (W = {1, 3}, N = 16).
  3. [P] Means.  The mean of F over all xi in F_p^h is exactly NN; the mean of every subproduct over at most h columns is exactly 1 (h-wise
     independence of the Vandermonde columns); the mean over h + 1 columns is 1 + (number of nonzero ternary relations among them).  An
     accident adds exactly 1 to the mean of F, and its Galois-unit orbit adds the orbit quantum.  Checked at p = 97, W = {1, 3}.
  4. [P] Sign law.  sign F(xi) = (-1)^#{e : the first ternary digit of <xi, v_e>/p mod 1 is 1}, and |eps(x)| = |sin 3 pi x / sin pi x|: the
     direction function is a ternary-digit automaton along the x3 orbit.  Checked for all xi at p = 97, W = {1, 3}.
  5. [T] Occupancy.  The 3^8 points V t at p = 97 (W = {1, 3}) occupy p^2 cells with the multiplicity histogram printed against Poisson
     (mean 3^8/p^2 = 0.697); the cell at 0 holds NN; collisions elsewhere are the pair statistics (alphabet {0, +-1, +-2}).

Runtime: about 20 s.
"""
import itertools, math, random
import numpy as np

N, d = 16, 8
rng = random.Random(1)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def root_of_unity(p, n):
    for g in range(2, p):
        x = pow(g, (p - 1) // n, p)
        if pow(x, n // 2, p) != 1:
            return x

def eps(u, p):
    return 1 + 2 * np.cos(2 * np.pi * u / p)

def direction_function(cols, p, xi):
    """cols: list of d vectors in F_p^h; xi: vector in F_p^h."""
    u = np.array([sum(x * v for x, v in zip(xi, c)) % p for c in cols], dtype=np.int64)
    return float(np.prod(eps(u, p))), int(np.sum(u == 0))

def count(cols, p):
    dd = len(cols); hh = len(cols[0])
    M = np.array(cols, dtype=np.int64).T                                            # h x d
    T = np.array(list(itertools.product((-1, 0, 1), repeat=dd)), dtype=np.int64)
    return int(np.sum(np.all((T @ M.T) % p == 0, axis=1)))

def lines(p, h):
    if h == 1:
        return [(1,)]
    assert h == 2
    return [(1, c) for c in range(p)] + [(0, 1)]

def line_identity(cols, p, h):
    for xi in lines(p, h):
        logsum, negs, Zs = 0.0, 0, set()
        for c in range(1, p):
            F, Z = direction_function(cols, p, tuple(c * x % p for x in xi))
            logsum += math.log(abs(F)); negs += F < 0; Zs.add(Z)
        assert len(Zs) == 1
        Z = Zs.pop()
        assert abs(logsum - (p - 1) * Z * math.log(3)) < 1e-6 and negs % 2 == 0, (xi, Z, logsum, negs)

# ----------------------------------------------------------------------------------------------------------------------- claim 1
p = 97
counts_seen = set()
for trial in range(30):
    cols = [tuple(rng.randrange(p) for _ in range(2)) for _ in range(d)]
    line_identity(cols, p, 2)
    counts_seen.add(count(cols, p))
print("claim 1: line identity holds for 30 random 2 x 8 configurations at p = 97; their counts:", sorted(counts_seen))
for lam, expected in ((1, 3), (2, 1)):
    cols = [(1,), (lam,)]
    line_identity(cols, p, 1)
    assert count(cols, p) == expected
cols_rel = [(1, 0), (0, 1), (1, 1)]
cols_gen = [(1, 0), (0, 1), (2, 5)]
line_identity(cols_rel, p, 2); line_identity(cols_gen, p, 2)
assert count(cols_rel, p) == 3 and count(cols_gen, p) == 1
print("         columns (1, lambda): count 3 at lambda = 1, 1 at lambda = 2, same line products; v_3 = v_1 + v_2: count 3 vs 1, same matroid")

# ----------------------------------------------------------------------------------------------------------------------- claim 2
W = (1, 3)
T8 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
T4 = np.array(list(itertools.product((-1, 0, 1), repeat=d // 2)), dtype=np.int64)
for p in (97, 113):
    a = root_of_unity(p, N); b = a * a % p
    cols_N = [tuple(pow(a, k * e, p) for k in W) for e in range(d)]
    cols_d = [tuple(pow(b, k * e, p) for k in W) for e in range(d // 2)]
    A = [pow(a, k, p) for k in W]
    for xi in itertools.product(range(p), repeat=2):
        FN, _ = direction_function(cols_N, p, xi)
        Fd1, _ = direction_function(cols_d, p, xi)
        Fd2, _ = direction_function(cols_d, p, tuple(x * ak % p for x, ak in zip(xi, A)))
        assert abs(FN - Fd1 * Fd2) < 1e-6 * max(1, abs(FN))
        # Riesz product along the A-orbit: prod_i eps(<A^i xi, 1>)
        prodR, eta = 1.0, list(xi)
        for i in range(d):
            prodR *= float(eps(sum(eta) % p, p))
            eta = [x * ak % p for x, ak in zip(eta, A)]
        assert abs(FN - prodR) < 1e-6 * max(1, abs(FN))
    Vd = np.array(cols_d, dtype=np.int64).T                                          # 2 x 4
    S0 = (T4 @ Vd.T) % p                                                             # V_d t_0
    S1 = (T4 @ Vd.T * np.array(A)) % p                                               # A V_d t_1
    keys1 = {}
    for row in map(tuple, S1.tolist()):
        keys1[row] = keys1.get(row, 0) + 1
    collisions = sum(keys1.get(tuple(((-row) % p).tolist()), 0) for row in S0)
    NN = count(cols_N, p)
    assert collisions == NN, (p, collisions, NN)
    print("claim 2: p = %d: F_N = F_d(xi) F_d(A xi) = Riesz product along the A-orbit for all %d directions; digit-system collisions = count = %d" % (p, p * p, NN))

# ----------------------------------------------------------------------------------------------------------------------- claims 3-5
p = 97
a = root_of_unity(p, N)
cols_N = [tuple(pow(a, k * e, p) for k in W) for e in range(d)]
XI = np.array(list(itertools.product(range(p), repeat=2)), dtype=np.int64)
U = (XI @ np.array(cols_N, dtype=np.int64).T) % p                                   # p^2 x d
E = eps(U, p)
F = np.prod(E, axis=1)
NN = count(cols_N, p)
assert abs(F.mean() - NN) < 1e-6
for S in itertools.combinations(range(d), 2):
    assert abs(np.prod(E[:, S], axis=1).mean() - 1) < 1e-9
for e in range(d):
    assert abs(E[:, e].mean() - 1) < 1e-9
triple_excess = []
for S in itertools.combinations(range(d), 3):
    m = np.prod(E[:, S], axis=1).mean()
    rel = count([cols_N[e] for e in S], p) - 1
    assert abs(m - 1 - rel) < 1e-8, (S, m, rel)
    triple_excess.append(rel)
print("claim 3: mean F = count = %d; every 1- and 2-column mean = 1 exactly; 3-column means = 1 + relations (%d of %d triples carry a relation)"
      % (NN, sum(1 for r in triple_excess if r), len(triple_excess)))
# sign law
frac = U / p
first_digit_one = (frac > 1 / 3) & (frac < 2 / 3)
sign_pred = np.where(first_digit_one.sum(axis=1) % 2 == 1, -1.0, 1.0)
nz = np.abs(F) > 1e-12
assert np.array_equal(np.sign(F[nz]), sign_pred[nz])
x = np.linspace(0.013, 0.49, 50)
assert np.allclose(np.abs(1 + 2 * np.cos(2 * np.pi * x)), np.abs(np.sin(3 * np.pi * x) / np.sin(np.pi * x)))
print("claim 4: sign F = parity of the number of first ternary digits equal to 1; |eps(x)| = |sin 3 pi x / sin pi x|")
# occupancy
pts = (T8 @ np.array(cols_N, dtype=np.int64)) % p
cells = {}
for row in map(tuple, pts.tolist()):
    cells[row] = cells.get(row, 0) + 1
hist = {}
for m in cells.values():
    hist[m] = hist.get(m, 0) + 1
hist[0] = p * p - len(cells)
lam = 3 ** d / p ** 2
pois = {m: p * p * math.exp(-lam) * lam ** m / math.factorial(m) for m in range(0, 6)}
print("claim 5: occupancy of the %d points in %d cells: observed %s; Poisson(%.3f): %s; cell 0 holds %d"
      % (3 ** d, p * p, dict(sorted(hist.items())), lam, {m: round(v) for m, v in pois.items()}, cells[(0, 0)]))
assert cells[(0, 0)] == NN
print("o026xf: all claims hold")
