r"""
NS1007m -- IMPROVE AND SIMPLIFY: one simplification that breaks the protocol, and one that removes most of it.

Runtime under 1 s.  Stdlib only.  Toy: n = 64, rate 1/4, Goldilocks.  Prices at n = 2^20, rate 1/4,
64-bit symbols, 256-bit hash, lambda = 128.

The protocol of ns1007i/j/l ("v1"): word + FRI layers, one tree per layer, chained challenges, every sample a
fold path, rebuild in erasure mode, reconcile by decoding with the header as the check.

CLAIMS (asserted).

M1  [X] "DERIVE ALL THE CHALLENGES FROM THE FIRST COMMITMENT" (one hash, one tree of payloads) IS BROKEN [T].
    If the producer knows beta_1 before it fixes layer 1, it SACRIFICES A SIBLING: for one y of each pair +-y it
    sets f_1(y) honestly and solves the single linear check for f_1(-y) so that the fold lands on a codeword's
    layer.  Exhibited on a GARBAGE word: |G| = n/2, the last layer constant, and disjoint sets of verified symbols
    rebuild different data.  With challenges chained layer by layer (ns1007j) the same producer must fix f_1(-y)
    before beta_1 exists and gets |G| = 0.  The round structure is not an artefact; it is what the check is.

M2  THE SIMPLIFICATION: LET THE HEADER DEFINE VALIDITY [T].  ns1007l found that a full node's decode is
    self-verifying: re-encode, re-commit, compare with the header.  Apply that to CONSISTENCY itself:
        the block is D if the committed word is the codeword of D, and VOID otherwise.
    From ANY kappa authenticated symbols a full node interpolates, re-commits and compares: equal -> D; different ->
    VOID, and that verdict is CERTAIN, because the symbols were authenticated against the same header.  Measured: for
    a corrupted word and for a garbage word, 200 random kappa-subsets interpolate to MANY different polynomials and
    ALL return VOID; for a codeword all return D.  Every full node reaches the same verdict with no proximity proof.
    The light client then needs AVAILABILITY ONLY:  s = ceil(lambda / log2(1/rho)) BARE openings.

M3  WHAT v2 REMOVES, AND WHAT IT COSTS [T, arithmetic].
                          v1 (fold paths)            v2 (header-defined validity)
      committed           word + k/tau layers        the word; ONE tree
      challenges          chained, FS or [C]         NONE -- non-interactive with nothing to derive
      samples             66  (the rung)             64  = the floor, exactly
      bits / sample       15 360                     5 184
      light client        126 720 bytes              41 472 bytes            (3.06x less)
      fixed-oracle world  21 120 bytes               512 bytes = 64 symbols  -- ZERO GAP on both axes
      assumptions         binding + the program      binding
                          + FS / correlation-intr.
    In the fixed-oracle world of ns1007k, v2 meets the trivial lower bound: one symbol per sample, floor samples.

M4  WHAT v2 GIVES UP, which is exactly when v1 is still needed [D].  A v2 light client cannot tell D from VOID.
    That is harmless when the block is BYTES (void = empty, and everyone agrees on which).  It is NOT harmless when
    something else in the system speaks about the block AS A POLYNOMIAL -- a validity proof whose public input is
    the blob, an evaluation claim, a state root derived from D: then the header must pin ONE polynomial for
    parties who never reconstruct, and that is a proximity statement.  v1 is the answer there, and the rung is its
    sample count.  The prize prices exactly the blocks that are inputs to proofs.

M5  IF v1 IS NEEDED, TWO SAFE IMPROVEMENTS [T, arithmetic].  Stop folding early and read the small last layer ONCE
    per client instead of once per sample; pick the arity for that.  Best found: arity 32, two rounds, last layer
    2^10 symbols: 10 496 bits per sample and 8 192 bytes once = 94 784 bytes (25% less than 126 720).  And v1's
    reconcilers and rebuilders should already use M2's check instead of fold paths (ns1007l): fold paths are for
    light clients only.
"""
import random
from math import ceil, log2

P = (1 << 64) - (1 << 32) + 1
INV2 = (P + 1) // 2
rng = random.Random(10083)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

n, kap, ROUNDS = 64, 16, 4
W = pow(7, (P - 1) // n, P); PW = [pow(W, i, P) for i in range(n)]; IPW = [pow(x, P - 2, P) for x in PW]
def horner(coef, x):
    acc = 0
    for c in reversed(coef): acc = (acc * x + c) % P
    return acc
def evals(coef, m): return [horner(coef, PW[(i * (n // m)) % n]) for i in range(m)]
def fold(word, beta):
    m = len(word); st = n // m
    return [((word[i] + word[i + m // 2]) * INV2 + beta * ((word[i] - word[i + m // 2]) * INV2 % P * IPW[(i * st) % n] % P)) % P
            for i in range(m // 2)]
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
        s = y * pow(horner(quo, x), P - 2, P) % P
        coef = [(c + q * s) % P for c, q in zip(coef, quo)]
    return coef
def h(obj, prev=0): return pow((hash((tuple(obj), prev)) % P) + 3, 5, P)     # stand-in for a digest-derived challenge

# ================================================================================ M1
print("M1  all challenges from the first commitment: sacrifice a sibling")
def sacrifice(w, betas_known):
    """the producer's best layers when it may fix f_1(-y) AFTER seeing beta_1; betas_known[l] is what it believes."""
    target = [evals([rng.randrange(P) for _ in range(kap)], n)]
    for b in betas_known: target.append(fold(target[-1], b))
    f1 = fold(w, betas_known[0]); q = n // 4                       # honest on j < q, solved on j + q
    for j in range(q):
        y_inv = IPW[(j * 2) % n]; A = (INV2 + betas_known[1] * INV2 % P * y_inv) % P; B = (INV2 - betas_known[1] * INV2 % P * y_inv) % P
        f1[j + q] = (target[2][j] - A * f1[j]) % P * pow(B, P - 2, P) % P
    return [w, f1] + target[2:]
w = [rng.randrange(P) for _ in range(n)]                           # garbage: on no codeword
betas = [h(w, l) for l in range(ROUNDS)]                           # ALL derived from layer 0 alone
L = sacrifice(w, betas); G = verified(L, betas)
g = sorted(G); rng.shuffle(g)
check("garbage word, challenges all from the first commitment: |G| = n/2 and the last layer is constant",
      len(G) == n // 2 and G == {i for i in range(n) if i % (n // 2) < n // 4})
check("... and disjoint sets of verified symbols rebuild different data",
      interpolate([(PW[i], w[i]) for i in g[:kap]]) != interpolate([(PW[i], w[i]) for i in g[kap:2 * kap]]))
b0 = h(w, 0); guess = [b0] + [rng.randrange(P) for _ in range(ROUNDS - 1)]
L = sacrifice(w, guess)                                             # must fix f_1 before beta_1 exists
real = [b0]
for l in range(1, ROUNDS): real.append(h(L[l], real[-1]))          # chained: beta_l from the committed layer l
check("chained challenges, same producer: |G| = 0", len(verified(L, real)) == 0)

# ================================================================================ M2
print("\nM2  the header defines validity")
def header(word): return hash(tuple(word))
def full_node(word, positions, hdr):
    """positions: kappa AUTHENTICATED symbols of the committed word."""
    coef = interpolate([(PW[i], word[i]) for i in positions])
    return coef if header(evals(coef, n)) == hdr else "VOID"
data = [rng.randrange(P) for _ in range(kap)]; c = evals(data, n)
res = {tuple(r) if r != "VOID" else r for r in (full_node(c, rng.sample(range(n), kap), header(c)) for _ in range(200))}
check("codeword: every kappa-subset returns the data", res == {tuple(data)}, "200/200")
for name, word in (("corrupted (9 symbols)", [(v + (1 if i in set(range(0, 63, 7)) else 0)) % P for i, v in enumerate(c)]),
                   ("garbage", [rng.randrange(P) for _ in range(n)])):
    subsets = [rng.sample(range(n), kap) for _ in range(200)]
    verdicts = {full_node(word, s, header(word)) for s in subsets}
    polys = {tuple(interpolate([(PW[i], word[i]) for i in s])) for s in subsets}
    check(f"{name}: every full node says VOID, though their interpolants disagree", verdicts == {"VOID"},
          f"{len(polys)} distinct interpolants over 200 subsets, 1 verdict")

# ================================================================================ M3 / M5
print("\nM3  prices")
k, Lb, hb, lam = 20, 64, 256, 128
bare = k * hb + Lb
path = lambda tau, rounds: sum((k - (j + 1) * tau) * hb + (1 << tau) * Lb for j in range(rounds))
v1 = 66 * path(4, 5) // 8; v2 = ceil(lam / 2) * bare // 8
print(f"    v1 {v1} bytes   v2 {v2} bytes   ratio {v1 / v2:.2f}")
check("v1 126 720 bytes, v2 41 472 bytes, 3.06x; v2 samples = the floor 64", (v1, v2, ceil(lam / 2)) == (126720, 41472, 64) and abs(v1 / v2 - 3.06) < 0.01)
check("fixed-oracle world: v2 reads 64 symbols = 512 bytes, the trivial bound on both axes; v1 read 21 120", 64 * Lb // 8 == 512)
print("\nM5  if v1 is needed: stop early, read the last layer once")
best = None
for tau in range(1, 8):
    for rounds in range(1, k // tau + 1):
        last = k - tau * rounds                                     # log2 of the last layer
        if last < 2 or last > 12: continue
        total = 66 * path(tau, rounds) + (1 << last) * Lb
        if best is None or total < best[0]: best = (total, tau, rounds, last)
total, tau, rounds, last = best
check("best: arity 32, two rounds, last layer 2^10: 10 496 bits per sample, 94 784 bytes in all (25% less)",
      (tau, rounds, last, path(tau, rounds), total // 8) == (5, 2, 10, 10496, 94784) and abs(1 - total / 8 / v1 - 0.25) < 0.01,
      f"tau = {tau}, rounds = {rounds}, last = 2^{last}, {total // 8} bytes")

print()
print("PASS M1 M2 M3 M5" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
