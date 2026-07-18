"""Certification-game probe (bridging_lemma.md, clarified game section).

mcaBadFrac is translation-invariant (B10): danger is a coset-pair
property.  What varies across translates is whether the class-bound
machinery CERTIFIES it.  Question: for an adversarial pair, does SOME
translate certify well (certified epsilon close to truth), even when the
leader translate is hopeless (aligned persistent blowup)?

Setting: mu_16 in F_97, k = 3, a0 = 8 (delta = 1/2), t = 4 (window
(k, a0-|Z|-1] non-degenerate for |Z| <= 3 on the sporadic side; the
persistent threshold theta = a0 - t = 4 is meaningful for any Z).
Certified epsilon at translate v (w plays no role: L_pers is
w-invariant, cluster slices are):
  eps(v) = ( N_v * floor((16-|Z_v|)/5) + 16 * L_v + 1 ) / 97,
  N_v = #codewords with a 5-cluster at some challenge on (f1, f2 - v),
  L_v = #codewords agreeing with f1 on >= 4 points of Z_v = Agr(f2, v).
COMPLETE supplier scan: every translate with |Z_v| >= 3 is the
interpolant of a 3-subset of f2's graph (560 candidates + v0); translates
with |Z_v| <= 2 have L_v = 0 and Z-free sporadic side (also computed for
a baseline sample).

Adversary: f1 = C.6 word x^6 - sigma*x^4 (m=2, s=8, r=3, sigma = modal
3-subset sum of mu_8 - members agree on 6 = rm points); f2 = v0 + e,
e supported on 2 points in distinct antipodal pairs (leader zero set
Z = 14 points containing 6 full fibers - aligned).

PREDICTIONS (pre-registered):
 P1 ground-truth bad-challenge count of the pair: small (<= 3 of 97).
 P2 the near-codeword translate v0 (|Z| = 14): L large (aligned
    persistent blowup), certified epsilon vacuous (>> truth).
 P3 supplier escape EXISTS: some translate with certified epsilon
    <= ~10x truth; min-over-translates epsilon within a small factor of
    the invariant bad fraction.
"""
import itertools
import random
from collections import Counter
random.seed(71)

p, n, k, a0, t = 97, 16, 3, 8, 4
t1 = t + 1
g = 5
while any(pow(g, 96 // f, p) == 1 for f in (2, 3)):
    g += 1
xi = pow(g, (p - 1) // n, p)
MU = [pow(xi, i, p) for i in range(n)]
assert len(set(MU)) == n
INV = [0] * p
for a in range(1, p):
    INV[a] = pow(a, p - 2, p)

def interp3(idx3, vals, x):
    tot = 0
    for i in range(3):
        num, den = 1, 1
        for j in range(3):
            if j != i:
                num = num * (x - MU[idx3[j]]) % p
                den = den * (MU[idx3[i]] - MU[idx3[j]]) % p
        tot = (tot + vals[i] * num * INV[den % p]) % p
    return tot

def cw_through(idx3, vals):
    return tuple(interp3(idx3, vals, x) for x in MU)

def agrset(w1, w2):
    return frozenset(i for i in range(n) if w1[i] == w2[i])

# adversarial pair
G8 = sorted(set(pow(x, 2, p) for x in MU))
sigma = Counter(sum(S) % p for S in
                itertools.combinations(G8, 3)).most_common(1)[0][0]
f1 = [(pow(x, 6, p) - sigma * pow(x, 4, p)) % p for x in MU]
v0 = cw_through((0, 1, 2), (5, 11, 23))
pairs_idx = {}
for i, x in enumerate(MU):
    pairs_idx.setdefault(min(x, (p - x) % p), []).append(i)
pp = list(pairs_idx.values())
e_sup = [pp[0][0], pp[1][0]]        # two points in distinct antipodal pairs
f2 = list(v0)
for i in e_sup:
    f2[i] = (f2[i] + 7) % p

# ---- ground truth bad set (exact; per-c witness with full agreement set) --
def comp_agrees(word, S):
    S = sorted(S)
    if len(S) < 3:
        return True
    c = cw_through(tuple(S[:3]), [word[i] for i in S[:3]])
    return all(c[i] == word[i] for i in S)

def bad_set():
    bad = set()
    for gam in range(p):
        comb = [(f1[i] + gam * f2[i]) % p for i in range(n)]
        # all codewords with agr >= a0: via 3-subset interpolation
        cands = {}
        for S3 in itertools.combinations(range(n), 3):
            c = cw_through(S3, [comb[i] for i in S3])
            A = agrset(c, comb)
            if len(A) >= a0:
                cands[c] = A
        for c, A in cands.items():
            if not (comp_agrees(f1, A) and comp_agrees(f2, A)):
                bad.add(gam)
                break
    return bad

# ---- per-translate certification quantities --------------------------------
def cluster_count(f2v):
    """#codewords with sporadic (t+1)-cluster at some challenge on
    (f1, f2v); exact via (t+1)-subset annihilator sweep off Z."""
    Z = [i for i in range(n) if f2v[i] == 0]
    off = [i for i in range(n) if f2v[i] != 0]
    found = set()
    for S in itertools.combinations(off, t1):
        conds = []
        for w0 in range(t1 - k):
            quad = S[w0:w0 + k + 1]
            al = be = 0
            for i in quad:
                wgt = 1
                for j in quad:
                    if j != i:
                        wgt = wgt * INV[(MU[i] - MU[j]) % p] % p
                al = (al + wgt * f1[i]) % p
                be = (be + wgt * f2v[i]) % p
            conds.append((al, be))
        roots = None
        if all(a == 0 and b == 0 for a, b in conds):
            continue                      # degenerate family; Inv-class
        for a, b in conds:
            r = (set(range(p)) if (a == 0 and b == 0) else
                 set() if b == 0 else {(p - a) * INV[b] % p})
            roots = r if roots is None else roots & r
        for gam in roots:
            vals = [(f1[i] + gam * f2v[i]) % p for i in S[:3]]
            c = cw_through(tuple(S[:3]), vals)
            spor = sum(1 for i in off if c[i] == (f1[i] + gam * f2v[i]) % p)
            if spor >= t1:
                found.add(c)
    return len(found)

def pers_count(Zv):
    if len(Zv) < a0 - t:
        return 0
    Z = sorted(Zv)
    found = set()
    for S3 in itertools.combinations(Z, 3):
        c = cw_through(S3, [f1[i] for i in S3])
        if sum(1 for i in Z if c[i] == f1[i]) >= a0 - t:
            found.add(c)
    return len(found)

def certified_eps(v):
    f2v = [(f2[i] - v[i]) % p for i in range(n)]
    Zv = [i for i in range(n) if f2v[i] == 0]
    N = cluster_count(f2v)
    L = pers_count(Zv)
    cap = (n - len(Zv)) // t1
    return (N * cap + n * L + 1) / p, len(Zv), N, L

truth = bad_set()
print(f"P1 ground truth: |bad| = {len(truth)} of {p}"
      f"  (badFrac = {len(truth)/p:.4f})")

# complete relevant-translate scan
cands = {v