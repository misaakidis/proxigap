"""Shared helpers: the prime-ideal lattice L(p, omega) = {v in Z^K : sum v_i omega^i = 0 mod p}."""
import math
from fpylll import IntegerMatrix, GSO, LLL

R = 52435875175126190479447740508185965837690552500527637822603658699938581184513


def find_omega(p, N):
    """Primitive N-th root of unity mod p (N a power of 2): g^((p-1)/N) for the least g that works."""
    assert (p - 1) % N == 0
    for g in range(2, 10**6):
        w = pow(g, (p - 1) // N, p)
        if pow(w, N // 2, p) == p - 1:
            return g, w
    raise ValueError


def basis(p, w, K):
    rows = [[0] * K for _ in range(K)]
    rows[0][0] = p
    for i in range(1, K):
        rows[i][0] = (-pow(w, i, p)) % p
        rows[i][i] = 1
    return rows


def member(v, p, w):
    return sum(int(c) * pow(w, i, p) for i, c in enumerate(v)) % p == 0


def gh_sq(K, p):
    """Gaussian heuristic for lambda_1^2 of a rank-K lattice of determinant p."""
    lv = math.lgamma(K / 2 + 1) / K - 0.5 * math.log(math.pi)  # log(V_K^{-1/K})
    return math.exp(2 * (lv + math.log(p) / K))


def shift(v):
    """Multiplication by zeta: negacyclic shift."""
    return [-v[-1]] + list(v[:-1])


def describe(v):
    v = [int(x) for x in v]
    n2 = sum(x * x for x in v)
    wt = sum(1 for x in v if x)
    mx = max(abs(x) for x in v)
    return dict(norm2=n2, weight=wt, maxabs=mx, ternary=(mx <= 1 and wt > 0))


def log_volume_ball(k, R2):
    """log of volume of the k-ball of radius sqrt(R2)."""
    return (k / 2) * math.log(math.pi) - math.lgamma(k / 2 + 1) + (k / 2) * math.log(R2)


def enum_cost_gh(r_sq, R2):
    """Gaussian-heuristic node count of full (unpruned) enumeration at radius^2 R2.
    r_sq = list of ||b_i*||^2. Returns (total_nodes, per-level list) as log2; counts nodes at level k
    (k bottom coordinates fixed) = V_k(R)/prod_{i>n-k} ||b_i*||, halved for the +-v symmetry."""
    n = len(r_sq)
    tot = 0.0
    levels = []
    lsum = 0.0
    for k in range(1, n + 1):
        lsum += 0.5 * math.log(r_sq[n - k])
        lg = log_volume_ball(k, R2) - lsum
        levels.append(lg / math.log(2) - 1)
        tot += math.exp(lg) / 2
    return math.log2(tot), levels
