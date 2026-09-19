r"""The Haar decomposition applied to (R).   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 100.
Haar transform of a set T in Z/n along the fold:  d_0(a) = 1_T(a) - 1_T(a+h) (ternary letters), s_0(a) = 1_T(a) + 1_T(a+h) in {0,1,2} (the folded multiset), then d_1, s_1 on s_0, ...
  periodic of period 2^j   <=>  d_0 = ... = d_{j-1} = 0 (a low-pass signal);      pair-free  <=>  |d_0| = s_0;      a defect point has one non-zero detail in every octave.
  H1  the sign row in Haar coordinates:   prod_{x in T} x  =  zeta^{sum_a a s_0(a)} * (-1)^{#negative letters + #pairs}
  H2  the residue measure: for lambda on T, (Lambda+, Lambda-/x) of section 79 are the Haar scaling and detail coefficients of lambda on each fibre; on a half fibre |detail| = |scaling| (locked)
  H3  Haar profile of certificate families (n = 16, k = 8, exact regime): mean number of non-zero details per octave, troubling lines against all sets, at rungs a = 2, 3, 4"""
import sys, itertools, random, collections
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k, p = 16, 8, 1179649; N = n - k
def haar(T, n):
    cur = [1 if e in T else 0 for e in range(n)]; prof = []; details = []
    while len(cur) > 1:
        h = len(cur) // 2; d = [cur[a] - cur[a + h] for a in range(h)]; cur = [cur[a] + cur[a + h] for a in range(h)]
        details.append(d); prof.append(sum(1 for x in d if x))
    return prof, details, cur[0]
if __name__ == "__main__":
    rng = random.Random(3); ok = True
    for _ in range(3000):
        T = set(rng.sample(range(n), rng.randrange(1, 13))); h = n // 2
        s0 = [(a in T) + ((a + h) in T) for a in range(h)]; neg = sum(1 for a in range(h) if (a + h) in T and a not in T); prs = sum(1 for a in range(h) if s0[a] == 2)
        ok &= sum(T) % n == (sum(a * s0[a] for a in range(h)) + h * (neg + prs)) % n
    print(f"H1  PASS {ok}: exponent sum = sum a s_0(a) + (n/2)(#negative letters + #pairs)  (mod n), 3000 random sets")
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1 and pow(x, (p - 1) // 3, p) != 1); om = pow(g, (p - 1) // n, p); ok = True
    for _ in range(500):
        T = rng.sample(range(n), 6); lam = {e: rng.randrange(1, p) for e in T}; h = n // 2
        for a in range(h):
            l1, l2 = lam.get(a, 0), lam.get(a + h, 0); x = pow(om, a, p)
            Lp = (l1 + l2) % p; Lm = (x * l1 + (p - x) * l2) % p                       # sum of lambda, sum of x*lambda over the fibre (x_{a+h} = -x_a)
            ok &= Lm == x * ((l1 - l2) % p) % p                                        # detail coefficient times x
            if (l1 == 0) != (l2 == 0): ok &= Lm in (x * Lp % p, (p - x * Lp) % p)      # half fibre: locked up to the sign letter
    print(f"H2  PASS {ok}: (Lambda+, Lambda-/x) = Haar (scaling, detail) of the residue measure; half fibres are locked")
    lines = []
    for i, j in itertools.combinations(range(N), 2):
        u = [0] * N; w = [0] * N; u[i] = 1; w[j] = 1; lines.append((u, w))
        for l in range(N):
            if l in (i, j): continue
            for s in (1, p - 1):
                w2 = list(w); w2[l] = s; lines.append((u, w2))
    print("H3  mean number of non-zero Haar details per octave (octave 0 = ternary letters, 1, 2, 3):")
    for a in (4, 3, 2):
        D = Dom(n, p, k, a); free = (2 * N - 2) // a; allp = [haar(set(T), n)[0] for T in D.Ts]; base = [sum(x[i] for x in allp) / len(allp) for i in range(4)]
        acc = [0.0] * 4; cnt = 0; fams = collections.Counter()
        for u, w in lines:
            gam, idx, ca = D.cert(u, w, detail=True)
            if len(set(gam.tolist())) <= free: continue
            for r in idx:
                pr = haar(set(D.Ts[r]), n)[0]; acc = [x + y for x, y in zip(acc, pr)]; cnt += 1
            fams[len(idx)] += 1
        if cnt: print(f"     a = {a}: troubling lines' certificates ({cnt} sets): {[round(x / cnt, 2) for x in acc]}     all {D.t}-sets: {[round(x, 2) for x in base]}")
        else: print(f"     a = {a}: no line beyond the free budget {free};  all {D.t}-sets: {[round(x, 2) for x in base]}")
