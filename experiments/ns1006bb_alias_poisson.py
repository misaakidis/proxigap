"""The prime as a deformation parameter: certificates of a random line = exact part (p-independent, zero for a random line) + aliases, and the aliases are Poisson.
Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 62.    n = 16, k = 8, N = 8.
For a fixed T the map (u, w) -> (L_T u, L_T w) in (F_p^a)^2 is onto, and T pierces the line (with the line not inside W_T) iff  L_T w != 0 and L_T u in F_p * L_T w.  Hence EXACTLY
      P(T pierces a uniform line) = (p^a - 1) / p^(2a-1)            and     E #piercing sets = C(n,t) (p^a - 1) / p^(2a-1)  =  C(n,t) p^(1-a) (1 - p^(-a)).
  Q1  the mean over 4000 random lines against this formula (and against the (p-1)/(p^a-1) of section 10, which is off by the factor 1 - 1/p)
  Q2  variance / mean, and the histogram against Poisson, in the sparse regime
  Q3  the excess variance is the geometric series over the rungs below: a smaller set R (|R| = t-j) that pierces at rung a+j (rate ~ p^(1-a-j)) drags all its C(n-t+j, j) supersets
      with the SAME gamma: aliases are compound Poisson in #T and plain Poisson in the number of bad gamma.   Model: var/mean(#T) = 1 + sum_j lam_j m_j (m_j - 1) / lam."""
import sys, math, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k = 16, 8; N = n - k
if __name__ == "__main__":
    rng = random.Random(9); L = 4000
    for p, a in ((97, 3), (193, 3), (97, 2), (193, 2), (449, 2)):
        D = Dom(n, p, k, a); t = D.t; cnt = []; gam = []
        for _ in range(L):
            u = [rng.randrange(p) for _ in range(N)]; w = [rng.randrange(p) for _ in range(N)]
            G, c, _ = D.cert(u, w); cnt.append(c); gam.append(G)
        cnt = np.array(cnt); gam = np.array(gam); lam = math.comb(n, t) * (p ** a - 1) / p ** (2 * a - 1); old = math.comb(n, t) * (p - 1) / (p ** a - 1)
        se = cnt.std() / math.sqrt(L)
        print(f"p={p} a={a} t={t}:  mean #T = {cnt.mean():.4f} +- {se:.4f}   exact formula {lam:.4f}   (section 10: {old:.4f})   variance/mean = {cnt.var() / cnt.mean():.3f}")
        model = 1 + sum(math.comb(n, t - j) * (p ** (a + j) - 1) / p ** (2 * (a + j) - 1) * math.comb(n - t + j, j) * (math.comb(n - t + j, j) - 1) for j in range(1, t)) / lam
        print(f"      cluster model for variance/mean(#T): {model:.3f};   bad gamma: mean {gam.mean():.4f}, variance/mean {gam.var() / gam.mean():.3f}")
        if lam < 3:
            hist = collections.Counter(cnt.tolist())
            print("      count: observed / Poisson   " + "   ".join(f"{j}: {hist.get(j, 0)} / {L * math.exp(-lam) * lam ** j / math.factorial(j):.1f}" for j in range(0, 6)))
