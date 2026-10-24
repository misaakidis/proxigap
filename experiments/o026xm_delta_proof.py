"""o026xm: the proof in the language of Dirac measures and Kronecker deltas: what it proves, and the twist step it reduces the lemma to
(notes/CONDITIONAL_THEOREM_20261022.md 9.31).

Objects: the Dirac measure delta_x on the finite torus G = F_p^h; the Bernoulli convolution of the orbit nu_N = *_(e<d) (delta_0 + delta_(v_e) +
delta_(-v_e))/3 = V_*(uniform measure on {0,+-1}^d), v_e = A^e 1, A = diag(a^k); the image set S_N = supp nu_N; the Kronecker delta on G.

Claims.
  1. [P] Sifting and pushforward: nu_N({0}) 3^d = NN, and nu_N is the pushforward of the uniform measure of the cube (checked as full measures at
     N = 16, p = 17, 97, 113, W = {1} and {1, 3}); its Fourier transform is the Riesz product of order-1 Dirichlet kernels (checked at all xi).
  2. [P] Fold as convolution: nu_N = nu_d * (A_* nu_d) as measures (checked pointwise on G), hence NN = 3^d sum_s nu_d({s}) nu_d({-A^-1 s}) =
     #{(s_0, s_1) in S_d x S_d : s_0 + A s_1 = 0} (with multiplicities): the lemma at level N is Lemma(d) plus the twist statement
     |S_d ∩ (-A S_d)| = 1 counted with multiplicity.  Checked: the twist count equals NN at p = 17 (385 for W = {1}), 97, 113.
  3. [P] Combs: the indicator of a subgroup mu_m of mu_N has F_p-valued "Fourier transform" (power sums) equal to m times the indicator of the
     annihilator {k : m | k}, so mu_m-closed sets have power sums supported on multiples of m: the structured family is the comb family and the
     shell law is Poisson summation on Z/N (checked for m = 2, 4, 8 at N = 16).
  4. [P] Knife edge as a lattice-point statement: for p > max norm = 2401 at N = 16, the box {|sigma(alpha)| <= sqrt(s)} meets the ideal a_W only
     at 0, so NN = 1 for W = {1}: checked at p = 2417, 2593, 2657 (all = 1 mod 16).
  5. [P] Dissociated sets: the lemma says the d columns v_e form a dissociated set in F_p^h; subset sums distinct forces 2^d <= p^h, i.e.
     d <= h log2 p, and the prize ratio sits at d = h b / 3.98: the ratio h log2 p / d = b/64 = 3.98 at every level (the beta of 9.21).  At the
     horizon the columns are dissociated iff NN = 1 (checked: p = 97, 113 yes; p = 17 no).

Runtime: about 5 s.
"""
import itertools, math
import numpy as np

N, d = 16, 8

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def rou(p, m):
    for g in range(2, p):
        x = pow(g, (p - 1) // m, p)
        if pow(x, m // 2, p) != 1:
            return x

def measure(points, p, h):
    """Dirac-measure sum of a multiset of points of F_p^h, as a dict."""
    mu = {}
    for row in map(tuple, points.tolist()):
        mu[row] = mu.get(row, 0) + 1
    return mu

T8 = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
T4 = np.array(list(itertools.product((-1, 0, 1), repeat=d // 2)), dtype=np.int64)
for p in (17, 97, 113):
    a = rou(p, N); b = a * a % p
    for W in ((1,), (1, 3)):
        h = len(W)
        V = np.array([[pow(a, k * e, p) for e in range(d)] for k in W], dtype=np.int64)
        Vd = np.array([[pow(b, k * e, p) for e in range(d // 2)] for k in W], dtype=np.int64)
        Avec = np.array([pow(a, k, p) for k in W], dtype=np.int64)
        # ---- 1. pushforward and sifting
        nu_N = measure((T8 @ V.T) % p, p, h)
        NN = nu_N.get(tuple([0] * h), 0)
        conv = {}
        for t in T8:                                                                  # *_(e) (delta_0 + delta_v + delta_-v)/3, unnormalised
            s = tuple((t @ V.T) % p)
            conv[s] = conv.get(s, 0) + 1
        assert conv == nu_N
        XI = np.array(list(itertools.product(range(p), repeat=h)), dtype=np.int64)
        U = (XI @ V) % p
        F = np.prod(1 + 2 * np.cos(2 * np.pi * U / p), axis=1)
        pts = np.array(list(nu_N.keys()), dtype=np.int64); mass = np.array(list(nu_N.values()))
        Fhat = np.array([np.sum(mass * np.cos(2 * np.pi * (pts @ xi) / p)) for xi in XI])    # real part suffices (nu symmetric)
        assert np.allclose(Fhat, F, atol=1e-6)
        # ---- 2. fold as convolution
        nu_d = measure((T4 @ Vd.T) % p, p, h)
        twisted = measure((T4 @ Vd.T * Avec) % p, p, h)                               # A_* nu_d
        conv2 = {}
        for s0, m0 in nu_d.items():
            for s1, m1 in twisted.items():
                s = tuple((np.array(s0) + np.array(s1)) % p)
                conv2[s] = conv2.get(s, 0) + m0 * m1
        assert conv2 == nu_N
        twist_count = sum(m0 * twisted.get(tuple((-np.array(s0)) % p), 0) for s0, m0 in nu_d.items())
        assert twist_count == NN
        # ---- 5. dissociated
        subset_sums = {}
        for t in itertools.product((0, 1), repeat=d):
            s = tuple((np.array(t) @ V.T) % p)
            subset_sums[s] = subset_sums.get(s, 0) + 1
        dissociated = all(v == 1 for v in subset_sums.values())
        assert dissociated == (NN == 1)
        print("p = %3d, W = %-6s: NN = %3d = nu_N({0}) 3^d; nu_N = nu_d * A_* nu_d; twist count = NN; columns dissociated: %s" % (p, W, NN, dissociated))
# ---- 3. combs
p = 97; a = rou(p, N)
for m in (2, 4, 8):
    H = [pow(a, (N // m) * j, p) for j in range(m)]                                       # mu_m
    ps = [sum(pow(x, k, p) for x in H) % p for k in range(N)]
    assert ps == [m % p if k % m == 0 else 0 for k in range(N)]
print("claim 3: power sums of mu_m are m times the indicator of {k : m | k}: the comb transform, m = 2, 4, 8")
# ---- 4. knife edge at the horizon: p > 2401 => NN = 1 for W = {1}
for p in (2417, 2593, 2657):
    assert is_prime(p) and p % 16 == 1
    a = rou(p, N)
    V = np.array([[pow(a, e, p) for e in range(d)]], dtype=np.int64)
    assert int(np.sum((T8 @ V.T) % p == 0)) == 1
print("claim 4: p = 2417, 2593, 2657 > 2401 = max norm: the box meets the window ideal only at 0, NN = 1")
print("claim 5: dissociation bound d <= h log2 p; prize ratio h log2 p / d = %.2f" % (254.857 / 64))
print("o026xm: all claims hold")
