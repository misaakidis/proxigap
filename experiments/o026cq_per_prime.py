"""O026 §107 — the residue per prime, at the arena rank L = (1/2) log2 p (R631), decided exactly where it can be.

(a) BabyBear (2^31 - 2^27 + 1) and KoalaBear (2^31 - 2^24 + 1), rank 16 (conductor 32), the arena at 31-bit fields:
    all 3^16 ternary vectors enumerated — NO TIV.  Minkowski does not certify (p^{2/L} = 14.6 < 16); the exhaustive
    enumeration does.  Rank 8 likewise (and Minkowski-certified).  [T]
(b) Goldilocks (2^64 - 2^32 + 1): 2 has order 192 and 8^32 = -1, so mu_64 = <8> and the conductor-64 domain is the
    powers of 8: a TIV at rank 32 (the arena at 64-bit fields) is a signed base-8 representation, digits in {-1,0,1}, of a
    multiple of p.  Meet-in-the-middle over 3^16 x 3^16 decides it exactly (see the transcript in the note).  [T]
(c) 256-bit fields (Stark252, BN254, BLS12-381), rank 128: mu_256 has no element of small height (minimum ~2^191 to
    2^242 of ~2^253), 2 has large order; no digit structure; 3^128 out of reach: OPEN.  [C]
"""
import numpy as np, math, random, time
random.seed(1)
def order_elem(N, p):
    while True:
        a = random.randrange(2, p); g = pow(a, (p-1)//N, p)
        if pow(g, N//2, p) != 1: return g
def ternary_values_mod(coeffs, p):
    vals = np.zeros(1, dtype=np.uint64); P = np.uint64(p)
    for c in coeffs:
        c = np.uint64(c % p); mc = np.uint64((p - c) % p)
        a = vals; plus = np.where(a >= P-c, a-(P-c), a+c); minus = np.where(a >= P-mc, a-(P-mc), a+mc)
        vals = np.concatenate([a, plus, minus])
    return vals
# (a)
for name, p in (("BabyBear", 2**31 - 2**27 + 1), ("KoalaBear", 2**31 - 2**24 + 1)):
    for L in (8, 16):
        g = order_elem(2*L, p); vals = ternary_values_mod([pow(g, i, p) for i in range(L)], p)
        tiv = int((vals == 0).sum()) - 1
        assert tiv == 0 and len(vals) == 3**L
        print(f"(a) {name} rank {L}: all 3^{L} ternary vectors, TIVs = 0 (Minkowski certified: {p**(2/L) > L}) [T]")
# (b) structure
p = 2**64 - 2**32 + 1
assert pow(8, 32, p) == p - 1 and pow(2, 192, p) == 1 and pow(2, 96, p) == p - 1
print("(b) Goldilocks: 8 has order 64, mu_64 = powers of 8; rank-32 TIVs are signed base-8 digit strings of multiples of p")
t0 = time.time(); P = np.uint64(p)
low = ternary_values_mod([pow(8, i, p) for i in range(16)], p); high = ternary_values_mod([pow(8, 16+i, p) for i in range(16)], p)
assert len(np.unique(low)) == 3**16 and len(np.unique(high)) == 3**16      # no TIV inside either half
low.sort(); neg = np.where(high == 0, np.uint64(0), P - high); hits = 0
for st in range(0, len(neg), 5_000_000):
    ch = neg[st:st+5_000_000]; idx = np.searchsorted(low, ch); idx[idx == len(low)] = 0; hits += int((low[idx] == ch).sum())
assert hits == 1                                                            # only 0 = 0: no TIV across the halves
print(f"(b) Goldilocks rank 32 (conductor 64): meet-in-the-middle over 3^16 x 3^16, both halves injective, one trivial collision — NO TIV [T] ({time.time()-t0:.0f}s)")
# (c)
for name, p in (("Stark252", 2**251 + 17*2**192 + 1), ("BN254", 21888242871839275222246405745257275088548364400416034343698204186575808495617), ("BLS12-381", 52435875175126190479447740508185965837690552500527637822603658699938581184513)):
    g = order_elem(256, p); h = min(min(pow(g, i, p), p - pow(g, i, p)) for i in range(1, 256) if i != 128)
    assert h > 2**150
    print(f"(c) {name}: min height in mu_256 = 2^{math.log2(h):.1f} of 2^{math.log2(p):.1f}: no digit structure; rank 128 open [C]")
print("OK")
