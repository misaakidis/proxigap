"""O026v -- THE BORN BOUND ON THE PADDING EDGE IS A THEOREM  [P], with the escape-depth rule it implies  [T, 1400/1400].

Padding:  S = 2(Z/n) u (2Bbar+1) subset Z/h, h = 2n >= 16, Bbar phase at conductor n, |Bbar| = 2 mod 4, beta = v'(b) >= 2  (O026 §20).
Over Z[eta] = Z[x]/(x^n+1), pi = 1 - eta, u3 = sigma3(pi)/pi:  a+ = 2/pi, p2 = 0, p3 = 2/sigma3(pi), e2(A+) = 2/pi^2, so (O026 §24)
   e = EE+/2 = (1/u3 + eta e2(Bbar))/w'  + (terms of depth >= n-3)          =>  e = E'_2 w' + (1 + E'_2 + E'_3) w'^2   (mod w'^3),
   o = OO+/2 = eta tau + b/w'^2                                              =>  o_0 = tau_0 + [beta = 2],  o_1 = tau_0 + tau_1 + b_3,
where E'_j = digit j of e2(Bbar), tau = e3(Bbar~+)/2 is Bbar's own carry, b_j = digit j of b.  The operator mod w'^3 (a = 0, b = beta_2 w'^2,
E2 = (1,1,E'_2)):  L_E = eps_0 (0, 1, E'_2),  L_O = (0, 0, del_1 + (E'_2 + beta_2) del_0 + beta_2 eps_0).
THEOREM.  d*(S) <= 5.   Proof: d* >= 6 needs the E-side = 0 mod w'^3; digit 1 forces eps_0 = e_1 = E'_2, then digit 2 of the E-side is
   1 + E'_2 + E'_3 + E'_2 = 1 + E'_3, and E'_3 = #{pairs of Bbar with s+t = 3 mod 4} = c_0 c_3 + c_1 c_2 = 0 because v'(b) >= 2 forces
   c_0 = c_2, c_1 = c_3 (mod 2).  So the E-side keeps digit 2 for every sign word.  QED
RULE.  d*(S) = 0 iff o_0 = 1 (i.e. [d*(Bbar) = 0] != [beta = 2]);  else 3 iff o_1 = 1;  else 5, or 4 when Bbar is mono-parity (del_1 not free).
   Paddings never have d* = 1 or (with both parities) 4; the naive law d*(S) = d*(Bbar) of O026 §21 fails exactly through o_0, o_1.
Run: python3 experiments/o026v_padding_born_bound.py   (~4 min)"""
import sys, os, itertools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026u_sign_operator import pincer, mono, add
from o026_radial_escape import phase_shadows, dstar, superset_zeta, families64
from o026b_spine_defect import ek
from collections import Counter
def bits(u, n): return superset_zeta([p & 1 for p in u], n)
def tau_of(Bb, n):
    r = [0] * n
    for c in itertools.combinations(Bb, 3): r = add(r, mono(sum(c), n))
    assert all(p % 2 == 0 for p in r); return bits([p // 2 for p in r], n)
C = Counter(); bad = 0
def analyse(S, h):
    global bad
    n = h // 2; Ab = [s // 2 for s in S if s % 2 == 0]; Bb = [s // 2 for s in S if s % 2]
    if len(Ab) != n: Ab, Bb = Bb, Ab
    if len(Ab) != n or len(Bb) < 3: return
    b = bits(ek(Bb, 1, n), n); beta = next(j for j in range(n) if b[j])
    if beta < 2: return
    e2B = bits(ek(Bb, 2, n), n); tau = tau_of(Bb, n)
    c = [sum(1 for s in Bb if s % 4 == r) for r in range(4)]
    assert (c[0] * c[3] + c[1] * c[2]) % 2 == e2B[3] == 0                                   # E'_3 = c0c3 + c1c2 = 0
    EEp, OOp, ap, bp, E2p = pincer([(s, 0) for s in range(n)], [(s, 0) for s in Bb], n)
    e = bits([p // 2 for p in EEp], n); o = bits([p // 2 for p in OOp], n)
    assert tuple(e[:3]) == (0, e2B[2], (1 + e2B[2] + e2B[3]) % 2)                             # e-digits
    o0 = (tau[0] + (beta == 2)) % 2; o1 = (tau[1] + tau[0] + b[3]) % 2
    assert o[0] == o0 and o[1] == o1                                                        # o-digits
    dS = dstar(list(S), h)[0]; monop = all(s % 2 == 0 for s in Bb) or all(s % 2 for s in Bb)
    pred = 0 if o0 else (3 if o1 else (5 if not monop else (4, 5)))
    assert dS <= 5 and (dS == pred if isinstance(pred, int) else dS in pred), (S, dS, pred)
    C[(h, dS)] += 1
cen = {16: phase_shadows(16), 32: phase_shadows(32)}
for h in (16, 32):
    for S in cen[h]: analyse(S, h)
fam = families64(cen[32])
for name in ('padding 2S u odd', 'padding 2S+1 u even'):
    for S in fam[name]: analyse(S, 64)
print("paddings checked (h, d*):", dict(sorted(C.items())), " total", sum(C.values()))
print("all assertions passed")
