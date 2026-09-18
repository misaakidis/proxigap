r"""
NS1007n -- TOWARD THE INFORMATION-THEORETIC OPTIMUM: what is left of the gap in v2, and two constructions
           that close most of it.

Runtime approximately 20 s.  Stdlib only.  Prices at n = 2^20, rate 1/4, 256-bit hash.

Where v2 (ns1007m) stands against ns1007k's fixed-oracle optimum:
    light client     41 472 bytes against 512: ALL of the gap is authentication paths (81x);
    reconciliation   d symbols at known positions (zero gap), 2d at unknown ones (1.74x).

CLAIMS (asserted).

T1  THE LIGHT CLIENT'S GAP IS ONE PRODUCT, AND TWO OF ITS FACTORS WERE SET TOO HIGH [T + M].
        bytes ~ samples * (hash bits) * (path length),   samples = lambda_s / log2(1/rho).
    (a) lambda_s IS STATISTICAL.  Sample positions are the client's PRIVATE, ONLINE coins: the producer cannot grind
        against them, so the sample count needs a statistical parameter (40 is conventional), not the 128 that
        binding needs.  The hash stays at 256 bits.  64 samples -> 20.   [In v1 this split is NOT free: its
        challenges are derived from the commitment, which IS grindable, so they keep 128; its sample count does not.]
    (b) ONE MULTIPROOF, not s paths: the sampled leaves share the top of the tree.  Measured over 2000 draws:
        20 leaves in a tree of depth 20 need 297 sibling hashes on average against 400 (-26%); 64 leaves, 839 against 1280.
    (c) rate is the remaining dial: samples fall as 1/log2(1/rho), storage grows as 1/rho.
        Together, rate 1/4:   41 472  ->  12 960 (a)  ->  ~9 650 bytes (a + b);  rate 1/16: ~5 150 bytes.
    What is NOT claimed: a lower bound for authenticating s symbols under a hash assumption.  An algebraic
    commitment with one constant-size aggregated opening would bring the client to ~ s symbols + one group element,
    i.e. to the fixed-oracle optimum, at the price of a trusted setup and a non-post-quantum assumption; and the
    linear (Ajtai) commitment does NOT aggregate for free -- the remainder C - sum_S A_i bits(w_i) is an unproved
    short preimage, fence F1 again.

T2  RECONCILIATION AT UNKNOWN POSITIONS: THE SHADOW CODE [T].  Commit, in the same header, a second systematic
    Reed-Solomon word over a SMALL field F_q whose data symbols are b-bit TAGS of the block's symbols.  A
    reconciling node (i) corrects its own tag word with 2d tag-parity symbols (2 d b bits, unique decoding),
    (ii) reads off WHERE its guess is wrong, (iii) is now in the known-positions case: d data-parity symbols,
    erasure mode, (iv) re-commits and compares with the header.  Toy (kappa = 64, q = 12 289, d <= 8): 300/300, every
    accepted block correct; a tag collision (probability ~ d/q) can only hide a difference, which the header check
    then catches -- fall back to 2d.
        cost  d (L + 2b)  bits   against the bound   d (L + log2 C(kappa,d)/d):
        L = 64 bits   (b = 23):   110 d  against  73.4 d   -> 1.50x   (was 1.74x)
        L = 512 bytes (b = 23):  4142 d  against  4105 d   -> 1.009x
    With chunk-sized symbols -- the realistic case -- reconciliation is within 1% of the information-theoretic bound,
    by unique decoding only, and every symbol used is still one the network stores anyway.

T3  WHAT REMAINS [D].  Light client: the authentication of s symbols (a compressing object; section 17's rule).
    Reconciliation: 2b - log2 C(kappa,d)/d ~ 37 bits per difference, the price of finding positions by UNIQUE decoding
    of the tag word; list decoding of the tag word with the header as tie-break would halve it.  Both residues are
    lower-order in L.
"""
import random
from math import ceil, log2, comb

rng = random.Random(10084)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

# ================================================================================ T1
print("T1  the light client")
k, Lb, hb = 20, 64, 256
def multiproof_hashes(s, depth):
    """sibling hashes needed to authenticate s distinct random leaves of a complete binary tree."""
    live = set(rng.sample(range(1 << depth), s)); total = 0
    for _ in range(depth):
        total += sum(1 for v in live if (v ^ 1) not in live)
        live = {v >> 1 for v in live}
    return total
avg = {s: sum(multiproof_hashes(s, k) for _ in range(2000)) / 2000 for s in (20, 64, 10)}
print(f"    multiproof sibling hashes (depth 20): 20 leaves {avg[20]:.1f} / 400    64 leaves {avg[64]:.1f} / 1280")
check("multiproof: ~297 hashes for 20 leaves (-26%), ~839 for 64 (-34%)", abs(avg[20] - 297) < 3 and abs(avg[64] - 839) < 5)
s128, s40 = ceil(128 / 2), ceil(40 / 2)
base = s128 * (k * hb + Lb) // 8; a = s40 * (k * hb + Lb) // 8; ab = round((avg[20] * hb + s40 * Lb) / 8)
r16 = round((avg[10] * hb + 10 * Lb) / 8)
print(f"    rate 1/4: {base} -> {a} (statistical sample count) -> {ab} (one multiproof);  rate 1/16: {r16}")
check("41 472 -> 12 960 -> ~9 650 bytes at rate 1/4; ~5 150 at rate 1/16",
      (base, a) == (41472, 12960) and abs(ab - 9650) < 120 and abs(r16 - 5150) < 120)

# ================================================================================ T2
print("\nT2  the shadow code")
class RS:
    """systematic Reed-Solomon on mu_n over F_p, data on the subgroup mu_kappa."""
    def __init__(self, p, gen, n, kap):
        self.p, self.n, self.kap = p, n, kap
        w = pow(gen, (p - 1) // n, p); self.X = [pow(w, i, p) for i in range(n)]
        assert len(set(self.X)) == n
        self.data_pos = [i * (n // kap) for i in range(kap)]; self.parity_pos = [i for i in range(n) if i % (n // kap)]
    def horner(self, c, x):
        acc = 0
        for t in reversed(c): acc = (acc * x + t) % self.p
        return acc
    def interpolate(self, pts):
        p = self.p; m = len(pts); master = [1] + [0] * m
        for j, (x, _) in enumerate(pts):
            for i in range(j, -1, -1):
                t = master[i]; master[i + 1] = (master[i + 1] + t) % p; master[i] = (-t * x) % p
        coef = [0] * m
        for x, y in pts:
            quo = [0] * m; carry = 0
            for i in range(m - 1, -1, -1):
                carry = (master[i + 1] + carry * x) % p; quo[i] = carry
            s = y * pow(self.horner(quo, x), p - 2, p) % p
            coef = [(c + q * s) % p for c, q in zip(coef, quo)]
        return coef
    def encode(self, data):
        c = self.interpolate([(self.X[i], v) for i, v in zip(self.data_pos, data)]); return [self.horner(c, x) for x in self.X]
    def welch(self, pts, e):
        p = self.p; nq = self.kap + e; rows = []
        for x, y in pts:
            xp = [1] * (nq + 1)
            for i in range(1, nq + 1): xp[i] = xp[i - 1] * x % p
            rows.append(xp[:nq] + [(-y * xp[i]) % p for i in range(e)] + [y * xp[e] % p])
        cols = nq + e; piv = []; r = 0
        for c in range(cols):
            pr = next((i for i in range(r, len(rows)) if rows[i][c]), None)
            if pr is None: continue
            rows[r], rows[pr] = rows[pr], rows[r]
            inv = pow(rows[r][c], p - 2, p); rows[r] = [v * inv % p for v in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c]:
                    f = rows[i][c]; rows[i] = [(u - f * v) % p for u, v in zip(rows[i], rows[r])]
            piv.append(c); r += 1
            if r == len(rows): break
        if any(rows[i][cols] for i in range(r, len(rows))): return None
        sol = [0] * cols
        for i, c in enumerate(piv): sol[c] = rows[i][cols]
        Q, E = sol[:nq], sol[nq:] + [1]; out = [0] * self.kap; rem = list(Q)
        for i in range(nq - 1, e - 1, -1):
            c = rem[i]
            if i - e < self.kap: out[i - e] = c
            elif c: return None
            for j in range(e + 1): rem[i - e + j] = (rem[i - e + j] - c * E[j]) % p
        return None if any(rem[:e]) else out

P = (1 << 64) - (1 << 32) + 1; Q = 12289
big = RS(P, 7, 256, 64); small = RS(Q, 11, 256, 64)
tag = lambda v: (v * 0x9E3779B97F4A7C15 >> 17) % Q                # a public b-bit tag of a symbol
ok = wrong = used_symbols = trials = 0
for _ in range(300):
    d = rng.randrange(1, 9); data = [rng.randrange(P) for _ in range(64)]
    word = big.encode(data); tword = small.encode([tag(v) for v in data]); hdr = hash((tuple(word), tuple(tword)))
    guess = list(data)
    for i in rng.sample(range(64), d): guess[i] = (guess[i] + rng.randrange(1, P)) % P
    # (i) correct the tag word of the guess with 2d tag-parity symbols
    tpar = rng.sample(small.parity_pos, 2 * d)
    tc = small.welch([(small.X[p], tag(v)) for p, v in zip(small.data_pos, guess)] + [(small.X[p], tword[p]) for p in tpar], d)
    if tc is None: continue
    true_tags = [small.horner(tc, small.X[p]) for p in small.data_pos]
    where = [i for i in range(64) if tag(guess[i]) != true_tags[i]]             # (ii) the positions
    par = rng.sample(big.parity_pos, len(where))                                # (iii) erasure mode
    coef = big.interpolate([(big.X[big.data_pos[i]], guess[i]) for i in range(64) if i not in where] + [(big.X[p], word[p]) for p in par])
    rec_word = [big.horner(coef, x) for x in big.X]
    if hash((tuple(rec_word), tuple(small.encode([tag(rec_word[p]) for p in big.data_pos])))) == hdr:      # (iv) the header
        ok += 1; wrong += [rec_word[p] for p in big.data_pos] != data
check("tags corrected with 2d small symbols -> positions -> d data symbols -> header match", ok == 300 and wrong == 0, f"{ok}/300, wrong blocks accepted: {wrong}")

K, d, b = 1 << 18, 1 << 10, 23
per_pos = log2(comb(K, d)) / d
for L, want_old, want_new in ((64, 1.74, 1.50), (4096, 2.00, 1.009)):
    bound = L + per_pos; old = 2 * L / bound; new = (L + 2 * b) / bound
    print(f"    L = {L:4d} bits: unique decoding {old:.3f}x   shadow code {new:.3f}x   (bound {bound:.1f} bits per difference)")
    check(f"L = {L}: {want_new}x the bound", abs(new - want_new) < 0.005 and abs(old - want_old) < 0.01)
check("the residue is 2b - log2 C(kappa,d)/d ~ 37 bits per difference, independent of L", abs(2 * b - per_pos - 36.6) < 0.5, f"{2 * b - per_pos:.1f}")

print()
print("PASS T1 T2" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
