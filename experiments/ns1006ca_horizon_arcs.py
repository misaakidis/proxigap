r"""Working in the horizon (characteristic 2, the first digit): the arc, in closed form.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 109.
For the arc V = {0, 1, ..., n-1} (n consecutive vertices) the records are Gaussian binomials, e_j(q^V) = q^{C(j,2)} [n choose j]_q, so with g(d) = 2^{v_2(d)} = ord_{q=1}(1 - q^d):
      depth of e_j  =  sum_{i<j} [ g(n-i) - g(i+1) ]              (exact; also in characteristic 0 for n <= h, since v(1 - zeta^d) = g(d))
      D(arc) = (n-1) G(n) - 2 B(n),     Omega(arc) = B(n) = sum_{m<n} G(m),     G(n) = sum_{d<=n} g(d)   (G(2m) = 2G(m) + m,  G(2m+1) = 2G(m) + m + 1)
so (TD) for arcs is the elementary inequality   (n-1) G(n) <= 3 sum_{m<n} G(m).
  A1  the depth formula against exact valuations in Z[zeta_64]          A2  the inequality for n <= 2^16, equality cases, and the ratio D/Omega"""
import sys, math
sys.path.insert(0, 'experiments')
from ns1006g_two_metrics import val
from ns1006ar_parity_grading import mul, mono
def g(d): return d & -d
if __name__ == "__main__":
    n0 = 64; h = 32; ok = True
    for n in range(2, h + 1):
        E = [[1] + [0] * (h - 1)] + [[0] * h for _ in range(n)]
        for i in range(n):
            x = mono(h, i)
            for j in range(i + 1, 0, -1): E[j] = [a + b for a, b in zip(E[j], mul(h, E[j - 1], x))]
        for j in range(1, n):
            ok &= val(n0, E[j]) == sum(g(n - i) - g(i + 1) for i in range(j))
    print(f"A1  PASS {ok}: v(e_j(arc of n vertices)) = sum_(i<j) [g(n-i) - g(i+1)], all 2 <= n <= 32, 0 < j < n, in Z[zeta_64]")
    G = [0]; B = [0, 0]; eq = []; worst = (0, None)
    for m in range(1, 2 ** 16 + 1): G.append(G[-1] + g(m))
    S = 0; bad = 0
    for n in range(2, 2 ** 16 + 1):
        S += G[n - 1]; lhs = (n - 1) * G[n]; rhs = 3 * S
        bad += lhs > rhs
        if lhs == rhs: eq.append(n)
        r = (lhs - 2 * S) / S
        if n in (8, 16, 32, 64, 1024, 65536): print(f"     n = {n}: D/Omega = {r:.4f}")
    print(f"A2  (n-1) G(n) <= 3 sum_(m<n) G(m): violations for 2 <= n <= 2^16: {bad};  equality at n = {eq}")
