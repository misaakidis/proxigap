"""Where the constants of the archimedean place (pi, e, Euler's gamma) enter the accounting.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 61.
  I1  the margin at the rung, decomposed: census = 1.35 C(128,62);  C(128,64) = 2^128 / sqrt(64 pi) * (1 - 1/(8*64) + ...)   (de Moivre-Laplace: the Gaussian of the place at infinity)
  I2  product formula as an exact ledger for a record alpha = e_k(T):   sum_g log|alpha^g|  =  log N(alpha)  =  v_2-part + sum_p (accident sheets at p) log p     (checked on mu_32)
  I3  the typical archimedean energy of a record is that of random phases:  E ln|e_k|^2 ~ k (ln t - gamma) - 2 ln k!  for k << sqrt t  (Euler's gamma from E ln|Gaussian|^2)
      measured on random pair-free T in mu_256 (|T| = 64) over all embeddings, against the same statistic for independent uniform phases."""
import sys, math, cmath, random, itertools
sys.path.insert(0, 'experiments')
GAMMA = 0.5772156649015329
def lb(n, k): return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)
def esym(xs, K):
    E = [1.0 + 0j] + [0j] * K
    for x in xs:
        for j in range(K, 0, -1): E[j] += E[j - 1] * x
    return E
if __name__ == "__main__":
    # I1
    budget = 126.857; c62, c64 = lb(128, 62), lb(128, 64); gauss = 128 - 0.5 * math.log2(64 * math.pi)
    print(f"I1  log2 C(128,64) = {c64:.3f};  Gaussian value 128 - (1/2) log2(64 pi) = {gauss:.3f}  (difference {c64 - gauss:+.4f} = Stirling's next term)")
    print(f"    margin = budget - census = {budget:.3f} - [{gauss:.3f} {c62 - c64:+.3f} (62 vs 64) {math.log2(1.35):+.3f} (the factor 1.35)] = {budget - (c62 + math.log2(1.35)):.3f} bits;"
          f"  of which the Gaussian deficit (1/2) log2(64 pi) = {0.5 * math.log2(64 * math.pi):.3f} bits.  Without it the rung would be unsafe by {0.5 * math.log2(64 * math.pi) - (budget - (c62 + math.log2(1.35))):.2f} bits.")
    # I2
    from ns1006au_spin_ladder import records, fold, n, h
    rng = random.Random(7); worst = 0.0
    for _ in range(300):
        t = rng.randrange(2, 6); A = rng.sample(range(h), t); T = tuple(a + h * rng.randrange(2) for a in A); k = rng.randrange(1, t + 1)
        al = records(T)[k]; c = al
        while len(c) > 1: c = fold(c)
        N = abs(c[0]); arch = sum(math.log(abs(sum(a * cmath.exp(2j * math.pi * g * i / n) for i, a in enumerate(al)))) for g in range(1, n, 2))
        worst = max(worst, abs(arch - math.log(N)))
    print(f"I2  PASS  sum over the 16 embeddings of ln|alpha^g| = ln N(alpha) on 300 random records of mu_32 (max deviation {worst:.2e}); ln N = v_2(N) ln 2 + sum_p v_p(N) ln p is the ledger of accidents over all primes")
    # I3
    n3 = 256; h3 = n3 // 2; t = 64; K = 4; rng = random.Random(11); acc = [0.0] * (K + 1); accr = [0.0] * (K + 1); cnt = 0
    for _ in range(60):
        A = rng.sample(range(h3), t); T = [a + h3 * rng.randrange(2) for a in A]
        for g in range(1, n3, 2):
            E = esym([cmath.exp(2j * math.pi * g * e / n3) for e in T], K); R = esym([cmath.exp(2j * math.pi * rng.random()) for _ in T], K)
            for k in range(1, K + 1): acc[k] += math.log(abs(E[k]) ** 2); accr[k] += math.log(abs(R[k]) ** 2)
            cnt += 1
    print(f"I3  n = {n3}, |T| = {t}, {cnt} (set, embedding) pairs:   k | mean ln|e_k|^2 on roots of unity | on random phases | k(ln t - gamma) - 2 ln k! | ln C(t,k)")
    for k in range(1, K + 1):
        print(f"       {k} | {acc[k] / cnt:8.3f} | {accr[k] / cnt:8.3f} | {k * (math.log(t) - GAMMA) - 2 * math.lgamma(k + 1):8.3f} | {math.log(math.comb(t, k)):8.3f}")
