r"""
NS1007l -- SET RECONCILIATION INSIDE THE DATA-AVAILABILITY CODE: a node that already knows most of a block
           downloads the DIFFERENCE, the block's own parity symbols are the sketch, and the header is the check.

Runtime approximately 55 s.  Stdlib only.

THE SETTING.  ns1007i: a block is kappa data symbols, Reed-Solomon encoded on mu_n, committed by a header.
Encode SYSTEMATICALLY: the data are the codeword's values on the subgroup mu_kappa (a block of the fold), the
other n/kappa - 1 cosets are parity.  A node usually knows most of the block already (its mempool, the previous
state): it holds a guess D^ that differs from D in d of the kappa symbols.  Reconciliation asks for ~d symbols of
communication instead of kappa.

THE OBSERVATION.  Reconciliation IS error correction, and the code is already there.  The node forms the word
(D^ on mu_kappa) + (m parity symbols fetched from anyone): a word of the punctured code of length kappa + m with at
most d errors, all in its own guess.  It decodes, RE-COMMITS, and compares with the header.  So:
  * the parity symbols of the DA code are a RATELESS sketch: any m of them, from any peers, in any order;
  * the header makes decoding SELF-VERIFYING (deterministic, zero error): a wrong or malicious symbol can only
    cause a retry, never a wrong block -- so reconciliation needs NO fold paths and NO authentication paths,
    unlike sampling (each of b bad symbols costs two more good ones, as in any error correction);
  * the sketch is never computed or sent by anyone: it is the data the network stores anyway.

CLAIMS (asserted; toy: n = 256, kappa = 64, Goldilocks).

R1  DIFFERENCES AT KNOWN POSITIONS: m = d symbols, EXACTLY OPTIMAL [T].  (The node knows which entries it lacks.)
    Erasure mode -- kappa - d known data symbols + any d parity symbols interpolate the block: 200/200, no coins.
    Lower bound d symbols (the unknown values are d free field elements).  Zero gap.

R2  DIFFERENCES AT UNKNOWN POSITIONS: m = 2d symbols by unique decoding [T], and not fewer [T].
    m = 2d: recovered 200/200 (Berlekamp-Welch on the punctured code, then the header check).
    m = 2d - 1: an explicit ambiguity -- two blocks at distance <= d from the same word -- so no decoder that uses
    the word alone can do better; with the header as tie-break the information-theoretic bound is
    m >= d + log_p C(kappa, d), and reaching it needs decoding beyond the unique radius.

R3  RATELESS, d UNKNOWN [T].  Fetch symbols two at a time, decode with e = m/2, accept on header match.  Stops at
    m = 2d exactly in every trial, never accepts a wrong block, and with b planted bad symbols stops at
    2(d + b).

R4  THE PRICE LIST at n = 2^20, kappa = 2^18, 64-bit symbols, d = 2^10 [T, arithmetic]:
        full download                         2 097 152 bytes
        known positions   (d symbols)             8 192 bytes      = the bound
        unknown positions (2d symbols)           16 384 bytes      1.74x the bound d (64 + log2 C(kappa,d)/d) bits
        a generic difference sketch over a 64-bit universe costs the same 2d words but must be COMPUTED and SENT by a
        peer that holds the whole block; here any 2d stored symbols from any peers do.
    128x less than the block, with no new object in the protocol.

WHAT THIS DOES NOT SAY.  The node must know the symbol ALIGNMENT of what it already has (which entry of the block
each known item occupies): reconciliation of unordered sets needs a canonical order first, as in every
compact-block scheme.  Decoding here is Berlekamp-Welch, cubic, at toy size; at scale it is the syndrome decoder
of rust/diamantane restricted to the fetched positions, not built here.  The header check costs one re-commit.
"""
import random
from math import comb, log2

P = (1 << 64) - (1 << 32) + 1
rng = random.Random(10082)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

n, kap = 256, 64
STEP = n // kap
W = pow(7, (P - 1) // n, P); PW = [pow(W, i, P) for i in range(n)]
DATA_POS = [i * STEP for i in range(kap)]                    # the subgroup mu_kappa
PARITY_POS = [i for i in range(n) if i % STEP]

def horner(coef, x):
    acc = 0
    for c in reversed(coef): acc = (acc * x + c) % P
    return acc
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
def encode(data):
    """systematic: the codeword whose values on mu_kappa are the data."""
    coef = interpolate([(PW[p], v) for p, v in zip(DATA_POS, data)])
    return [horner(coef, x) for x in PW]
def header(word): return hash(tuple(word))                   # stand-in for the commitment of ns1007i/j

def solve(Mx, rows, cols):
    """Gaussian elimination mod P on an augmented matrix; free variables set to 0.  None if inconsistent."""
    piv = []; r = 0
    for c in range(cols):
        pr = next((i for i in range(r, rows) if Mx[i][c]), None)
        if pr is None: continue
        Mx[r], Mx[pr] = Mx[pr], Mx[r]
        inv = pow(Mx[r][c], P - 2, P); Mx[r] = [v * inv % P for v in Mx[r]]
        for i in range(rows):
            if i != r and Mx[i][c]:
                f = Mx[i][c]; Mx[i] = [(a - f * b) % P for a, b in zip(Mx[i], Mx[r])]
        piv.append(c); r += 1
        if r == rows: break
    if any(Mx[i][cols] for i in range(r, rows)): return None
    sol = [0] * cols
    for i, c in enumerate(piv): sol[c] = Mx[i][cols]
    return sol
def berlekamp_welch(pts, e):
    """pts = [(x, y)]; find the polynomial of degree < kap within e errors, or None."""
    nq = kap + e; rows = []
    for x, y in pts:
        xp = [1] * (nq + 1)
        for i in range(1, nq + 1): xp[i] = xp[i - 1] * x % P
        # Q(x) - y * (E_0 + .. + E_{e-1} x^{e-1}) = y * x^e
        rows.append(xp[:nq] + [(-y * xp[i]) % P for i in range(e)] + [y * xp[e] % P])
    sol = solve(rows, len(rows), nq + e)
    if sol is None: return None
    Q, E = sol[:nq], sol[nq:] + [1]
    out = [0] * kap; rem = list(Q)                           # divide Q by the monic E
    for i in range(nq - 1, e - 1, -1):
        c = rem[i]
        if i - e < kap: out[i - e] = c
        elif c: return None
        for j in range(e + 1): rem[i - e + j] = (rem[i - e + j] - c * E[j]) % P
    return None if any(rem[:e]) else out
def reconcile(guess, fetch, hdr, e):
    pts = [(PW[p], v) for p, v in zip(DATA_POS, guess)] + [(PW[p], v) for p, v in fetch]
    coef = berlekamp_welch(pts, e)
    if coef is None: return None
    word = [horner(coef, x) for x in PW]
    return [word[p] for p in DATA_POS] if header(word) == hdr else None

def instance(d):
    data = [rng.randrange(P) for _ in range(kap)]; word = encode(data)
    guess = list(data); where = rng.sample(range(kap), d)
    for i in where: guess[i] = (guess[i] + rng.randrange(1, P)) % P
    return data, word, guess, where

# ================================================================================ R1
print("R1  differences at known positions: d symbols")
ok = 0
for _ in range(200):
    d = rng.randrange(1, 17); data, word, guess, where = instance(d)
    known = [(PW[DATA_POS[i]], guess[i]) for i in range(kap) if i not in where]
    par = [(PW[p], word[p]) for p in rng.sample(PARITY_POS, d)]
    coef = interpolate(known + par); rec = [horner(coef, PW[p]) for p in DATA_POS]
    ok += rec == data
check("kappa - d known data symbols + ANY d parity symbols rebuild the block", ok == 200, f"{ok}/200")

# ================================================================================ R2
print("\nR2  differences at unknown positions: 2d symbols, and not fewer")
ok = 0
for _ in range(200):
    d = rng.randrange(1, 9); data, word, guess, _ = instance(d)
    fetch = [(p, word[p]) for p in rng.sample(PARITY_POS, 2 * d)]
    ok += reconcile(guess, fetch, header(word), d) == data
check("m = 2d: recovered, header-checked", ok == 200, f"{ok}/200")
d = 4; m = 2 * d - 1
fetch_pos = rng.sample(PARITY_POS, m)
# two blocks agreeing on the m fetched symbols and on kappa - 2d data symbols: kappa - 1 common points in all
agree_pts = [(PW[p], rng.randrange(P)) for p in DATA_POS[: kap - 2 * d]] + [(PW[p], rng.randrange(P)) for p in fetch_pos]
free = DATA_POS[kap - 2 * d:]                                 # 2d data positions where they may differ
c1 = interpolate(agree_pts + [(PW[free[0]], 1)]); c2 = interpolate(agree_pts + [(PW[free[0]], 2)])
w1 = [horner(c1, x) for x in PW]; w2 = [horner(c2, x) for x in PW]
guess = [w1[p] for p in DATA_POS]
for p in free[d:]: guess[DATA_POS.index(p)] = w2[p]           # the guess takes d of the free symbols from c2
d1 = sum(1 for i, p in enumerate(DATA_POS) if guess[i] != w1[p]); d2 = sum(1 for i, p in enumerate(DATA_POS) if guess[i] != w2[p])
check("m = 2d - 1: one guess within d of TWO blocks that agree on every fetched symbol",
      w1 != w2 and all(w1[p] == w2[p] for p in fetch_pos) and max(d1, d2) <= d, f"distances {d1} and {d2}, d = {d}")

# ================================================================================ R3
print("\nR3  rateless: d unknown, two symbols at a time")
stops = []; wrong = 0
for _ in range(60):
    d = rng.randrange(1, 7); data, word, guess, _ = instance(d)
    order = rng.sample(PARITY_POS, len(PARITY_POS)); hdr = header(word); m = 0
    while True:
        m += 2; rec = reconcile(guess, [(p, word[p]) for p in order[:m]], hdr, m // 2)
        if rec is not None: break
    wrong += rec != data; stops.append(m == 2 * d)
check("stops at m = 2d exactly, never on a wrong block", all(stops) and wrong == 0, f"{sum(stops)}/60")
stops = []
for _ in range(30):
    d, b = rng.randrange(1, 5), rng.randrange(1, 4); data, word, guess, _ = instance(d)
    order = rng.sample(PARITY_POS, len(PARITY_POS)); hdr = header(word); m = 0
    served = [(p, (word[p] + 1) % P if j < b else word[p]) for j, p in enumerate(order)]       # the first b are lies
    while True:
        m += 2; rec = reconcile(guess, served[:m], hdr, m // 2)
        if rec is not None: break
    stops.append(m == 2 * (d + b) and rec == data)
check("with b bad symbols served first: stops at 2(d + b), still the right block", all(stops), f"{sum(stops)}/30")

# ================================================================================ R4
print("\nR4  the price list, n = 2^20, kappa = 2^18, 64-bit symbols, d = 2^10")
K, d, L = 1 << 18, 1 << 10, 64
bound_bits = d * L + log2(comb(K, d))
full_b, known_b, unk_b = K * L // 8, d * L // 8, 2 * d * L // 8
print(f"    full {full_b} bytes   known positions {known_b}   unknown positions {unk_b}   bound {bound_bits / 8:.0f}")
check("2 097 152 / 8 192 / 16 384 bytes; unknown positions 1.74x the bound; 128x less than the block",
      (full_b, known_b, unk_b) == (2097152, 8192, 16384) and abs(unk_b * 8 / bound_bits - 1.74) < 0.01 and full_b // unk_b == 128,
      f"{unk_b * 8 / bound_bits:.2f}x")

print()
print("PASS R1 R2 R3 R4" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
