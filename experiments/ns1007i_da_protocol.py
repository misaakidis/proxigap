r"""
NS1007i -- THE APPLICATION: data availability.  The protocol, its lower bounds, and a toy end-to-end run.

Runtime under 1 s.  Stdlib only.  STANDING ASSUMPTION: the program is proved -- correlated agreement
holds on mu_n down to agreement kappa + a*, with a* the exact rung (input: a* = 8193 at n = 2^20).

THE PROBLEM.  A producer encodes data (kappa symbols) as a Reed-Solomon word on mu_n, commits, and disperses
it.  LIGHT clients each spend a few samples and must be convinced that (AVAILABILITY) enough of the word is
being served for the data to be reconstructed, and (CONSISTENCY) every reconstructor obtains the same data.
FULL nodes reconstruct.  No trusted setup, no honest-full-node-within-a-timeout assumption (no fraud proofs).

THE PROTOCOL  ("every sample is a fold path").
  commit   the word and its FRI layers f_0 .. f_k (challenges beta_l public, derived from the commitment),
           one authenticated tree per layer (Merkle or the Haar-SIS node; ns1007c F2: one tree per layer).
  sample   a light client draws s uniform positions; each is answered with the symbol AND its whole fold
           path: (f_l(x_l), f_l(-x_l)) and the authentication paths at every layer, down to the last layer,
           which is read in full.  The client accepts iff every path verifies.
  rebuild  a full node collects any kappa symbols WHOSE PATHS VERIFY and interpolates: ERASURE mode, m* = kappa,
           deterministic, no coins, no error decoding (rust/crystalline/src/haar_sis.rs: reconstruct).
  accuse   a full node holding the whole word may run `audit` and name the producer's deviation exactly;
           nobody's safety depends on it.
Let G = the set of positions whose paths verify.  Clients accept with probability (|G|/n)^s, so an accepted
block has |G|/n >= 2^(-lambda/s) except with probability 2^-lambda.  CONSISTENCY needs: G lies on ONE codeword.
That is correlated agreement at agreement |G| -- so the sample count is set by HOW FAR DOWN agreement is proved:

CLAIMS (asserted).

D1  SAMPLES FOR lambda = 128, by what is proved about agreement (n = 2^20):
        rate     unique radius (1+rho)/2    Johnson sqrt(rho)    THE RUNG rho + a*/n     floor
        1/2             309                     256                   131                 128
        1/4             189                     128                    66                  64
        1/8             155                      86                    44                  43
        1/16            141                      64                    34                  32
    FLOOR [P]: a producer who serves a (rho - 1/n) fraction makes the data unrecoverable and is accepted with
    probability (rho - 1/n)^s, so s >= lambda / log2(1/rho) for ANY sampling scheme over ANY commitment.  At the
    rung the protocol is within 3 samples of it at every rate; with agreement proved only to Johnson it pays 2x.
    This is the prize's content, read as a data-availability parameter.

D2  [X] THE OBVIOUS DESIGN IS 18-66x THE FLOOR.  "Prove the word delta-close (FRI), sample plain openings, let
    the reconstructor decode errors": corrupted symbols reach the reconstructor, the threshold becomes
    m* = kappa + 2 delta n (unique decoding; kappa + delta n with a tag and unbounded decoding), and the per-sample
    soundness log2(n / m*) collapses.  Optimised over delta it costs 34x / 43x / 53x / 66x the floor at rates
    1/2 .. 1/16 (18x-31x even with information-theoretic decoding).  The optimum is NOT a better radius; it is
    to keep errors away from the reconstructor, so that m* = kappa and the full-data role stays in erasure mode.

D3  COST PER SAMPLE [T, arithmetic].  A fold path with folding arity 2^tau ("the 2^tau-ary fold is tau binary
    folds", THE_DIGITAL_PROOF item 3), n = 2^20, 64-bit symbols, 256-bit hash:  tau = 1: 51 200 bits,
    tau = 2: 25 600, tau = 4: 15 360, against 5 184 for a bare opening.  Light client at rate 1/4, tau = 4, the
    rung: 66 samples = 127 kB; at Johnson 128 samples = 246 kB.  No lower bound is claimed for the per-sample
    cost of a transparent scheme; the zero-gap statements are D1 (samples) and the full-data role.

D4  TOY END-TO-END [T], n = 64, rate 1/4, Goldilocks, three producers:
      honest        G = everything; any kappa verified symbols rebuild the data.
      corrupter     w = c + e on a set E, deeper layers folded from c.  G = { x : x, -x not in E } EXACTLY; every
                    verified symbol is a symbol of c; two full nodes with disjoint verified sets rebuild the
                    same data; a client touching E or -E rejects.
      split-brain   w = c1 on a union of mu_16-cosets, c2 on the rest, every layer stitched lineage by lineage
                    (a region NOT closed under the path's sibling relations verifies nowhere -- measured first,
                    by accident).  The last layer is read in full and must be constant, so it has to choose; it
                    chooses c1, and G = the c1 region exactly.  No verified symbol lies on c2.
    In all three, G lies on one codeword.  That this holds for EVERY producer down to |G| = kappa + a* is the
    assumption; the toy shows the mechanism, not the theorem.
"""
import random
from math import log2, ceil

P = (1 << 64) - (1 << 32) + 1
INV2 = (P + 1) // 2
rng = random.Random(10079)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

# ================================================================================ D1
lam, k = 128, 20; n20 = 1 << k; a_star = 8193
print("D1   samples for 128 bits:  rate   unique   Johnson   rung   floor")
tab = {}
for kk in (1, 2, 3, 4):
    rho = 2.0 ** -kk
    tab[kk] = (ceil(lam / -log2((1 + rho) / 2)), ceil(2 * lam / kk), ceil(lam / -log2(rho + a_star / n20)), ceil(lam / kk))
    print(f"                           1/{2 ** kk:<4d} {tab[kk][0]:6d} {tab[kk][1]:9d} {tab[kk][2]:6d} {tab[kk][3]:7d}")
check("the table", tab == {1: (309, 256, 131, 128), 2: (189, 128, 66, 64), 3: (155, 86, 44, 43), 4: (141, 64, 34, 32)})
check("rung within 3 samples of the floor; Johnson pays 2x", all(v[2] - v[3] <= 3 and v[1] == ceil(2 * lam / kk) for kk, v in tab.items()))

# ================================================================================ D2
w_bits, h_bits = 64, 256
def c_open(): return k * h_bits + w_bits
def c_path(tau):
    rounds = k // tau
    return sum(max(0, k - (j + 1) * tau) * h_bits + (1 << tau) * w_bits for j in range(rounds))
print("\nD2   the obvious design (errors reach the reconstructor), optimised over delta, in units of the floor")
ratios = {}
for kk in (1, 2, 3, 4):
    rho = 2.0 ** -kk; floor_cost = ceil(lam / kk) * c_open(); row = []
    for cls in ("unique", "info-theoretic"):
        best = None
        for i in range(1, 4000):
            d = i / 4000 * (1 - rho - a_star / n20)
            m = rho + (2 * d if cls == "unique" else d)
            if m >= 1: break
            t = ceil(lam / -log2(1 - d)); S = ceil(lam / -log2(m))
            cost = t * c_path(1) + max(0, S - t) * c_open()
            best = cost if best is None else min(best, cost)
        row.append(best / floor_cost)
    ratios[kk] = row
    print(f"       rate 1/{2 ** kk:<3d}: unique decoding {row[0]:5.1f}x     information-theoretic decoding {row[1]:5.1f}x")
check("34x / 43x / 53x / 66x with unique decoding; never below 18x", [round(ratios[kk][0]) for kk in (1, 2, 3, 4)] == [34, 43, 53, 66]
      and min(r[1] for r in ratios.values()) > 18)

# ================================================================================ D3
print("\nD3   bits per sample")
cp = {tau: c_path(tau) for tau in (1, 2, 4)}
print(f"       bare opening {c_open()}   fold path: tau=1 {cp[1]}, tau=2 {cp[2]}, tau=4 {cp[4]}")
check("51 200 / 25 600 / 15 360 against 5 184", (cp[1], cp[2], cp[4], c_open()) == (51200, 25600, 15360, 5184))
check("rate 1/4, tau = 4: 127 kB at the rung, 246 kB at Johnson", (round(66 * cp[4] / 8000), round(128 * cp[4] / 8000)) == (127, 246))

# ================================================================================ D4
n, kap = 64, 16
W = pow(7, (P - 1) // n, P)
def evals(coef, m):
    ww = pow(W, n // m, P); out = []
    for i in range(m):
        x = pow(ww, i, P); acc = 0
        for c in reversed(coef): acc = (acc * x + c) % P
        out.append(acc)
    return out
def fold(word, beta):
    m = len(word); ww = pow(W, n // m, P)
    return [((word[i] + word[i + m // 2]) * INV2 + beta * (word[i] - word[i + m // 2]) % P * INV2 % P
             * pow(pow(ww, i, P), P - 2, P)) % P for i in range(m // 2)]
ROUNDS = 4                                        # 64 -> 4 = n / kappa: the last layer of a codeword is constant
betas = [rng.randrange(P) for _ in range(ROUNDS)]
def layers_of(word):
    L = [word]
    for b in betas: L.append(fold(L[-1], b))
    return L
def verified(L):
    """G: positions of layer 0 whose whole fold path verifies; empty if the last layer is not constant."""
    if len(set(L[-1])) != 1: return set()
    G = set()
    for i in range(n):
        ok = True; idx = i
        for l in range(ROUNDS):
            m = len(L[l]); j = idx % (m // 2)
            ww = pow(W, n // m, P); x = pow(ww, j, P)
            a, b = L[l][j], L[l][j + m // 2]
            want = ((a + b) * INV2 + betas[l] * (a - b) % P * INV2 % P * pow(x, P - 2, P)) % P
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
def rebuild(word, positions): return interpolate([(pow(W, i, P), word[i]) for i in positions])

print("\nD4   toy end-to-end, n = 64, rate 1/4")
data = [rng.randrange(P) for _ in range(kap)]; c = evals(data, n)
G = verified(layers_of(c))
check("honest: every path verifies; any kappa verified symbols rebuild the data",
      len(G) == n and rebuild(c, rng.sample(sorted(G), kap)) == data)

E = set(rng.sample(range(n), 9)); w = list(c)
for i in E: w[i] = (w[i] + rng.randrange(1, P)) % P
L = layers_of(c); L[0] = w                        # corrupt layer 0, keep the deeper layers folded from c
G = verified(L); want = {i for i in range(n) if i not in E and (i + n // 2) % n not in E}
g = sorted(G); rng.shuffle(g); A, B = g[:kap], g[kap:2 * kap]
check("corrupter: G = { x : x, -x not in E } exactly, and every verified symbol is a symbol of c",
      G == want and all(w[i] == c[i] for i in G), f"|E| = {len(E)}, |G| = {len(G)}")
check("corrupter: two full nodes with DISJOINT verified sets rebuild the same data",
      not set(A) & set(B) and rebuild(w, A) == rebuild(w, B) == data)
s = 8; hits = sum(all(i in G for i in (rng.randrange(n) for _ in range(s))) for _ in range(20000))
check("corrupter: a client with s = 8 samples accepts at rate (|G|/n)^s", abs(hits / 20000 - (len(G) / n) ** s) < 0.01,
      f"{hits / 20000:.4f} against {(len(G) / n) ** s:.4f}")

data2 = [rng.randrange(P) for _ in range(kap)]; c2 = evals(data2, n)
region1 = {i for i in range(n) if i % 4 < 2}       # a union of mu_16-cosets: closed under every sibling relation of the path
w = [c[i] if i in region1 else c2[i] for i in range(n)]
L1, L2 = layers_of(c), layers_of(c2)
# the best stitch: each lineage keeps its own folds at every layer; only the LAST layer (read in full, must be
# constant) has to choose, and it chooses c1
L = [[(L1[l][j] if j % 4 < 2 else L2[l][j]) for j in range(len(L1[l]))] for l in range(ROUNDS)] + [L1[ROUNDS]]
G = verified(L)
check("split-brain: G = the c1 region exactly; no verified symbol lies on c2",
      G == region1 and all(w[i] == c[i] for i in G), f"|G| = {len(G)} of {n}")
check("split-brain: whatever a full node collects from G rebuilds c1's data, never c2's",
      rebuild(w, rng.sample(sorted(G), kap)) == data != data2)

print()
print("PASS D1 D2 D3 D4" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
