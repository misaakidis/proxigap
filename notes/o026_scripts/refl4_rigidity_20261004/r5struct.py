# Structure of R~_5(wall): normalise by the central monomial, split into the part even and odd under sigma_1 -> 1/sigma_1,
# express the sigma_1-dependence in c = sigma_1^2 + sigma_1^-2 and u = sigma_1^2 - sigma_1^-2 (u^2 = c^2 - 4), test the total mirror,
# and reduce modulo 2 and 4.
import pickle, json, itertools
from collections import Counter, defaultdict
P = pickle.load(open('R5wall_poly.pkl', 'rb'))
# centre: sigma_1 exponents -8..0 -> shift +4 ; free -4..0 -> shift +2
Q = {(m[0] + 4, m[1] + 2, m[2] + 2, m[3] + 2): c for m, c in P.items()}
print("centred exponent ranges:", [(min(m[i] for m in Q), max(m[i] for m in Q)) for i in range(4)])
mirror_all = all(Q.get(tuple(-x for x in m), 0) == -c for m, c in Q.items())
mirror_all_plus = all(Q.get(tuple(-x for x in m), 0) == c for m, c in Q.items())
print("total inversion: anti-symmetric", mirror_all, "| symmetric", mirror_all_plus)
mir1 = all(Q.get((-m[0],) + m[1:], 0) == c for m, c in Q.items()); mir1m = all(Q.get((-m[0],) + m[1:], 0) == -c for m, c in Q.items())
print("sigma_1 inversion alone: symmetric", mir1, "antisymmetric", mir1m)
mirf = all(Q.get((m[0], -m[1], -m[2], -m[3]), 0) == c for m, c in Q.items()); mirfm = all(Q.get((m[0], -m[1], -m[2], -m[3]), 0) == -c for m, c in Q.items())
print("free inversion (all three) alone: symmetric", mirf, "antisymmetric", mirfm)
# split by sigma_1-inversion parity:  Q = E + O,  E(s1) = E(1/s1), O(1/s1) = -O(s1)
E = {}; O = {}
for m, c in Q.items():
    mm = (-m[0],) + m[1:]; cm = Q.get(mm, 0)
    E[m] = (c + cm) // 2 if (c + cm) % 2 == 0 else None; O[m] = (c - cm) // 2 if (c - cm) % 2 == 0 else None
assert None not in E.values() and None not in O.values()
E = {m: c for m, c in E.items() if c}; O = {m: c for m, c in O.items() if c}
print("even part terms", len(E), "odd part terms", len(O))
# express sigma_1-dependence: E is a polynomial in c (degree <= 2 since exponents -4..4 even), O = u * (polynomial in c of degree <= 1)
# Chebyshev: s^4 + s^-4 = c^2 - 2 ; s^2 + s^-2 = c ; s^4 - s^-4 = u c ; s^2 - s^-2 = u
def by_s1(part):
    g = defaultdict(dict)
    for m, c in part.items(): g[m[0]][m[1:]] = c
    return g
gE = by_s1(E); gO = by_s1(O)
# E = A0 + A2 (s^2 + s^-2) + A4 (s^4 + s^-4) with A_k = coefficient dicts at exponent k;  in c: A0 - 2 A4 + A2 c + A4 c^2
A0, A2, A4 = gE.get(0, {}), gE.get(2, {}), gE.get(4, {})
def addd(*ds):
    out = defaultdict(int)
    for s, d in ds:
        for m, c in d.items(): out[m] += s * c
    return {m: c for m, c in out.items() if c}
cE = {0: addd((1, A0), (-2, A4)), 1: A2, 2: A4}
B2, B4 = gO.get(2, {}), gO.get(4, {})         # O = B2 (s^2 - s^-2) + B4 (s^4 - s^-4) = u (B2 + B4 c)
cO = {0: B2, 1: B4}
def show(d, name):
    print(f"  {name}: {len(d)} terms; coefficients {dict(sorted(Counter(d.values()).items()))}; odd-coefficient terms {sum(1 for c in d.values() if c % 2)}")
print("E = sum_k cE[k] c^k:"); [show(cE[k], f"c^{k}") for k in cE]
print("O = u * sum_k cO[k] c^k:"); [show(cO[k], f"c^{k}") for k in cO]
# the shadow: which parts are odd modulo 2
shadow = {m: c % 2 for m, c in Q.items() if c % 2}
print("shadow terms:", len(shadow), "| in E:", sum(1 for m, c in E.items() if c % 2), "| in O:", sum(1 for m, c in O.items() if c % 2))
json.dump({'centred_poly': [[list(m), c] for m, c in sorted(Q.items())], 'E_in_c': {k: [[list(m), c] for m, c in sorted(v.items())] for k, v in cE.items()},
           'O_over_u_in_c': {k: [[list(m), c] for m, c in sorted(v.items())] for k, v in cO.items()}}, open('R5wall_poly.json', 'w'))
# print the c-coefficients in the free variables (centred), symmetric functions of s3,s4,s5
for k in cE: print(f"E c^{k}:", " + ".join(f"{c}*[{m[0]},{m[1]},{m[2]}]" for m, c in sorted(cE[k].items())))
for k in cO: print(f"O/u c^{k}:", " + ".join(f"{c}*[{m[0]},{m[1]},{m[2]}]" for m, c in sorted(cO[k].items())))
