"""O026ag -- THE COCYCLE RATIO r(f) = c(f)/f, its multiplicative form, the universality lemma, and the odd-halves theorem.

Setting.  R_n = F2[x]/(x^n - 1) = F2[w]/(w^n), w = x - 1, n = h/2.  For a phase shadow S with parity halves A = S_even/2,
B = (S_odd - 1)/2 c Z/n, the digit split (E) e3(A) = y a e2(B), (O) b e2(A) = y e3(B) (y = x, a = e1(A), b = e1(B)) and Newton
sigma3(f) = f^3 + f e2 + e3 give the exact PROPORTIONALITY   b c(a) = y a c(b),   c(f) := f^3 + sigma3(f) = sum_{i != j} x^{2t_i + t_j}.
For a UNIT f (odd weight) write r(f) := c(f)/f = F(f) (1 + q(f)),  q(f) = sigma3(f)/f^3 = f^{sigma3 - 3}  (the unit group is a
Z_2[Gal]-module).  Every unit is uniquely f = prod_{k odd} (1 + w^k)^{a_k}, a_k in Z_2, and
   x^{sigma3 - 3} = 1,      (1 + w^k)^{sigma3 - 3} = 1 + delta_k,   delta_k = x^{(k+1)/2} w^{k+1} (1 + O(w^2))   (k odd >= 3)  [P].
So 1 + q(f) = prod_{k odd >= 3} (1 + delta_k)^{a_k} - 1, and with V(f) = {(k+1) 2^i : bit_i(a_k) = 1, k odd >= 3}:
   UNIVERSALITY LEMMA [P]: if the minimum v of V(f) is attained once, then r(f) = x^{v/2} w^v (mod w^{v+2}), v(r(f)) = v.
   (When the minimum is attained twice the leading terms cancel and the residual can sit at an EXCEPTIONAL depth; measured
    exceptional depths: 12, 13, 16, 17, 20, 21, ... -- all >= 12.)
ODD-HALVES THEOREM [P, outside the exceptional depths]: if |A| and |B| are both odd then a, b are units and r(a) = y r(b) with
y = x; if both leads are universal the digits (v, v+1) read (1, v/2) on the left and (1, v/2 + 1) on the right -- a clash.  Hence
a phase shadow with both parity halves odd must have v(c(a)) = v(c(b)) at an exceptional depth (>= 12) for BOTH halves.
With the mass theorem (|S| = 2 mod 4, [P] S142) this is the first two digits of the antipodal law, v(e1(S)) >= 2, i.e.
|S_odd| even, outside that case.  The census (h = 16, 32) has |S_odd| even throughout and no member with unit halves.
Run: python3 experiments/o026ag_cocycle_ratio.py   (~2 min)"""
import sys, os, random, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, superset_zeta
from collections import Counter, defaultdict
random.seed(11)
def pmul(u, v, n):
    r = 0
    for i in range(n):
        if u >> i & 1: r ^= ((v << i) | (v >> (n - i))) & ((1 << n) - 1)
    return r
def sig(u, k, n):
    r = 0
    for i in range(n):
        if u >> i & 1: r ^= 1 << ((k * i) % n)
    return r
def ek(S, k, n):
    r = 0
    for c_ in itertools.combinations(S, k): r ^= 1 << (sum(c_) % n)
    return r
def dig(u, n): return superset_zeta([u >> i & 1 for i in range(n)], n)
def vw(u, n):
    D = dig(u, n); return next((k for k in range(n) if D[k]), n)
def inv(u, n):
    e = (1 << (n - 1)) - 1; r = 1; base = u
    while e:
        if e & 1: r = pmul(r, base, n)
        base = pmul(base, base, n); e >>= 1
    return r
def wpow(k, n):
    r = 1
    for _ in range(k): r = pmul(r, 0b11, n)
    return r
def c(f, n): return pmul(pmul(f, f, n), f, n) ^ sig(f, 3, n)
def basis_exponents(f, n):
    """f = prod_{k odd} (1 + w^k)^{a_k}: returns {k: a_k mod 2^{...}} as bit sets {(k, i)} with bit_i(a_k) = 1."""
    bits = set()
    while f != 1:
        j = vw(f ^ 1, n)                      # lead position of f - 1
        i = (j & -j).bit_length() - 1; k = j >> i
        bits.add((k, i)); f = pmul(f, inv(1 ^ wpow(j, n), n), n)   # divide by (1 + w^k)^{2^i} = 1 + w^j
    return bits
# ---------------------------------------------------------------- proportionality on the census (halves are not units there)
ok = 0
for h in (16, 32):
    n = h // 2
    for S in phase_shadows(h):
        A = [s // 2 for s in S if s % 2 == 0]; B = [(s - 1) // 2 for s in S if s % 2]
        a, b, y = ek(A, 1, n), ek(B, 1, n), 1 << 1
        assert ek(A, 3, n) == pmul(y, pmul(a, ek(B, 2, n), n), n) and pmul(b, ek(A, 2, n), n) == pmul(y, ek(B, 3, n), n)   # (E), (O)
        assert pmul(b, c(a, n), n) == pmul(y, pmul(a, c(b, n), n), n)                                                       # proportionality
        E = ek(A, 2, n) ^ pmul(y, ek(B, 2, n), n)                                                                            # E = e2(A) + y e2(B)
        assert c(a, n) == pmul(a, E, n) and pmul(y, c(b, n), n) == pmul(b, E, n)                                            # c(a) = a E, y c(b) = b E
        assert len(A) % 2 == 0 and len(B) % 2 == 0; ok += 1
print("(E), (O), the proportionality b c(a) = y a c(b), and c(a) = a E, y c(b) = b E with E = e2(A) + y e2(B), on the census; both halves even:", ok)
# ---------------------------------------------------------------- x^{sigma3-3} = 1 and the delta_k leads
for n in (32, 64):
    x = 1 << 1
    assert pmul(sig(x, 3, n), inv(pmul(pmul(x, x, n), x, n), n), n) == 1
    for k in range(3, n // 2, 2):
        f = 1 ^ wpow(k, n); delta = pmul(sig(f, 3, n), inv(pmul(pmul(f, f, n), f, n), n), n) ^ 1
        target = pmul(1 << ((k + 1) // 2), wpow(k + 1, n), n)
        assert vw(delta, n) == k + 1 and vw(delta ^ target, n) >= k + 3, (n, k)
print("x^{sigma3-3} = 1;  delta_k = x^{(k+1)/2} w^{k+1} (1 + O(w^2)) for odd k >= 3: n = 32, 64")
# ---------------------------------------------------------------- universality lemma: exact when the minimum of V(f) is unique
for n in (8, 16, 32, 64):
    units = [u for u in range(1, 1 << n) if bin(u).count('1') % 2] if n <= 16 else list({random.getrandbits(n) | 1 for _ in range(6000)})
    units = [u for u in units if bin(u).count('1') % 2 == 1]
    uni = Counter(); exc = defaultdict(set)
    for f in units:
        r = pmul(c(f, n), inv(f, n), n); v = vw(r, n)
        if v >= n - 1: continue
        V = sorted((k + 1) << i for (k, i) in basis_exponents(f, n) if k >= 3)
        unique = len(V) >= 1 and (len(V) == 1 or V[0] != V[1])
        D = dig(r, n)
        if unique:
            assert v == V[0] and D[v + 1] == (v // 2) % 2, (n, f, v, V[:3], D[v + 1]); uni['unique'] += 1
        else:
            exc[v].add(D[v + 1]); uni['cancel'] += 1
    print(f"n={n}: universality holds on all {uni['unique']} units with a unique minimal term; after a cancellation ({uni['cancel']} units) the depth and next digit are",
          {v: sorted(s) for v, s in sorted(exc.items())})
# ---------------------------------------------------------------- the clash: no pair of units with r(a) = y r(b) unless both at an exceptional depth
for n in (8, 16):
    units = [u for u in range(1, 1 << n) if bin(u).count('1') % 2]
    R = defaultdict(list)
    for f in units: R[pmul(c(f, n), inv(f, n), n)].append(f)
    y = 1 << 1; sols = [(ra, vw(ra, n)) for ra in R if pmul(y, ra, n) in R and vw(ra, n) < n]
    assert all(v >= 12 for _, v in sols), sols
    print(f"n={n}: unit pairs with r(a) = y r(b) exist only at depths {sorted({v for _, v in sols})} (all exceptional, >= 12)")
print("all assertions passed")
