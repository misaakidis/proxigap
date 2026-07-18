"""B11 probe: near-codeword generators have small MCA bad fraction directly
(a stability argument that bypasses the class-bound kernel on B8's
exceptional set).

Rationale: if f2 = v0 (a codeword), the line {f1 + gamma*v0} shifts f1 by a
codeword as gamma varies, and distance-to-code is invariant under adding a
codeword. So f1 + gamma*f2 is delta-close to C iff f1 is -- independent of
gamma; and where it is close, the pair (f1, f2) agrees with (codeword, v0)
on the SAME set (v0 is itself a codeword). So no challenge is MCA-bad.
For f2 = v0 + e with wt(e) = w small, badness can only arise through the w
error coordinates -> a w/n proximity-loss version.

This is exactly B8's exceptional set (near-codeword = large e2 generators),
handled by a DIFFERENT tool than the cluster/persistent class bounds.

Setting: RS[F_17, mu_8, 3], a0 = 5 (delta = 3/8).

PREDICTIONS (pre-registered):
 P1 f2 = codeword v0: MCA bad set is EMPTY (0 challenges).
 P2 f2 = v0 + e, wt(e) = w in {1,2,3}: bad set size grows slowly with w
    and stays FAR below a generic far-from-code f2 baseline.
 P3 the bad challenges of f2 = v0 + e are confined: each bad gamma's
    witness set must use the support of e (removing supp(e) restores
    pair-agreement) -- i.e. a w/n proximity-loss correlation holds.
"""
import itertools
import random
random.seed(97)

p, n, k, a0 = 17, 8, 3, 5
g = 3
xi = pow(g, (p - 1) // n, p)
X = [pow(xi, i, p) for i in range(n)]
CW = []
for c in itertools.product(range(p), repeat=k):
    CW.append(tuple((c[0] + c[1] * x + c[2] * x * x) % p for x in X))
CWset = set(CW)

def agr(w1, w2):
    return sum(1 for i in range(n) if w1[i] == w2[i])

def component_agrees_on(word, S):
    return any(all(cw[i] == word[i] for i in S) for cw in CW)

def bad_set(f1, f2):
    """MCA-bad challenges: some agreement set S (|S|>=a0) where f1+gamma f2
    matches a codeword but (f1,f2) do not pair-agree on S."""
    B = set()
    for gam in range(p):
        line = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        for c in CW:
            S = frozenset(i for i in range(n) if c[i] == line[i])
            if len(S) >= a0 and not (component_agrees_on(f1, S)
                                     and component_agrees_on(f2, S)):
                B.add(gam)
                break
    return B

def bad_set_prox(f1, f2, w):
    """bad with proximity loss w: pair need only agree on S minus up to w
    coordinates (models the near-codeword correlation up to the error)."""
    B = set()
    for gam in range(p):
        line = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        bad = False
        for c in CW:
            S = frozenset(i for i in range(n) if c[i] == line[i])
            if len(S) < a0:
                continue
            # try to drop up to w coords to recover pair-agreement
            ok = False
            for drop in range(w + 1):
                for D in itertools.combinations(sorted(S), drop):
                    S2 = S - set(D)
                    if len(S2) >= a0 - w and component_agrees_on(f1, S2) \
                            and component_agrees_on(f2, S2):
                        ok = True
                        break
                if ok:
                    break
            if not ok:
                bad = True
                break
        if bad:
            B.add(gam)
    return B

def rand_word():
    return [random.randrange(p) for _ in range(n)]

def perturb(v, w):
    f = list(v)
    for i in random.sample(range(n), w):
        f[i] = (f[i] + random.randrange(1, p)) % p
    return f

# baseline: generic far-from-code f2
base = []
for _ in range(20):
    f1, f2 = rand_word(), rand_word()
    base.append(len(bad_set(f1, f2)))
print(f"baseline generic f2: mean |bad| = {sum(base)/len(base):.1f}")

# P1: f2 = codeword
z = 0
for _ in range(20):
    f1 = rand_word()
    v0 = list(CW[random.randrange(len(CW))])
    z = max(z, len(bad_set(f1, v0)))
print(f"P1 f2 = codeword: max |bad| over 20 = {z} (predict 0)")

# P2: f2 = v0 + e
for w in (1, 2, 3):
    mx = 0
    mxprox = 0
    for _ in range(20):
        f1 = rand_word()
        v0 = list(CW[random.randrange(len(CW))])
        f2 = perturb(v0, w)
        mx = max(mx, len(bad_set(f1, f2)))
        mxprox = max(mxprox, len(bad_set_prox(f1, f2, w)))
    print(f"P2 f2 = codeword + wt-{w} error: max |bad| = {mx}  "
          f"| max |bad| at proximity-loss {w} = {mxprox}")
