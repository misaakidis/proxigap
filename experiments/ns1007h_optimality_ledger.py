r"""
NS1007h -- THE OPTIMALITY LEDGER: the query term of a proximity test at the three radii, and the
           resources at which the lane's protocols meet a proved lower bound.

Runtime under 1 s.  Stdlib only.  STANDING ASSUMPTION of the lane: the program is proved, so the
proximity-gap radius is delta* = 1 - rho - a*/n with a* the exact rung.  At the prize point n = 2^20 the
rung figure used is a* = 8193 (notes/HANDOFF_20260918.md section 1, "the claimed 8193"); it is an input.

CLAIMS (arithmetic, asserted).

O1  QUERIES FOR 128 BITS from the query term (1 - delta)^t alone, t = ceil(128 / -log2(1 - delta)):
        rate    unique (1-rho)/2    Johnson 1 - sqrt(rho)    delta* (a* = 8193, n = 2^20)    floor 128/log2(1/rho)
        1/2          309                  256                       131                            128
        1/4          189                  128                        66                             64
        1/8          155                   86                        44                             43
        1/16         141                   64                        34                             32
    The floor is a LOWER BOUND for any test that accepts every word within delta of the code with delta < 1 - rho
    (an MDS code has words at distance ~ 1 - rho from it and none farther than that matters): per query a
    proximity test extracts at most log2(1/rho) bits.  At delta* the count is within 3 queries of the floor at every
    rate; the Johnson radius pays 2x.  What the program adds to "capacity is conjectured" is that a* is EXACT:
    the slack is a*/n, a known number, not a proof artefact.

O2  THE LEDGER (each line: resource, lower bound and where it is proved, protocol meeting it, gap).  Printed.
    Optimal, with zero gap: full-data bits read (P + C = H), coins of the full-data role (0), unique-decoding
    radius, queries per bit of soundness at delta* (gap a*/n).  NOT optimal, and not certifiable: every
    compressing object -- the path is 2.84x a Merkle path, and a Merkle path itself is only optimal against the
    birthday bound relative to an unproved hash.  Optimality is a theorem where nothing compresses, and a
    comparison with the best known attack where something does.
"""
from math import log2, ceil

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

n, a_star, lam = 1 << 20, 8193, 128
q = lambda delta: ceil(lam / -log2(1 - delta))
print("O1   rate    unique   Johnson   delta*   floor")
rows = {}
for k in (1, 2, 3, 4):
    rho = 2.0 ** -k
    rows[k] = (q((1 - rho) / 2), ceil(2 * lam / k), q(1 - rho - a_star / n), ceil(lam / k))   # Johnson: -log2 sqrt(rho) = k/2, exactly
    print(f"     1/{2 ** k:<4d} {rows[k][0]:7d} {rows[k][1]:9d} {rows[k][2]:8d} {rows[k][3]:7d}")
check("the table of the docstring", rows == {1: (309, 256, 131, 128), 2: (189, 128, 66, 64), 3: (155, 86, 44, 43), 4: (141, 64, 34, 32)})
check("delta* is within 3 queries of the floor at every rate; Johnson pays 2x", all(r[2] - r[3] <= 3 and r[1] == ceil(2 * lam / k) for k, r in rows.items()))

print("\nO2   the ledger")
L = [
 ("full-data role: bits read",      "P + C >= H  [P] CRYSTALLINE_IT_LIMIT (L)",          "crystalline opening at an odd leaf", "0 (bit for bit)"),
 ("full-data role: coins",          ">= 0",                                               "reconstruct / audit (haar_sis.rs)",  "0"),
 ("full-data role: error",          ">= 0",                                               "deterministic, exact",               "0"),
 ("decoding radius, unique",        "(n - kappa)/2  [P] MDS",                             "audit: Berlekamp-Massey on the high spectrum", "0"),
 ("light role: queries per 128 bits", "128 / log2(1/rho)  [P] MDS + acceptance within delta", "FRI at delta* (given the program)", "a*/n  (<= 3 queries)"),
 ("light role: coins",              "> 0 for any succinct test  [P] F3 + ns1007c F4",     "FRI challenges",                     "not quantified"),
 ("batching rows",                  "coin-free: L >= 4096 bits [M model] ns1007e",        "random batch, 128 bits (ns1007f)",   "n/a: coins dominate"),
 ("commitment path, bits/level",    "2 lambda = 256 (birthday, generic)",                 "Haar-SIS 768; Merkle 256",           "2.84x; Merkle 0 vs an UNPROVED hash"),
 ("commitment: assumption",         "find-hardness unavoidable  [P] F2 (compression)",    "ROM or Ring-SIS",                    "a choice, not a gap"),
]
for r in L: print("    %-34s | %-52s | %-46s | %s" % r)
check("the zero-gap lines are exactly the non-compressing ones", sum(1 for r in L if r[3].startswith("0")) == 4)

print()
print("PASS O1 O2" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
