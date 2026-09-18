r"""
NS1007e -- PARAMETERS FOR THE LANE'S THREE SIS INSTANCES: the lattice side (recorded from the
           lattice estimator) and the combinatorial side (computed here), and what they decide.

Runtime under 1 s.  Stdlib only.

THE INSTANCES.  n = ring degree N (one ring element of output, module rank 1), modulus q,
infinity-norm bound B on a solution, m = number of key columns.
  PATH      collision in a Haar-SIS node (ns1007a/b): B = 1 (difference of two binary inputs),
            m = 2 * ceil(log2 q) * N + 64   (two labels and a one-word odd part).
  PATH q=p  the same with the hash modulus equal to the Goldilocks prime: m = 128 N + 64.
  ARX ROWS  false accept of M z = 0 (ns1007d): B = 3, m = (rows) * (row length) -- for one ChaCha20
            block 976 * 64 = 62 464 columns, and it GROWS with the trace.

TWO ATTACK FAMILIES, and they bind in different regimes.

(L) LATTICE REDUCTION.  Numbers below are RECORDED, not computed here: lattice-estimator
    (github.com/malb/lattice-estimator, commit 53da5982, 2026-08-19) under Sage 10.9,
    SIS.estimate(SIS.Parameters(n, q, length_bound=B, m, norm=oo)), cost models MATZOV, ADPS16 classical
    (0.292 beta) and ADPS16 quantum (0.265 beta).  Scratch scripts est3.py / est4.py, this session.
    Calibration run in the same session: schemes.Dilithium3_MSIS_WkUnf -> 2^211.5 (MATZOV), beta = 638.
    The estimator was NOT stable for m >> n (it returned infinity or non-monotone values at m = 8192 and
    16384); more columns never hurt an attacker, so the value taken is the MINIMUM over the m scanned.

(W) GENERALIZED BIRTHDAY (Wagner's k-tree), computed here.  With L = N log2 q output bits and 2^j lists,
    each built from floor(m / 2^j) columns with (2B+1) choices per column, lists of size 2^s with
    s = min(available, L/(1+j)), and short lists paid for by repetition:
        log2 cost(j) = j + s + max(0, L - (j+1) s),          minimised over j.
    For SWIFFT (n, m, q) = (64, 1024, 257) the lists are just short (3^64 < 2^102.5) and the model gives
    2^110.6 against the published 2^106: at that boundary the model FAVOURS THE DEFENDER by about 4 bits.
    Away from the boundary (all path shapes below have room) it is the plain k-tree figure.  These are
    estimates of the right size, not lower bounds.  As m grows the cost falls to about 2 sqrt(L) bits.

CLAIMS (asserted: the (W) arithmetic, and the decisions drawn from the two tables).

P1  (q, N) = (257, 64) -- the shape used in ns1007a-d and in rust/crystalline/src/haar_sis.rs -- is NOT
    a 128-bit instance: (W) gives 2^106.4, below the lattice figure 2^114.5 (quantum core-SVP).  It is
    SWIFFT's level for SWIFFT's reason.  The crate's constants are a shape and stay labelled so.

P2  THE PATH IS PRICED BY L = N log2 q, and (W) binds before (L) up to L ~ 1000.  128 bits from (W) needs
    L >= 620.  At N = 64: q = 1153 (L = 651, label 704 bits) gives (W) 2^134.2, (L) 2^169.3 quantum core-SVP.
    At q = 257: N = 128 (L = 1025, label 1152 bits) gives (W) 2^209, (L) 2^275.
    With q = p (Goldilocks): N = 8 is L = 512 -- again 2^106; N = 16 (L = 1024, label 1024 bits) gives
    (W) 2^208.8, (L) 2^253.  The F_p-linear variant costs a 1024-bit label for its in-circuit linearity.

P3  THE ARX ROW INSTANCE IS PRICED BY ITS COLUMN COUNT, which grows with the trace, and (W) is what
    grows with it.  [X] of ns1007d's shape: at N = 64 one ChaCha20 block is broken at 2^51.4 (floor 2^44; 128 bits
    only below 2^10 columns, sixteen rows).  N = 256 (L = 2050, the equation 2304 bits) holds 2^213.9 at one block but
    falls below 2^128 past 2^23 columns -- about 130 blocks; lattice there 2^190.8 (quantum core-SVP).
    N = 512 (4608 bits) stays above 2^128 for every m up to 2^59.  The floor as m grows is ~ 2 sqrt(L) bits,
    so "one equation for the whole trace" costs L >= 4096 output bits, or re-keying per segment of the trace.

P4  COST OF AN OPENING at the first 128-bit shape, (q, N) = (1153, 64), n = 2^20: 64 + 704 = 768 bits per
    level, 14 720 bits in all, 2.84x a 256-bit Merkle path (was 2.37x at the toy shape).

WHAT THIS DOES NOT SAY.  Ring structure is ignored on both sides, as is standard (no attack on Ring-SIS over
power-of-two cyclotomics is known to beat the unstructured estimate, and none is excluded here).  The
structured row keys contemplated in the note (A_t = G^t A) are a DIFFERENT assumption and are not assessed.
Nothing here is a security proof; it is the parameter arithmetic the lane's fences asked for.
"""
from math import log2, floor, ceil

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

def wagner(N, q, B, m):
    """(log2 cost, j) of the k-tree with 2^j lists of size 2^s, s = min(available, L/(1+j));
       short lists are paid for by 2^(L - (j+1)s) repetitions."""
    L = N * log2(q); best = None
    for j in range(1, 60):
        cols = floor(m / 2 ** j)
        if cols < 1: break
        s = min(cols * log2(2 * B + 1), L / (1 + j))
        c = j + s + max(0.0, L - (j + 1) * s)
        if best is None or c < best[0]: best = (c, j)
    return best

P = (1 << 64) - (1 << 32) + 1
def m_path(N, q): return 2 * ceil(log2(q)) * N + 64

# ---- (L) recorded from the lattice estimator: (MATZOV, core-SVP classical, core-SVP quantum) ----
LATTICE = {
    ("swifft", 64, 257):   (159.6, 131.3, 121.0),
    ("path", 64, 257):     (154.6, 126.1, 114.5),
    ("path", 64, 769):     (183.5, 171.7, 155.8),
    ("path", 64, 1153):    (189.0, 186.6, 169.3),
    ("path", 64, 12289):   (247.9, 205.7, 187.0),
    ("path", 64, 65537):   (284.6, 242.7, 220.2),
    ("path", 128, 257):    (285.3, 303.1, 275.1),
    ("path", 256, 257):    (588.8, 567.4, 514.9),
    ("path", 8, P):        (151.6, 139.6, 126.7),
    ("path", 16, P):       (288.3, 279.2, 253.3),
    ("path", 32, P):       (588.8, 560.1, 508.3),
    ("arx", 128, 257):     (127.4, 105.7, 95.9),      # min over m in {1024, 2048, 4096}
    ("arx", 256, 257):     (215.0, 210.2, 190.8),     # min over m in {1024 .. 8192}; m = 512 has no short solution yet
    ("arx", 128, 12289):   (203.5, 204.4, 185.5),
}

print("(W) calibration")
w = wagner(64, 257, 1, 1024)
check("SWIFFT (64, 1024, 257): model 2^110.6 at 16 lists, published 2^106 -- about 4 bits kind to the defender at the boundary",
      abs(w[0] - 110.6) < 0.1 and w[1] == 4, f"2^{w[0]:.1f}")

print("\nPATH:   N      q   L=Nlog2q  label bits     m    (W) k-tree     (L) MATZOV / coreSVP-c / coreSVP-q")
table = {}
for N, q in ((64, 257), (64, 769), (64, 1153), (64, 12289), (64, 65537), (128, 257), (256, 257), (8, P), (16, P), (32, P)):
    m = m_path(N, q); w = wagner(N, q, 1, m); lat = LATTICE[("path", N, q)]
    table[(N, q)] = (w[0], lat)
    qs = "p" if q == P else str(q)
    print(f"      {N:4d} {qs:>6s}   {N * log2(q):8.1f}  {N * ceil(log2(q)):10d}  {m:5d}    2^{w[0]:6.1f} (j={w[1]})   2^{lat[0]:.1f} / 2^{lat[1]:.1f} / 2^{lat[2]:.1f}")

sec = lambda N, q: min(table[(N, q)][0], table[(N, q)][1][2])
print("\nP1")
check("(257, 64): (W) 2^106.4 < (L) 2^114.5 < 2^128 -- the crate's shape is not a 128-bit instance",
      abs(table[(64, 257)][0] - 106.4) < 0.5 and table[(64, 257)][0] < table[(64, 257)][1][2] < 128)
print("\nP2")
check("(W) binds before (L) at every path shape with L <= 1100",
      all(v[0] < v[1][2] for (N, q), v in table.items() if N * log2(q) <= 1100))
Lmin = next(L for L in range(400, 1200) if wagner(1, 2 ** L, 1, 2 * L + 64)[0] >= 128)
check("128 bits from (W) needs L >= 620", 615 <= Lmin <= 625, f"L = {Lmin}")
check("(1153, 64): (W) 2^134.2, label 704 bits -- the first 128-bit shape at N = 64",
      abs(table[(64, 1153)][0] - 134.2) < 0.5 and sec(64, 1153) >= 128 and sec(64, 769) < 128 and 64 * ceil(log2(1153)) == 704)
check("(257, 128): (W) 2^209; q = p: N = 8 is 2^106 again, N = 16 gives (W) 2^208.8 with a 1024-bit label",
      abs(table[(128, 257)][0] - 209.0) < 0.5 and table[(8, P)][0] < 110 and abs(table[(16, P)][0] - 208.8) < 0.5)

print("\nP3   ARX rows, B = 3, q = 257:  log2 cost of (W) against log2 columns")
es = (15.93, 20, 23, 25, 30, 40, 59)
print("         N   L bits   " + "  ".join(f"m=2^{e:<5}" for e in es) + "   last log2 m with >= 128")
last = {}
for N in (64, 128, 256, 512):
    last[N] = max((e for e in range(8, 60) if wagner(N, 257, 3, 2 ** e)[0] >= 128), default=None)
    print(f"      {N:4d}   {N * log2(257):6.0f}   " + "  ".join(f"{wagner(N, 257, 3, int(2 ** e))[0]:7.1f} " for e in es) + f"   {last[N]}")
check("N = 64: one ChaCha20 block broken at 2^51.4; 128 bits only below 2^10 columns (16 rows)",
      abs(wagner(64, 257, 3, 62464)[0] - 51.4) < 0.5 and last[64] == 9)
check("N = 256: 2^213.9 at one block, >= 2^128 up to 2^23 columns (~130 blocks) and not beyond; lattice 2^190.8",
      abs(wagner(256, 257, 3, 62464)[0] - 213.9) < 0.5 and last[256] == 23 and 120 < 2 ** 23 / 62464 < 140
      and LATTICE[("arx", 256, 257)][2] >= 128 > LATTICE[("arx", 128, 257)][2])
check("N = 512: >= 2^128 for every m up to 2^59; the floor is about 2 sqrt(L)",
      last[512] == 59 and abs(2 * (512 * log2(257)) ** 0.5 - 128.0) < 1.0)

print("\nP4")
per = 64 + 704; total = 64 + 20 * 64 + 19 * 704
check("(1153, 64) at n = 2^20: 768 bits/level, 14 720 bits, 2.84x Merkle", (per, total) == (768, 14720) and abs(total / 5184 - 2.84) < 0.01,
      f"{total / 5184:.2f}x")

print()
print("PASS P1 P2 P3 P4" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
