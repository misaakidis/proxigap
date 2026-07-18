"""C.6-escalated persistent-sector probe: the exact KKH mechanism on
restricted domains (follow-up to persistent_sector_probe.py).

Construction (from Proxigap/KKH.lean, Lemma C.1/C.6/C.7): on mu_n with
psi(x) = x^m onto G = mu_s, the word u(x) = x^{mr} - sigma*x^{m(r-1)} has,
for every r-subset S of G with sum sigma, the codeword
  c_S = u - prod_{alpha in S}(x^m - alpha)   (degree <= (r-2)m < k)
agreeing with u EXACTLY on psi^{-1}(S).

Escalation: restrict to Z = psi^{-1}(Q) for an antipodal 8-subset Q of G
(4 negation-closed pairs), sigma = 0 (so u = x^{mr} = x^8): every
negation-closed r-subset of Q sums to 0, giving C(4,2) = 6 codewords with
agreement exactly rm = 8 ON Z.

Setting: p = 7681 (7680 = 2^9*15, mu_32 exists), n = 32, m = 2, s = 16,
r = 4, k = 5 (constraint (r-2)m = 4 < k <= (r-1)m = 6 satisfied).
|Z| = 16, theta = 8.  Annealed on Z:
  A(8) = C(16,8) * 7681^(k+1-8) = 12870 / 7681^2 ~ 2.2e-4.

PREDICTIONS (pre-registered):
 P1 Z_aligned = psi^{-1}(Q): exact list of u = x^8 at theta = 8 is >= 6
    (the C.7 members; possibly + accidental sum-0 subsets of Q), i.e.
    >= 27,000x the annealed benchmark - the smooth-domain mechanism
    survives fiber-aligned puncturing VERBATIM.
 P2 Z_random (uniform 16-subset of mu_32): the SAME word u = x^8 has list
    0 at theta = 8 (members keep only ~ rm/2 = 4 agreement points).
 P3 the recovered list on Z_aligned contains exactly the predicted c_S
    for negation-closed S (constructed independently and asserted).
"""
import itertools
import random
random.seed(61)

p, n, m, s, r, k, theta = 7681, 32, 2, 16, 4, 5, 8

def prime_factors(x):
    fs, d = set(), 2
    while d * d <= x:
        while x % d == 0:
            fs.add(d); x //= d
        d += 1
    if x > 1:
        fs.add(x)
    return fs

g = 2
while any(pow(g, (p - 1) // q, p) == 1 for q in prime_factors(p - 1)):
    g += 1
xi = pow(g, (p - 1) // n, p)
MU32 = [pow(xi, i, p) for i in range(n)]
assert len(set(MU32)) == n
G = sorted(set(pow(x, m, p) for x in MU32))
assert len(G) == s

# antipodal Q: 4 negation-closed pairs of G
Gset = set(G)
pairs = []
seen = set()
for a in G:
    if a in seen:
        continue
    na = (p - a) % p
    assert na in Gset
    seen.add(a); seen.add(na)
    pairs.append((a, na))
Q = [v for pr in pairs[:4] for v in pr]          # 8 elements, sum 0 pairwise
Z_aligned = sorted(x for x in MU32 if pow(x, m, p) in set(Q))
assert len(Z_aligned) == 16
Z_random = sorted(random.sample(MU32, 16))

INV = [0] * p
for a in range(1, p):
    INV[a] = pow(a, p - 2, p)

def uword(Z):
    return [pow(x, m * r, p) for x in Z]          # sigma = 0: u = x^8

def exact_list(Z, fvals, th):
    seen_cw = set()
    mZ = len(Z)
    for S in itertools.combinations(range(mZ), k):
        xs = [Z[i] for i in S]
        ys = [fvals[i] for i in S]
        ev = []
        agr = 0
        for t_, x in enumerate(Z):
            tot = 0
            for i in range(k):
                num, den = 1, 1
                for j in range(k):
                    if j != i:
                        num = num * (x - xs[j]) % p
                        den = den * (xs[i] - xs[j]) % p
                tot = (tot + ys[i] * num * INV[den % p]) % p
            ev.append(tot)
            if tot == fvals[t_]:
                agr += 1
        if agr >= th:
            seen_cw.add(tuple(ev))
    return seen_cw

def predicted_members(Z):
    """c_S = u - prod_{alpha in S}(x^2 - alpha) for negation-closed S."""
    out = []
    for choice in itertools.combinations(pairs[:4], r // 2):
        S = [v for pr in choice for v in pr]
        vals = []
        for x in Z:
            prod = 1
            for alpha in S:
                prod = prod * (pow(x, m, p) - alpha) % p
            vals.append((pow(x, m * r, p) - prod) % p)
        out.append(tuple(vals))
    return out

AF = 12870 / 7681 ** 2
La = exact_list(Z_aligned, uword(Z_aligned), theta)
Lr = exact_list(Z_random, uword(Z_random), theta)
pred = predicted_members(Z_aligned)
print(f"annealed A({theta}) = {AF:.3g}")
print(f"P1 Z_aligned: exact list at theta={theta}: {len(La)}"
      f"  (~{len(La)/AF:.3g}x annealed)")
print(f"P2 Z_random, same word: {len(Lr)}")
print(f"P3 predicted C.7 members recovered: "
      f"{sum(1 for c in pred if c in La)}/{len(pred)}")
assert len(La) >= 6, "C.7 members missing on aligned Z"
assert all(c in La for c in pred), "predicted member not in exact list"
assert len(Lr) <= 1
print("C6-ESCALATION PASS")
