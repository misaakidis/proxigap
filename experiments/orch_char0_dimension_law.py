"""The char-0 kernel dimension law, and why R(1) is quantized.

A vector constant on cosets of mu_{2^v} kills p_k = sum_j d_j zeta^{kj} for every
k not divisible by 2^v.  So killing k = 1..q needs 2^v > q, giving

    dim { d in Q^n : p_k(d) = 0 for k = 1..q }  =  n / 2^ceil(log2(q+1)).

Verified exactly below.  This explains the R(1) values measured in
notes/ORCH_minima_profile_result.md: above criticality nothing but char-0
survives, so R(1) equals this dimension (q=3 -> 4, q=4 -> 2, both measured).
"""
from math import log2, ceil
from fractions import Fraction

n = 16
def char0_dim(q):
    rows = []
    for k in range(1, q+1):
        for i in range(n//2):
            r = [0]*n
            for j in range(n):
                e = (k*j) % n
                r[j] += 1 if e == i else (-1 if e == i + n//2 else 0)
            rows.append(r)
    piv, rk = {}, 0
    for r in rows:
        r = [Fraction(x) for x in r]
        for c in range(n):
            if r[c] == 0: continue
            if c in piv:
                f, pr = r[c], piv[c]
                for j in range(c, n): r[j] -= f*pr[j]
            else:
                f = r[c]
                for j in range(c, n): r[j] /= f
                piv[c] = r; rk += 1; break
    return n - rk

print(f"n = {n}")
print(f"{'q':>2} {'measured dim':>13} {'n/2^ceil(log2(q+1))':>21}  match")
ok = True
for q in range(1, 9):
    d, f = char0_dim(q), n // (2**ceil(log2(q+1)))
    ok &= (d == f)
    print(f"{q:>2} {d:>13} {f:>21}  {'YES' if d == f else 'NO'}")
print(f"\nlaw holds for every q tested: {ok}")
print("measured R(1), supercritical: q=3 -> 4 (= law), q=4 -> 2 (= law)")
print("subcritical q=2 gives R(1) = 12 = 4 (char-0) + 8 (primitive isotypic part)")
print("           or 16 (everything).  All four observed values accounted for.")
