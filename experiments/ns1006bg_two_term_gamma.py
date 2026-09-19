"""What the bad gammas ARE on two-term (Proth-shape) lines and on the mirror line.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 67.
Exact regime: n = 16, k = 8 (N = 8), a = 2, t = 6, p = 1179649.   Pencil rows (c_j = (-1)^j e_j(T)):  sum_j c_j s_{i+t-j} = 0, i = 0..a-1.
 TWO-TERM line  s = Y^i0 (1 + gamma Y^M):  rows  c_{J+i} + gamma c_{J+i-M} = 0,  J = t - i0.   For a pullback T = pi_M^{-1}(S) only c_j with M | j survive, c_{Ml} = +- e_l(S):
     every row with M !| J+i is empty, and the one remaining row gives   gamma = -c_{Ml}/c_{M(l-1)} = +- e_l(S) / e_{l-1}(S),   l = (J+i)/M     (a ratio of CONSECUTIVE records of the folded set).
     l = 1:  gamma = +- e_1(S): the centre of gravity;  l = s: gamma = +- e_s/e_{s-1} = +- 1/conj(e_1(S));  distinct values <-> pair-free parts of S (antipodal pairs do not move the centre):
             B(nh, s) = sum_{w = s mod 2, w >= 1} C(nh/2, w) 2^w [w + (s-w)/2 <= nh/2].
     middle l (2l - 1 = s): gamma = +- e_s(S) conj(e_{l-1}) / e_{l-1}:  a root of unity times a point alpha-bar/alpha of the norm-one (Pell) torus: |gamma| = 1 at every embedding.
 MIRROR line  s = 1 + gamma (Y + Y^{N-1}), a = 2:  rows  c_t + gamma c_{t-1} = 0  and  gamma (c_t + c_0) = 0:   certificates = ALL t-sets with e_t(T) = prod x = -1 (even t),
     a condition on the SUM OF THE EXPONENTS (cost log2 n bits, not log2 p), and gamma = -c_t/c_{t-1} = e_t/e_{t-1} = 1/conj(e_1(T))."""
import sys, itertools, math, collections
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
n, k, p = 16, 8, 1179649; N = n - k; a = 2; M = 2; nh = n // M
def es(vals):
    E = [1]
    for x in vals: E = [(E[j] if j < len(E) else 0) + (x * E[j - 1] if j else 0) for j in range(len(E) + 1)]; E = [v % p for v in E]
    return E
if __name__ == "__main__":
    D = Dom(n, p, k, a); t = D.t; s = t // M; w8 = D.pts[M]
    def B(nh, s): return sum(math.comb(nh // 2, w) * 2 ** w for w in range(1, s + 1) if (s - w) % 2 == 0 and w + (s - w) // 2 <= nh // 2)
    print(f"n={n} t={t} a={a}: two-term lines Y^i0 (1 + gamma Y^{M}); folded circle mu_{nh}, |S| = {s};  B({nh},{s}) = {B(nh, s)}")
    allS = list(itertools.combinations(range(nh), s))
    for i0 in range(N - M):
        u = [0] * N; w = [0] * N; u[i0] = 1; w[i0 + M] = 1
        g, idx, ca = D.cert(u, w, detail=True); found = collections.Counter(); pure = 0
        for gam, r in zip(g, idx):
            T = set(D.Ts[r]); pure += all((x + n // 2) % n in T for x in T)
            S = sorted({x % nh for x in T}); E = es([pow(w8, x, p) for x in S])
            for l in range(1, len(S) + 1):
                for sg in (1, -1):
                    if E[l - 1] and (sg * E[l] * pow(E[l - 1], -1, p) - int(gam)) % p == 0: found[(l, sg)] += 1
        l = found.most_common(1)[0][0][0] if found else None
        pred = len({(es([pow(w8, x, p) for x in S])[l] * pow(es([pow(w8, x, p) for x in S])[l - 1], -1, p)) % p for S in allS if es([pow(w8, x, p) for x in S])[l - 1] and es([pow(w8, x, p) for x in S])[l]}) if l else 0
        print(f"   i0={i0}: {len(idx):3d} sets ({pure} pure pullbacks), {len(set(g.tolist())):3d} bad gamma;  gamma = +-e_l(S)/e_(l-1)(S) with (l, sign) -> {dict(found)};  distinct nonzero ratios over all S: {pred}")
    # the mirror line
    u = [0] * N; w = [0] * N; u[0] = 1; w[1] = 1; w[N - 1] = 1
    g, idx, ca = D.cert(u, w, detail=True); okprod = okgam = 0; sums = collections.Counter()
    for gam, r in zip(g, idx):
        T = D.Ts[r]; E = es([D.pts[x] for x in T]); okprod += (E[t] + 1) % p == 0; okgam += (int(gam) * E[t - 1] - E[t]) % p == 0; sums[sum(T) % n] += 1
    cnt = sum(1 for T in D.Ts if sum(T) % n == n // 2)
    print(f"\nmirror line 1 + gamma (Y + Y^{N - 1}): {len(idx)} sets, {len(set(g.tolist()))} bad gamma;  prod x = -1 for {okprod} of them;  gamma = e_t/e_(t-1) = 1/conj(e_1) for {okgam};"
          f"  exponent sums mod {n}: {dict(sums)};  number of ALL {t}-sets with exponent sum = {n // 2}: {cnt}  (C({n},{t})/{n} = {math.comb(n, t) / n:.1f})")
    cog = {tuple(sorted(collections.Counter((x % (n // 2), 1 if x < n // 2 else -1) for x in T if (x + n // 2) % n not in T).items())) for T in D.Ts if sum(T) % n == n // 2}
    print(f"   distinct pair-free parts among those sets: {len(cog)}  (= distinct centres of gravity, the number of bad gamma, up to the sets with centre 0)")
