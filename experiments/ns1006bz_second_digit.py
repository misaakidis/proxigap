r"""The second digit of every record, in a form closed under the colour split.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 107.
T = (A, N): positions A in Z/h, N = the points carrying the sign -1, T_0 = the all-positive lift.   EXACTLY:   E_T(z) = E_{T_0}(z) * prod_{i in N} (1 - y_i z)/(1 + y_i z),   hence
      E_T  =  E_{T_0} (1 - 2 P_N)   (mod 4),        P_N(z) = sum_{i in N} y_i z / (1 + y_i z)     (the waves of the negative points, section 97).
P is ADDITIVE over any partition of the points, E_{T_0} is MULTIPLICATIVE: T -> (E_{T_0} mod 4, P_N mod 2) is a homomorphism, in particular under the colour split T = S u zeta U.
Second digit of e_j when the first digit vanishes (e_j(A) = 0 in R = F_2[q]/(q^h - 1)):    s_j = kappa_j(A) + sum_{i in N} y_i e_{j-1}(A \ a_i),    kappa_j = e_j(T_0)/2 mod 2.
So  'some section of the fold A has e_j = 0 mod 4'  <=>  kappa_j(A) lies in V_j(A) := span_{F_2} { q^a e_{j-1}(A \ a) : a in A }.
  W1  the congruence E_T = E_{T_0}(1 - 2 P_N) mod 4 on random sets (exact)
  W2  h = 16: every A in Z/16 and every j with vanishing first digit: is kappa_j in V_j ?   (the exact census of folds admitting a record = 0 mod 4), cross-checked by brute force over sections on a sample"""
import sys, itertools, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
h = 16; n = 32; MASK = (1 << h) - 1
def nroll(M, a):
    """multiply every row (an element of Z[zeta], length h) by zeta^a, zeta^h = -1"""
    a %= 2 * h; s = 1
    if a >= h: a -= h; s = -1
    if a == 0: return s * M
    return s * np.concatenate([-M[:, h - a:], M[:, :h - a]], axis=1)
def locator(T):
    E = np.zeros((len(T) + 1, h), dtype=np.int64); E[0, 0] = 1
    for e in T: E[1:] = E[1:] + nroll(E[:-1], e)
    return E
def rot(x, a): a %= h; return ((x << a) | (x >> (h - a))) & MASK if a else x
def bits(v): return sum(1 << c for c in range(h) if v[c] & 1)
def in_span(target, gens):
    basis = []
    for g in gens:
        for b in basis: g = min(g, g ^ b)
        if g: basis.append(g)
    for b in basis: target = min(target, target ^ b)
    return target == 0
if __name__ == "__main__":
    rng = random.Random(31); ok = True
    for _ in range(300):
        A = rng.sample(range(h), rng.randrange(2, 12)); eps = [rng.randrange(2) for _ in A]; T = [a + h * e for a, e in zip(A, eps)]
        ET = locator(T); E0 = locator(A)                                         # P_N via the linear formula: coefficient of z^j is sum_{i in N} y_i e_{j-1}(T_0 \ i)
        lin = np.zeros_like(E0)
        for a, e in zip(A, eps):
            if e: Ei = locator([b for b in A if b != a]); lin[1:] += nroll(Ei, a)[:len(A)]
        ok &= bool((((ET - (E0 - 2 * lin)) % 4) == 0).all())
    print(f"W1  PASS {ok}: E_T = E_T0 - 2 sum_(i in N) y_i z E_(T0 minus i)  (mod 4) on 300 random sets of mu_32")
    tot = 0; hit = 0; first = None; by_size = collections.Counter(); hitsize = collections.Counter()
    for mask in range(1, 1 << h):
        A = [a for a in range(h) if mask >> a & 1]
        if len(A) < 2 or 0 not in A: continue                                   # up to rotation
        E0 = locator(A); e2 = [bits(E0[j]) for j in range(len(A) + 1)]
        zero = [j for j in range(1, len(A)) if e2[j] == 0]
        if not zero: continue
        # first digits of A minus a, by division in R[[z]]
        Em = {}
        for a in A:
            d = [1]
            for k in range(1, len(A)): d.append(e2[k] ^ rot(d[k - 1], a))
            Em[a] = d
        for j in zero:
            kappa = bits(E0[j] // 2); gens = [rot(Em[a][j - 1], a) for a in A]
            tot += 1; by_size[len(A)] += 1
            if in_span(kappa, gens):
                hit += 1; hitsize[len(A)] += 1
                if first is None: first = (A, j)
    print(f"W2  h = 16, folds containing 0: (A, j) with vanishing first digit: {tot};  of which kappa_j in V_j (some section has e_j = 0 mod 4): {hit}")
    print(f"     by |A|: vanishing first digits {dict(sorted(by_size.items()))};  mod-4 zeros possible {dict(sorted(hitsize.items()))};  first: {first}")
    if first:
        A, j = first; found = [eps for eps in itertools.product((0, 1), repeat=len(A)) if not (locator([a + h * e for a, e in zip(A, eps)])[j] % 4).any()]
        print(f"     brute force on {A}, j = {j}: sections with e_j = 0 mod 4: {len(found)} of {2 ** len(A)}")
