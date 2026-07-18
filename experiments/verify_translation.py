"""Translation invariance of MCA badness; near-codeword generators are
cluster-heavy but MCA-harmless (bridging_lemma.md B10).

Setting: RS[F_17, mu_8, 3], a0 = 5 (agreement threshold ~ Johnson).

Badness of gamma (exact, per 680 Def 4.3 / repo mcaBadFrac): exists a
codeword c with |Agr(c, f1+gamma*f2)| >= a0 such that the pair (f1,f2)
does NOT pair-agree on Agr(c) (monotonicity makes the full agreement set
the optimal witness; pair-agreement splits componentwise).

PREDICTIONS (pre-registered):
 P1 (family law) f2 = v + 2 errors (near-codeword generator), f1 = c0 a
    codeword: off-zero cluster count at threshold tau = 6 is ~ (q-1) * 1
    (the family c0 + gamma*v), i.e. ~ 16 >> A(6) ~ 0.1 - LineKernel as
    stated is unsupplyable on this line.
 P2 (harmless) the SAME line has at most ONE MCA-bad challenge: every
    family cluster comes with the pair witness (c0, v).  [AMENDED after
    first run, misprediction recorded: originally predicted empty; gamma=0
    is bad via S = univ - the combination there IS the codeword f1 while
    the pair fails on the generator component.  A 1-challenge artifact,
    independent of the family; the point stands: 16 clusters, <= 1 bad.]
 P3 (invariance) the bad-challenge SET is exactly invariant under
    (f1,f2) -> (f1-w, f2-v') for codewords w, v' - for random lines and
    for the near-codeword line; after translating f2 by v the generator
    becomes a 2-point word and the cluster blowup vanishes.
"""
import itertools
import random
from math import comb
random.seed(41)

p, n, k, a0, tau = 17, 8, 3, 5, 6
g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))

def agrset(w1, w2):
    return frozenset(i for i in range(n) if w1[i] == w2[i])

def component_agrees(word, S):
    return any(all(cw[i] == word[i] for i in S) for cw in CW)

def bad_set(f1, f2):
    bad = set()
    for gam in range(p):
        comb_w = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        for cw in CW:
            S = agrset(cw, comb_w)
            if len(S) < a0:
                continue
            if not (component_agrees(f1, S) and component_agrees(f2, S)):
                bad.add(gam)
                break
    return bad

def offzero_clusters(f1, f2, tau):
    Z = [i for i in range(n) if f2[i] == 0]
    cnt = 0
    for cw in CW:
        for gam in range(1, p):
            spor = sum(1 for i in range(n)
                       if i not in Z and cw[i] == (f1[i] + gam * f2[i]) % p)
            if spor >= tau:
                cnt += 1
                break
    return cnt

def translate(f, v):
    return [(f[i] - v[i]) % p for i in range(n)]

A6 = comb(n, tau) * p ** (k + 1 - tau)
v = list(CW[random.randrange(len(CW))])
f2near = v[:]
f2near[2] = (f2near[2] + 5) % p
f2near[6] = (f2near[6] + 9) % p
c0 = list(CW[random.randrange(len(CW))])

# P1: family blowup
N = offzero_clusters(c0, f2near, tau)
print(f"P1 near-codeword generator: offzero clusters(tau={tau}) = {N} "
      f"vs A({tau}) = {A6:.3g}  (q-1 = {p-1})")
assert N >= p - 1, "family blowup absent?"

# P2: same line, MCA-bad challenges
B = bad_set(c0, f2near)
print(f"P2 same line: MCA-bad challenges = {sorted(B)} (16 clusters, <=1 bad)")
assert len(B) <= 1

# P3: translation invariance of the bad set, and blowup removal
for trial in range(4):
    f1 = [random.randrange(p) for _ in range(n)]
    f2 = [random.randrange(p) for _ in range(n)]
    w = list(CW[random.randrange(len(CW))])
    vv = list(CW[random.randrange(len(CW))])
    B1 = bad_set(f1, f2)
    B2 = bad_set(translate(f1, w), translate(f2, vv))
    assert B1 == B2, (trial, sorted(B1), sorted(B2))
Bn1 = bad_set(c0, f2near)
Bn2 = bad_set(translate(c0, c0), translate(f2near, v))  # leaders: (0, 2-pt word)
assert Bn1 == Bn2
Nleader = offzero_clusters(translate(c0, c0), translate(f2near, v), tau)
print(f"P3 invariance holds (4 random + near-codeword line); after "
      f"translation to leaders the generator is a 2-point word and "
      f"offzero clusters(tau={tau}) = {Nleader} (blowup gone)")
assert Nleader < p - 1
print("B10 PASS")
