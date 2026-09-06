"""O026 §106 — proving the prize: the safety half one bracket up is certified for every deployed field.

B150(iv): either the base evaluation is injective on the census difference set at the collapsed base (conductor N* = n/(a-1),
rank L = N*/2) — then MCA holds at delta = 1 - rho - a/n — or the failing difference is a TIV.  R630/R631: the arena
configurations are the 2^L binary vectors, so a failing difference is ternary and injectivity <=> no ternary vector in the
prime ideal P = (p, zeta - g);  Minkowski/AM-GM (§104) certifies that iff p > L^{L/2}.  The rank is set by the rung:
L = n/(2(a-1)).  At the answer rung a* the rank is L = K/2 (K = log2 p) and the certificate never bites (R631); at any
rung with L <= L_cert(p) := max{2^k : p > (2^k)^{2^{k-1}}} it does.

Asserted / printed:
(a) L_cert for each deployed field, under the binary reading (ternary differences, |d|^2 <= L) and under the pessimistic
    reading (differences in {-2..2}, |d|^2 <= 4L: needs p^{2/L} > 4L);
(b) the certified rung a' = n/(2 L_cert) + 1 and threshold delta' = 1 - rho - a'/n at n = 2^20, against Johnson 1 - sqrt(rho)
    and against delta* = 1 - rho - 4097/n; every certified delta' is beyond Johnson;
(c) the small-scale check of the mechanism: at L = 8, p ~ 2^16 (certified) the 2^8 subset sums of {g^i} are distinct mod p.
"""
import math, itertools
fields = (("BabyBear", 2**31 - 2**27 + 1, 27), ("KoalaBear", 2**31 - 2**24 + 1, 24), ("Goldilocks", 2**64 - 2**32 + 1, 32),
          ("Stark252", 2**251 + 17*2**192 + 1, 192), ("BN254 (Fr)", 21888242871839275222246405745257275088548364400416034343698204186575808495617, 28),
          ("BLS12-381 (Fr)", 52435875175126190479447740508185965837690552500527637822603658699938581184513, 32))
def Lcert(p, factor):   # largest 2-power L with p^{2/L} > factor*L, i.e. 2 log2 p > L log2(factor L)
    best = 1
    for k in range(1, 12):
        L = 2**k
        if 2*math.log2(p) > L*math.log2(factor*L): best = L
    return best
n = 2**20; rows = []
print("(a),(b) certified rank and threshold per field (n = 2^20):")
for name, p, adic in fields:
    Lb, Lt = Lcert(p, 1), Lcert(p, 4)
    assert 2*Lb <= 2**adic   # the conductor 2L must exist in F_p
    for rho in (0.5, 0.25, 0.125):
        johnson = 1 - math.sqrt(rho); dstar = 1 - rho - 4097/n
        ab = n//(2*Lb) + 1; at = n//(2*Lt) + 1
        db = 1 - rho - ab/n; dt = 1 - rho - at/n
        assert db > johnson and dt > johnson
        rows.append((name, rho, Lb, ab, db, Lt, at, dt, dstar, johnson))
    print(f"  {name:15s} log2p={math.log2(p):6.1f} 2-adicity {adic:3d}: L_cert (binary) = {Lb:3d}, L_cert ({{-2..2}}) = {Lt:3d}")
print(f"  {'field':15s} rho   | binary: L, a', delta'      | {{-2..2}}: L, a', delta'   | delta*   Johnson")
for name, rho, Lb, ab, db, Lt, at, dt, dstar, j in rows:
    print(f"  {name:15s} {rho:5.3f} | {Lb:3d} {ab:7d} {db:.4f}          | {Lt:3d} {at:7d} {dt:.4f}       | {dstar:.4f}   {j:.4f}")
# (c)
isprime = lambda q: q > 1 and all(q % d for d in range(2, int(q**0.5)+1))
for p in [q for q in range(65000, 66000) if isprime(q) and q % 16 == 1][:4]:
    g = next(x for x in range(2, p) if pow(x, 16, p) == 1 and pow(x, 8, p) != 1); xs = [pow(g, i, p) for i in range(8)]
    vals = {sum(b*x for b, x in zip(bits, xs)) % p for bits in itertools.product((0, 1), repeat=8)}
    assert len(vals) == 256 and p > 8**4
print("(c) L=8, p ~ 2^16 (certified, p > L^{L/2} = 4096): all 2^8 subset sums of {g^i} distinct mod p — injectivity holds")
print("OK")
