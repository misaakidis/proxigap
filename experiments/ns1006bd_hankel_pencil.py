"""Certificates as eigenstates: the Hankel pencil of a line and its three spectral regimes.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 64.
A set T pierces the line at gamma iff its locator c_T (t+1 coefficients) satisfies  (H_u + gamma H_w) c_T = 0,  H_s the a x (t+1) Hankel window of the syndrome s  (a = N - t).
So gamma is a generalised eigenvalue and the locator an eigenvector of the pencil H_u + gamma H_w.   n = 16, k = 8, N = 8, p = 97.
  P1  t + 1 <= a (unique decoding, t <= 3): point spectrum.  ker(H_gamma) != 0 for at most t+1 values of gamma (random lines); bad gammas are among them.
  P2  t + 1 = a + 1 (t = 4 = N/2): ONE candidate locator L_gamma for every gamma, a rational curve of degree <= a in gamma (the spectral curve);
      bad gamma  <=>  L_gamma splits over mu_n with distinct roots.  On the monomial line (e_0, e_4):  L_gamma = Y^4 - c(gamma), bad iff c in mu_4.
  P3  t + 1 >= 2a (t >= 5): continuous spectrum.  dim ker H_gamma = t+1-a for every gamma, and the constant part ker H_u ^ ker H_w has dimension t+1-2a (the sets that hold the whole line).
      Linear algebra selects nothing; only the splitting condition does.   (At the prize rung t+1-2a ~ N - 3a >> 0: this regime.)"""
import sys, random, itertools
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom, nullspace
n, k, p = 16, 8, 97; N = n - k
def hankel(s, t): a = N - t; return [[s[i + t - j] % p for j in range(t + 1)] for i in range(a)]
def kernel(u, w, g, t): return nullspace([[(x + g * y) % p for x, y in zip(ru, rw)] for ru, rw in zip(hankel(u, t), hankel(w, t))], p)
if __name__ == "__main__":
    rng = random.Random(3)
    lines = [([rng.randrange(p) for _ in range(N)], [rng.randrange(p) for _ in range(N)]) for _ in range(20)]
    for t in range(1, 8):
        a = N - t; D = Dom(n, p, k, a); spec = []; dims = set(); cdim = set(); ok = True
        for u, w in lines:
            ks = {g: len(kernel(u, w, g, t)) for g in range(p)}
            spec.append(sum(1 for g in ks if ks[g] > max(0, t + 1 - a))); dims |= set(ks.values())
            cdim.add(len(nullspace(hankel(u, t) + hankel(w, t), p)))
            gam, idx, ca = D.cert(u, w, detail=True)
            ok &= all(ks[int(g)] > 0 for g in gam)
        regime = "point spectrum" if t + 1 <= a else ("spectral curve" if t + 1 < 2 * a else "continuous")
        print(f"t={t} a={a} [{regime:15s}] generic dim ker H_gamma = {max(0, t + 1 - a)}; dims seen {sorted(dims)}; exceptional gammas per line: max {max(spec)} (bound t+1 = {t + 1} in the point regime);"
              f" dim(ker H_u ^ ker H_w) = {sorted(cdim)} (t+1-2a = {max(0, t + 1 - 2 * a)}); certificates are eigenvectors: {ok}")
    # P2 on the monomial line (e_0, e_4), t = 4
    t = 4; a = 4; D = Dom(n, p, k, a); u = [0] * N; w = [0] * N; u[0] = 1; w[4] = 1
    gam, idx, ca = D.cert(u, w, detail=True); bad = sorted(set(int(g) for g in gam))
    print(f"\nmonomial line (e_0, e_4), t = a = 4: bad gammas {bad};  the single candidate locator for a few gammas (coefficients of Y^0..Y^4 up to scaling, as the pencil orders them):")
    for g in bad[:2] + [1, 2, 3]:
        K = kernel(u, w, g, t); v = K[0]; lead = next(x for x in v if x); v = [x * pow(lead, -1, p) % p for x in v]
        print(f"     gamma={g:3d}: dim ker = {len(K)}, L_gamma ~ {v}   {'<- splits over mu_16: a coset of mu_4' if g in bad else ''}")
    mu4 = sorted({pow(x, 4, p) for x in D.pts}); print(f"     fourth powers of the domain (= mu_4 in F_p): {mu4}")
