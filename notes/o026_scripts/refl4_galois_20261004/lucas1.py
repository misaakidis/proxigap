# Boolean structure of the shadow: class parts, products, Euler derivatives, orders by Lucas (coefficient of x^a = parity of #{exponents e : a subset of e}).
import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from shadow import build, mod_1pi, f2_mul, ord_at_1
M = 256                                                  # work in F_2[t]/(t^256 + 1) = F_2[x]/(x^256): exponents mod 256
def red(A): 
    out = set()
    for e in A: out ^= {e % M}
    return out
def cls(A, r): return {e for e in A if e % 4 == r}
def ordx(A):                                            # Lucas: smallest a with odd number of e containing a (bitwise), exponents mod 256
    A = red(A)
    if not A: return None
    for a in range(M):
        if sum(1 for e in A if a & e == a) % 2: return a
    return None
def shadow_parts(ks):
    Q1, Q2, G = build(ks); q1 = mod_1pi(Q1); q2 = mod_1pi(Q2)
    P = f2_mul(cls(q1, 1), cls(q2, 1)); Pp = f2_mul(cls(q1, 3), cls(q2, 3))
    return q1, q2, P, Pp, P ^ Pp
for lab, ks in (("even [1,17,33,49,5,37,9]", [1, 17, 33, 49, 5, 37, 9]), ("odd  [1,17,33,-15,5,37,9]", [1, 17, 33, -15, 5, 37, 9])):
    q1, q2, P, Pp, Gb = shadow_parts(ks)
    print(f"{lab}: ord Q1bar={ordx(q1)} Q1bar_[1]={ordx(cls(q1,1))} Q1bar_[3]={ordx(cls(q1,3))} | Q2bar={ordx(q2)} Q2bar_[1]={ordx(cls(q2,1))} Q2bar_[3]={ordx(cls(q2,3))} | P={ordx(P)} P'={ordx(Pp)} P+P'={ordx(Gb)}")
    print(f"    exponent counts: |Q1bar|={len(red(q1))} |Q2bar|={len(red(q2))} |P|={len(red(P))} |P'|={len(red(Pp))} |Gbar|={len(red(Gb))};  Gbar exponents mod 4: {sorted({e % 4 for e in red(Gb)})}")
q1e, q2e, Pe, Ppe, Ge = shadow_parts([1, 17, 33, 49, 5, 37, 9]); q1o, q2o, Po, Ppo, Go = shadow_parts([1, 17, 33, -15, 5, 37, 9])
print("flip of 49 -> -15: ord(Q1bar_e + Q1bar_o) =", ordx(q1e ^ q1o), " ord(Q2bar_e + Q2bar_o) =", ordx(q2e ^ q2o), " ord(P_e + P_o) =", ordx(Pe ^ Po), " ord(P'_e + P'_o) =", ordx(Ppe ^ Ppo), " ord(Gbar_e + Gbar_o) =", ordx(Ge ^ Go))
# Euler derivative along point 49 of each piece: D f = (f(flip) + f)/x^64 mod x^128 ... read as orders: ord(f_e + f_o) - 64
print("orders of the Euler derivatives along 49 (ord(f_e + f_o) - 64): Q1bar:", ordx(q1e ^ q1o) - 64, " Q2bar:", ordx(q2e ^ q2o) - 64, " P:", ordx(Pe ^ Po) - 64, " P':", ordx(Ppe ^ Ppo) - 64)
# the leading masks: which exponents of Gbar_e contain the mask 164 = 0b10100100 ?
Gbe = red(Ge); lead = sorted(e for e in Gbe if e & 164 == 164)
print("exponents of Gbar_even containing the mask 164 (count must be odd):", len(lead), lead[:40])
Gbo = red(Go); lead_o = sorted(e for e in Gbo if e & 196 == 196)
print("exponents of Gbar_odd containing the mask 196:", len(lead_o), lead_o[:40])
