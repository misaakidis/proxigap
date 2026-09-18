"""Hilbert or Sierpinski?  Does the window map  T -> (e_j(T), e_{j+1}(T)) in F_p^2  fill the plane uniformly (each condition costs a full log p),
or does it concentrate?   Exhaustive over t-subsets of mu_n in F_p, split into pair-free sets and sets with antipodal pairs.
Reported: chi^2 per degree of freedom against the uniform law on F_p^2 (1.0 = uniform), the emptiest/fullest cell, and the cell (0,0)."""
import itertools, sys
def run(n, p, t, j):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]; h = n // 2
    cells = {True: [0] * (p * p), False: [0] * (p * p)}
    for T in itertools.combinations(range(n), t):
        e = [1] + [0] * t
        for i in T:
            x = X[i]
            for k in range(t, 0, -1): e[k] = (e[k] + x * e[k - 1]) % p
        pf = not any((a + h) % n in T for a in T)
        cells[pf][e[j] * p + e[j + 1]] += 1
    for pf, name in ((True, "pair-free "), (False, "with pairs")):
        c = cells[pf]; N = sum(c); mu = N / (p * p)
        chi = sum((v - mu) ** 2 for v in c) / mu / (p * p - 1)
        print(f"n={n} p={p} t={t} window ({j},{j+1}) {name}: {N:7d} sets, {mu:6.1f}/cell, chi2/dof = {chi:6.2f}, min {min(c)}, max {max(c)}, cell(0,0) = {c[0]}")
if __name__ == "__main__":
    for (n, p, t, j) in ((32, 97, 6, 1), (32, 97, 6, 2), (32, 97, 7, 3), (32, 193, 7, 2)): run(n, p, t, j)
