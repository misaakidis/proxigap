r"""
NS1007j -- THE NON-INTERACTIVE PROTOCOL: challenges derived from the fold.  What breaks, what is left,
           and the assumption it rests on.

Runtime approximately 55 s.  Stdlib only.

ns1007i's data-availability protocol has one interactive ingredient that is not the sampling itself: the fold
challenges beta_l, which must not be known to the producer before layer l is fixed.  Making the protocol
non-interactive means deriving them from the commitment.  The usual way is a random oracle.  The request here
is to use THE FOLD.  Four candidates, in order of how much of the fold they use:

CLAIMS (all asserted; toy: n = 64, rate 1/4, Goldilocks, 4 rounds).

N1  NO CHALLENGE AT ALL (the deterministic fold, one lineage per sample) IS UNSOUND [T].  Follow a client-chosen
    even/odd lineage s through the packet tree and check the last packet is constant.  For the split-brain word
    (c1 on a union of mu_16-cosets, c2 elsewhere, c1 - c2 = one monomial X^{s0}) every butterfly relation holds
    and the last packet is constant on EVERY lineage but s0: the client detects with probability 1/kappa, and
    verified symbols lie on two codewords.  This is ns1007c F1 from the other side: beta is what batches the
    2^l lineages, and section 14's rule says batching needs coins.

N2  A CHALLENGE THAT IS A LINEAR FUNCTION OF THE WORD IS BROKEN WITH PROBABILITY 1 [T].  Every value the fold
    itself produces -- pe_root, any fold value, any syndrome -- is F_p-linear in the word.  Take beta_0 = L(w),
    L = the root of the fold tower (the mean).  With g = v far from low degree and pe = c_e - beta v, the folded
    word is the codeword c_e, and beta = L(w) is ONE LINEAR EQUATION in beta:  beta = mean(c_e) / (1 + mean(v)).
    Exhibited: every one of the 64 paths verifies, the last layer is constant, and two disjoint kappa-subsets of
    verified symbols rebuild DIFFERENT data.  Fence F1 -- a linear map cannot authenticate its own inputs -- at the
    level of the challenge.

N3  THE DIGEST OF THE FOLD IS NOT LINEAR, AND THE SAME ATTACK DEGRADES TO GRINDING [M].  Derive beta from the
    lattice hash of the layer (ns1007a/b: keys times BIT PLANES; the bit decomposition is its only
    non-linearity -- the carry, again).  The attack family of N2, w_beta = c - beta v + x v, now needs a fixed point
    of beta -> h(tau(w_beta)).  Over a toy challenge space of 256 values and 400 random (c_e, v): the number of
    fixed points has mean ~ 1 and is 0 in a fraction ~ 1/e of instances -- the statistics of a RANDOM function.
    So this family succeeds at the grinding rate tries / |challenge space| and no better: 128-bit soundness needs
    a challenge space of >= 2^128 (an extension of the 64-bit field) exactly as under a random oracle.

N4  THE PROTOCOL [T].  header = (layer commitments, last layer); beta_l = h(tau(layer l), beta_{l-1}), chained.
    Everything in the header and every path is a DETERMINISTIC function of the data: two nodes that never
    talked derive identical headers and serve interchangeable paths (the canonical transcript of CRYSTALLINE.md
    section 2.4); the producer can go offline after posting the header.  Against the corrupter and the split-brain
    producer of ns1007i the verified set G is as it was: on one codeword.

WHAT IT RESTS ON.  Binding of the commitment: Ring-SIS (ns1007e).  Soundness of the derived challenges: that the
digest is CORRELATION-INTRACTABLE for FRI's bad-challenge relation -- [C], a new assumption, NOT implied by
Ring-SIS and not proved here.  N3 tests one attack family.  The random-oracle heuristic is replaced, not
removed; what is gained is one assumption family for the whole stack and a verifier with no bit-mixing hash.
"""
import random
from itertools import product

P = (1 << 64) - (1 << 32) + 1
INV2 = (P + 1) // 2
rng = random.Random(10080)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

n, kap, ROUNDS = 64, 16, 4
W = pow(7, (P - 1) // n, P)
PW = [pow(W, i, P) for i in range(n)]
IPW = [pow(x, P - 2, P) for x in PW]
def evals(coef, m):
    st = n // m; out = []
    for i in range(m):
        x = PW[(i * st) % n]; acc = 0
        for c in reversed(coef): acc = (acc * x + c) % P
        out.append(acc)
    return out
def split(word):
    m = len(word); st = n // m
    pe = [(word[i] + word[i + m // 2]) * INV2 % P for i in range(m // 2)]
    g = [(word[i] - word[i + m // 2]) * INV2 % P * IPW[(i * st) % n] % P for i in range(m // 2)]
    return pe, g
def fold(word, beta):
    pe, g = split(word); return [(a + beta * b) % P for a, b in zip(pe, g)]
def unsplit(pe, g):
    m = 2 * len(pe); st = n // m; out = [0] * m
    for i in range(m // 2):
        t = PW[(i * st) % n] * g[i] % P
        out[i] = (pe[i] + t) % P; out[i + m // 2] = (pe[i] - t) % P
    return out
def verified(L, betas):
    if len(set(L[-1])) != 1: return set()
    G = set()
    for i in range(n):
        ok = True; idx = i
        for l in range(ROUNDS):
            m = len(L[l]); j = idx % (m // 2); st = n // m
            a, b = L[l][j], L[l][j + m // 2]
            want = ((a + b) * INV2 + betas[l] * ((a - b) * INV2 % P * IPW[(j * st) % n] % P)) % P
            if L[l + 1][j] != want: ok = False; break
            idx = j
        if ok: G.add(i)
    return G
def interpolate(pts):
    k_ = len(pts); master = [1] + [0] * k_
    for m_, (x, _) in enumerate(pts):
        for i in range(m_, -1, -1):
            t = master[i]; master[i + 1] = (master[i + 1] + t) % P; master[i] = (-t * x) % P
    coef = [0] * k_
    for x, y in pts:
        quo = [0] * k_; carry = 0
        for i in range(k_ - 1, -1, -1):
            carry = (master[i + 1] + carry * x) % P; quo[i] = carry
        den = 0
        for c in reversed(quo): den = (den * x + c) % P
        s = y * pow(den, P - 2, P) % P
        coef = [(c + q * s) % P for c, q in zip(coef, quo)]
    return coef
def rebuild(word, positions): return interpolate([(PW[i], word[i]) for i in positions])

# ---- the lattice hash of a layer: keys times bit planes (toy ring, N = 16, q = 257) -------------
NH, QH = 16, 257
KEYS = [[rng.randrange(QH) for _ in range(NH)] for _ in range(n)]
LANE = 24                                         # packed lanes: a digest is NH lanes of one Python integer
def _rot_packed(A, i):
    """X^i * A in Z_q[X]/(X^NH + 1), coefficients made non-negative, packed."""
    s_ = i % (2 * NH); sg = 1
    if s_ >= NH: s_ -= NH; sg = -1
    out = [0] * NH
    for j in range(NH):
        t = j + s_
        if t >= NH: out[t - NH] = (-sg * A[j]) % QH
        else: out[t] = (sg * A[j]) % QH
    return sum(c << (LANE * k) for k, c in enumerate(out))
ROT = [[_rot_packed(A, i) for i in range(64)] for A in KEYS]
def tau(word):
    """sum_i A_i * bits(w_i): one packed addition per set bit (a rotation of the key, precomputed)."""
    acc = 0
    for R, v in zip(ROT, word):
        i = 0
        while v:
            if v & 1: acc += R[i]
            v >>= 1; i += 1
    return tuple(((acc >> (LANE * k)) & ((1 << LANE) - 1)) % QH for k in range(NH))
def h_full(t, prev=0):
    v = prev
    for c in t: v = (v * 257 + c + 1) % P
    return pow(v + 3, 5, P)                       # a fixed public bijection-like map into F_p

# ================================================================================ N1
print("N1  no challenge at all: one deterministic lineage per sample")
s0 = 5
d1 = [rng.randrange(P) for _ in range(kap)]; d2 = list(d1); d2[s0] = (d2[s0] + 1) % P
c1, c2 = evals(d1, n), evals(d2, n)
w = [c1[i] if i % 4 < 2 else c2[i] for i in range(n)]
def lineage_ok(word, s):
    cur = word
    for bit in s: cur = split(cur)[bit]
    return len(set(cur)) == 1
good = [s for s in product((0, 1), repeat=ROUNDS) if lineage_ok(w, s)]
bad_s = tuple((s0 >> i) & 1 for i in range(ROUNDS))
check("split-brain word: the last packet is constant on every lineage but one",
      len(good) == kap - 1 and bad_s not in good, f"{len(good)}/{kap} lineages pass; detection probability 1/{kap}")
check("... while its symbols lie on two codewords", rebuild(w, [i for i in range(n) if i % 4 < 2][:kap]) == d1
      and rebuild(w, [i for i in range(n) if i % 4 >= 2][:kap]) == d2 != d1)

# ================================================================================ N2
print("\nN2  a challenge that is a linear function of the word")
mean = lambda word: sum(word) * pow(len(word), P - 2, P) % P
ce = evals([rng.randrange(P) for _ in range(kap // 2)], n // 2)      # a codeword one level down
v = [rng.randrange(P) for _ in range(n // 2)]                        # far from low degree
beta = mean(ce) * pow((1 + mean(v)) % P, P - 2, P) % P               # the fixed point, in closed form
w = unsplit([(a - beta * b) % P for a, b in zip(ce, v)], v)
check("beta = L(w) holds for the forged word (L = the root of the fold tower)", mean(w) == beta)
betas = [beta]; L = [w, fold(w, beta)]
for l in range(1, ROUNDS):
    betas.append(mean(L[-1])); L.append(fold(L[-1], betas[-1]))
G = verified(L, betas)
check("every path verifies and the last layer is constant", len(G) == n and L[1] == ce)
g = sorted(G); rng.shuffle(g)
ra, rb = rebuild(w, g[:kap]), rebuild(w, g[kap:2 * kap])
agree = max(sum(1 for i in range(n) if evals(r, n)[i] == w[i]) for r in (ra, rb))
check("two disjoint sets of verified symbols rebuild DIFFERENT data: the break is total", ra != rb,
      f"best agreement of w with a rebuilt codeword: {agree}/{n}")

# ================================================================================ N3
print("\nN3  the digest of the fold: the same attack family degrades to grinding")
S = [pow(11, 3 * i + 1, P) for i in range(256)]                       # toy challenge space
def h_toy(t): return S[(t[0] + 3 * t[1] + 7 * t[2]) % 256]
counts = []
for _ in range(400):
    ce = evals([rng.randrange(P) for _ in range(kap // 2)], n // 2); v = [rng.randrange(P) for _ in range(n // 2)]
    fp = 0
    for b in S:
        wb = unsplit([(a - b * c) % P for a, c in zip(ce, v)], v)
        fp += h_toy(tau(wb)) == b
    counts.append(fp)
mu = sum(counts) / len(counts); zero = counts.count(0) / len(counts)
check("fixed points of beta -> h(tau(w_beta)) over 256 challenges: mean ~ 1, none in ~ 1/e of instances (a random function)",
      0.85 < mu < 1.15 and 0.30 < zero < 0.44, f"mean {mu:.3f}, P(0) = {zero:.3f} against 0.368, max {max(counts)}")

# ================================================================================ N4
print("\nN4  the non-interactive protocol")
def publish(word, deeper_from=None):
    """header and layers; `deeper_from` lets a cheating producer fold a different word below layer 0."""
    L = [word]; betas = []; prev = 0
    src = word if deeper_from is None else deeper_from
    for l in range(ROUNDS):
        b = h_full(tau(L[l]), prev); betas.append(b); prev = b
        src = fold(src, b); L.append(src)
    return L, betas
data = [rng.randrange(P) for _ in range(kap)]; c = evals(data, n)
LA, bA = publish(c); LB, bB = publish(evals(list(data), n))
check("two nodes derive the same header and layers from the data alone", (LA, bA) == (LB, bB))
G = verified(LA, bA)
check("honest: every path verifies; any kappa verified symbols rebuild the data", len(G) == n and rebuild(c, rng.sample(sorted(G), kap)) == data)
E = set(rng.sample(range(n), 9)); wc = list(c)
for i in E: wc[i] = (wc[i] + rng.randrange(1, P)) % P
Lc, bc = publish(wc, deeper_from=c)               # challenges come from the CORRUPTED layer 0, as they must
Gc = verified(Lc, bc)
check("corrupter: G = { x : x, -x not in E }, all on c; disjoint verified sets rebuild the same data",
      Gc == {i for i in range(n) if i not in E and (i + n // 2) % n not in E} and all(wc[i] == c[i] for i in Gc)
      and rebuild(wc, sorted(Gc)[:kap]) == rebuild(wc, sorted(Gc)[-kap:]) == data, f"|G| = {len(Gc)}")
data2 = [rng.randrange(P) for _ in range(kap)]; cc2 = evals(data2, n)
ws = [c[i] if i % 4 < 2 else cc2[i] for i in range(n)]
# best stitch under derived challenges: betas are fixed by the published layers, so stitch layer by layer
Ls = [ws]; bs = []; prev = 0; s1, s2 = c, cc2
for l in range(ROUNDS):
    b = h_full(tau(Ls[l]), prev); bs.append(b); prev = b
    s1, s2 = fold(s1, b), fold(s2, b)
    Ls.append(list(s1) if l == ROUNDS - 1 else [(s1[j] if j % 4 < 2 else s2[j]) for j in range(len(s1))])
Gs = verified(Ls, bs)
check("split-brain: G is the c1 region exactly; no verified symbol lies on c2",
      Gs == {i for i in range(n) if i % 4 < 2} and rebuild(ws, rng.sample(sorted(Gs), kap)) == data)

print()
print("PASS N1 N2 N3 N4" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
