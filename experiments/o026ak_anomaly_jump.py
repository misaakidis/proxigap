"""O026ak -- THE ANOMALY OF THE FULL CIRCLE AND THE RAMIFICATION JUMP [M, closed form at k = 3 in o026aj].

For the dense end g0 = 1 + e1(Z/n) (the full circle minus a point), which lies in ker(sigma_k - k) for every odd k
(g0^2 = 1 and sigma_k(g0) = g0), let gamma_k(g0) be the carry from n to 2n of c_k(g0) = g0^k + sigma_k(g0): the horizon
anomaly of the phase-invisible background under the degree-k Galois power map.  Measured (n = 128):
     v( gamma_k(g0) ) = 2^{v_2(k-1)} - 2  =  (ramification jump of sigma_k) - 2,
so the anomaly is a UNIT exactly when k = 3 mod 4 -- the cubic case of safety(3) -- and gamma_3(g0) = x/(1 + x + x^2) mod w^6
(o026aj).  For k = 1 mod 4 the anomaly sits 2^{v_2(k-1)} - 2 digits deeper.
Run: python3 experiments/o026ak_anomaly_jump.py   (~10 s)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, dig, digs, wpow
def ck(f, k, n):
    p = 1
    for _ in range(k): p = pmul(p, f, n)
    return p ^ sig(f, k, n)
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def inv(u, n):
    e = (1 << (n - 1)) - 1; r = 1; b = u
    while e:
        if e & 1: r = pmul(r, b, n)
        b = pmul(b, b, n); e >>= 1
    return r
n = 128; g0 = 1 ^ wpow(n - 1, n); x = 1 << 1
for k in (3, 5, 7, 9, 11, 13, 17, 19, 25, 33):
    assert ck(g0, k, n) == 0
    gam = ck(g0, k, 2 * n) >> n; v2 = ((k - 1) & -(k - 1)).bit_length() - 1
    assert vw(gam, n) == (1 << v2) - 2, (k, vw(gam, n))
    print(f"  k={k:2d}: v(anomaly of the full circle) = {vw(gam, n):2d} = 2^v2(k-1) - 2;  digits 0..9 = {''.join(str(d) for d in dig(gam, n)[:10])}")
assert digs(ck(g0, 3, 2 * n) >> n, n, 6) == digs(pmul(x, inv(1 | 2 | 4, n), n), n, 6)
print("k = 3: anomaly = x/(1 + x + x^2) mod w^6 -- a unit; the cubic case is the one where the background dies at digit 0")
print("all assertions passed")
