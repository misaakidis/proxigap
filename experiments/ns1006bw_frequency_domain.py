r"""Working in the frequency domain.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 103.
The syndrome sequence S_j (j in the check band) is the out-of-band spectrum of the word.  Under the fold the FREQUENCY axis splits into its even and odd subsequences:
   S_{2i} = sum_y Lambda+_y y^i   (spectrum of the scaling measure on the folded circle),      S_{2i+1} = sum_y Lambda-_y y^i   (spectrum of the detail measure, twisted by x).
For a pair-free error the two are ONE measure sampled at half-integer frequencies,  S_j = sum_y lambda_y x(y)^j = sum_y lambda_y y^(j/2),  the section x(y) fixing the square root.
LEMMA (two sections per fold, t <= N/2).  If t <= N/2, a line (not inside W_T) has at most two bad gammas whose certificates are pair-free with a given fold Y and full support:
  the even samples determine lambda(gamma) = A + gamma B on Y, the odd samples determine mu(gamma) = A' + gamma B', and the locking mu_y = sigma_y x_0(y) lambda_y is, for each y and each sign,
  ONE linear equation in gamma; two certificates use up both signs at every y where they differ.
  F1  the lemma on designed lines: n = 16, N = 8, t = 4 - lines through two certificates with the same fold and different sections; all certificates of the line with that fold are listed
  F2  beyond N/2 it fails as it must: the mirror line at t = 6 carries 2^(t-1) sections of one fold
  F3  section 94 in frequency: the folded conic is a double line iff u, w have spectra c(Y) U(Y^2), c(Y) W(Y^2) (combs on one parity class, common filter), a line in gamma^2 iff they sit on opposite classes"""
import sys, random, itertools, collections
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom, design
n, k, p = 16, 8, 1179649; N = n - k; h = n // 2
if __name__ == "__main__":
    rng = random.Random(14); D = Dom(n, p, k, 4); t = D.t; trials = 0; worst = 0; hist = collections.Counter()
    while trials < 150:
        Y = sorted(rng.sample(range(h), t)); s1 = [rng.randrange(2) for _ in Y]; s2 = [rng.randrange(2) for _ in Y]
        if s1 == s2: continue
        T1 = tuple(sorted(y + h * e for y, e in zip(Y, s1))); T2 = tuple(sorted(y + h * e for y, e in zip(Y, s2)))
        g1, g2 = rng.sample(range(1, p), 2); u, w = design(D, [(T1, g1), (T2, g2)], rng)
        if not any(u) and not any(w): continue
        gam, idx, ca = D.cert(u, w, detail=True)
        same = {int(g) for g, r in zip(gam, idx) if sorted(x % h for x in D.Ts[r]) == Y and all((x + h) % n not in D.Ts[r] for x in D.Ts[r])}
        trials += 1; hist[len(same)] += 1; worst = max(worst, len(same))
    print(f"F1  {trials} designed lines through two certificates with a common fold (t = 4 = N/2): number of bad gammas with that fold -> {dict(hist)};  maximum {worst}  (lemma: at most 2)")
    D2 = Dom(n, p, k, 2); u = [0] * N; w = [0] * N; u[0] = 1; w[1] = 1; w[N - 1] = 1; gam, idx, ca = D2.cert(u, w, detail=True); byfold = collections.defaultdict(set)
    for g, r in zip(gam, idx):
        T = D2.Ts[r]
        if all((x + h) % n not in T for x in T): byfold[tuple(sorted(x % h for x in T))].add(int(g))
    print(f"F2  mirror line, t = 6 > N/2: bad gammas per fold among pair-free certificates: max {max(len(v) for v in byfold.values())} = 2^(t-1) = {2 ** 5}")
    def parity_support(v): return {j % 2 for j, x in enumerate(v) if x % p}
    import ns1006br_conic_degeneracy as cd
    agree = total = 0
    for i, j in itertools.combinations(range(N), 2):
        for l in [None] + [x for x in range(N) if x not in (i, j)]:
            for s in ((1,) if l is None else (1, p - 1)):
                uu = [0] * N; ww = [0] * N; uu[i] = 1; ww[j] = 1
                if l is not None: ww[l] = s
                typ = cd.conic_rank(uu, ww)[0]; pu, pw = parity_support(uu), parity_support(ww)
                pred = "conic" if len(pu) > 1 or len(pw) > 1 else ("even (double line)" if pu == pw else "odd (line in gamma^2)")
                total += 1; agree += pred == typ
    print(f"F3  conic type predicted from the parity classes of the two spectra: {agree}/{total} sparse lines")
