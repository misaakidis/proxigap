r"""
NS1007o -- AGAINST ETHEREUM'S DATA AVAILABILITY SAMPLING (PeerDAS, EIP-7594): the same numbers on both sides.

Runtime approximately 10 s.  Stdlib only.

ETHEREUM'S PARAMETERS.  Read on 2026-09-19 from ethereum/consensus-specs (master), specs/fulu/das-core.md:
FIELD_ELEMENTS_PER_CELL = 64, FIELD_ELEMENTS_PER_EXT_BLOB = 2 * FIELD_ELEMENTS_PER_BLOB (rate 1/2),
NUMBER_OF_COLUMNS = 128, SAMPLES_PER_SLOT = 8, CUSTODY_REQUIREMENT = 4, reconstruction from 50%+ of the columns.
From memory, not re-read: a blob is 4096 field elements of 32 bytes (131 072 bytes); commitments and cell proofs
are 48-byte KZG group elements; a SAMPLE IS A COLUMN -- one cell of every blob in the block.

THE COMPARISON BLOCK.  16 blobs = 2 MiB of data.  Ours: kappa = 2^18 symbols of 64 bits, rate 1/2, n = 2^19, 256-bit
Merkle; v2 = header-defined validity (ns1007m), v1 = fold paths at the rung (ns1007i/m).  lambda_s = statistical
parameter of the sampling.  STANDING ASSUMPTION for v1's rung only; the rung fraction a*/n = 0.0078 is carried
over from the n = 2^20 figure and is an INPUT.

CLAIMS (asserted).

E1  PER-NODE SOUNDNESS OF 8 COLUMNS OF 128 [T].  A producer withholding 65 columns (one more than half) is accepted
    by one node with probability C(63,8)/C(128,8) = 2^-8.5.  That is by design: PeerDAS's security is COLLECTIVE
    (many nodes, validator custody), not per node.  Per-node 2^-40 would take 32 columns -- 25% of the extended data.
    THE GRANULARITY IS THE LIMIT: with 128 units a sample costs 1/128 of the block whatever the proof system.

E2  BYTES PER NODE PER BLOCK, 16 blobs [T + M].
        PeerDAS, 8 columns                     268 288 bytes     per-node 2^-8.5
        PeerDAS, 32 columns                  1 073 152 bytes     per-node 2^-40
        ours v2, 9 samples                     ~ 4 400 bytes     per-node 2^-9       (bytes-only blocks)
        ours v2, 40 samples                   ~ 16 700 bytes     per-node 2^-40
        ours v1, 41 fold paths (the rung)       55 264 bytes     per-node 2^-40      (the block is a polynomial)
        ours v1, 80 fold paths (Johnson)       103 936 bytes     per-node 2^-40
    At equal per-node soundness: v2 ~60x fewer bytes, v1 at the rung 19x, v1 at Johnson 10x.

E3  WHAT ETHEREUM BUYS WITH KZG, PRICED [T].  Authentication per sample that ALSO pins the block to one polynomial:
        KZG cell proof      384 bits, for a 2 048-byte cell: 2.3% overhead, and no invalid encoding can exist;
        Merkle path       4 864 bits: authenticates, pins nothing (v2: validity is decided by whoever re-commits);
        fold path         9 984 bits: authenticates AND pins the polynomial (v1), 26x the KZG proof.
    Ethereum NEEDS the polynomial -- rollups open blobs at a point through the point-evaluation precompile -- so by
    ns1007m's rule its transparent, post-quantum counterpart is v1, not v2.  There the prize is the sample count:
    41 paths against 80, 55 kB against 104 kB per node per block.

WHAT THE NUMBERS DO NOT SAY.  (i) NETWORKING.  PeerDAS samples by gossip SUBNETS: a column is a topic, sampling is a
subscription, nothing is requested from anyone and nothing reveals what a node samples.  Point samples need
request/response to peers that hold those symbols -- the peer-sampling design Ethereum deliberately deferred.  The
byte counts above ignore that, and it is the real obstacle.  (ii) TRUST AND LIFETIME.  KZG: a one-of-N trusted
setup and a pairing assumption, not post-quantum; ours: a collision-resistant hash (v2), plus the program (v1).
(iii) PRODUCER COST is not measured here: cell proofs are heavy enough that EIP-7594 moved them to the transaction
sender; a Merkle tree over an NTT is not.  (iv) Ethereum's reconciliation is already near-optimal at ITS
granularity: a blob arrives whole in a transaction, so "fetch the blobs you already have from the mempool" is the
known-positions case of ns1007l; symbol-level reconciliation matters for block data that is not atomic blobs.
"""
import random
from math import comb, log2, ceil

rng = random.Random(10085)
fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

COLS, SAMPLES, CELL, PROOF, BLOBS = 128, 8, 64 * 32, 48, 16
fp = lambda c: comb(COLS // 2 - 1, c) / comb(COLS, c)               # 65 columns withheld, c sampled, all available
print("E1  per-node soundness of column sampling")
c40 = next(c for c in range(1, 64) if fp(c) <= 2.0 ** -40)
print(f"    8 columns: 2^{log2(fp(SAMPLES)):.1f}     columns for 2^-40: {c40} ({100 * c40 / COLS:.0f}% of the extended data)")
check("C(63,8)/C(128,8) = 2^-8.5; 32 columns for 2^-40", abs(log2(fp(8)) + 8.5) < 0.05 and c40 == 32)

print("\nE2  bytes per node per block, 16 blobs = 2 MiB")
pd = lambda c: c * BLOBS * (CELL + PROOF)
k, Lb, hb, a_frac = 19, 64, 256, 8193 / (1 << 20)
def multiproof(s, depth, trials=1500):
    tot = 0
    for _ in range(trials):
        live = set(rng.sample(range(1 << depth), s))
        for _ in range(depth):
            tot += sum(1 for v in live if (v ^ 1) not in live); live = {v >> 1 for v in live}
    return tot / trials
v2 = lambda s: round((multiproof(s, k) * hb + s * Lb) / 8)
path = lambda tau, rounds: sum((k - (j + 1) * tau) * hb + (1 << tau) * Lb for j in range(rounds))
s_rung, s_john = ceil(40 / -log2(0.5 + a_frac)), ceil(40 / 0.5)
v1 = lambda s: (s * path(5, 2) + (1 << (k - 10)) * Lb) // 8
rows = [("PeerDAS, 8 columns", pd(8)), ("PeerDAS, 32 columns", pd(32)), ("ours v2, 9 samples", v2(9)), ("ours v2, 40 samples", v2(40)),
        (f"ours v1, {s_rung} fold paths (rung)", v1(s_rung)), (f"ours v1, {s_john} fold paths (Johnson)", v1(s_john))]
for name, b in rows: print(f"    {name:36s} {b:10d} bytes")
R = dict(rows)
check("PeerDAS 268 288 and 1 073 152 bytes", (pd(8), pd(32)) == (268288, 1073152))
check("v2 ~4 400 bytes at 9 samples, ~16 700 at 40", abs(R["ours v2, 9 samples"] - 4400) < 150 and abs(R["ours v2, 40 samples"] - 16700) < 300)
check("v1: 41 paths = 55 264 bytes at the rung, 80 paths = 103 936 at Johnson", (s_rung, s_john, v1(s_rung), v1(s_john)) == (41, 80, 55264, 103936))
check("equal per-node soundness: v2 ~60x fewer bytes, v1 at the rung 19x, v1 at Johnson 10x",
      55 < pd(8) / R["ours v2, 9 samples"] < 66 and 60 < pd(32) / R["ours v2, 40 samples"] < 68
      and round(pd(32) / v1(s_rung)) == 19 and round(pd(32) / v1(s_john)) == 10)

print("\nE3  authentication per sample")
print(f"    KZG cell proof {PROOF * 8} bits ({100 * PROOF / CELL:.1f}% of a cell)   Merkle path {k * hb} bits   fold path {path(5, 2)} bits")
check("384 / 4 864 / 9 984 bits; the fold path is 26x the KZG proof", (PROOF * 8, k * hb, path(5, 2)) == (384, 4864, 9984) and path(5, 2) // (PROOF * 8) == 26)

print()
print("PASS E1 E2 E3" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
