# Mod-2 closed forms of the ladders: Q1bar = sum_i c_i e_5(others), Q2bar = sum_{|A|=3} c_A e_3(others), c = y^2 (Frobenius); the shadow as
# sum_{i,A} c_i c_A <e_5^(i), e_3^(A)>; the square root S = sum y_i y_A sqrt<..>; which (i, A) pairs carry the leading mask.
import sys, itertools; sys.path.insert(0, '.')
from lucas1 import red, ordx, cls
from shadow import build, mod_1pi, f2_mul, ord_at_1
def f2_add(A, B): return A ^ B
def ypoly(k): return {k % 256, (-k) % 256}            # y_k over F_2 mod t^256 + 1 ... exponents as a set
def mul(A, B): return red(f2_mul(A, B))
def esym(ys):
    e = [{0}]
    for y in ys: e = [e[0]] + [f2_add(e[k], mul(e[k - 1], y)) for k in range(1, len(e))] + [mul(e[-1], y)]
    return e
def classprod(f, g): return f2_add(mul(cls(f, 1), cls(g, 1)), mul(cls(f, 3), cls(g, 3)))
def sqrt(A):            # Frobenius root of a set of exponents all = 2 mod 4 ... halve: exponents mod 128 of the root in F_2[t]/(t^128+1)
    assert all(e % 2 == 0 for e in A); return {(e // 2) % 128 for e in A}
ks = [1, 17, 33, 49, 5, 37, 9]; ys = [ypoly(k) for k in ks]; cs = [ypoly(2 * k) for k in ks]
e = esym(ys)
Q1 = f2_add(mul(e[1], e[6]), e[7]); Q2 = f2_add(mul(e[3], e[6]), mul(e[2], e[7]))
Q1b, Q2b, _ = build(ks); assert red(mod_1pi(Q1b)) == Q1 and red(mod_1pi(Q2b)) == Q2
pred1 = set()
for i in range(7): pred1 = f2_add(pred1, mul(cs[i], esym(ys[:i] + ys[i + 1:])[5]))
pred2 = set()
for A in itertools.combinations(range(7), 3):
    cA = {0}
    for a in A: cA = mul(cA, cs[a])
    pred2 = f2_add(pred2, mul(cA, esym([ys[l] for l in range(7) if l not in A])[3]))
print("Q1bar = sum_i c_i e_5(others):", pred1 == Q1, "   Q2bar = sum_A c_A e_3(others):", pred2 == Q2)
G = classprod(Q1, Q2); print("ord Gbar =", ordx(G))
# decomposition of the shadow by (i, A): G = sum_{i,A} c_i c_A <e5^(i), e3^(A)>
terms = {}
for i in range(7):
    e5i = esym(ys[:i] + ys[i + 1:])[5]
    for A in itertools.combinations(range(7), 3):
        cA = {0}
        for a in A: cA = mul(cA, cs[a])
        e3A = esym([ys[l] for l in range(7) if l not in A])[3]
        terms[(i, A)] = mul(mul(cs[i], cA), classprod(e5i, e3A))
tot = set()
for T in terms.values(): tot = f2_add(tot, T)
print("sum over (i,A) reproduces Gbar:", tot == G)
# roots: S = sqrt(Gbar) = sum sqrt(terms); orders of the root terms, grouped by whether i in A
S = sqrt(G); print("ord S =", ordx(S) if S else None, " |S| =", len(S))
from collections import Counter
byo = Counter()
for (i, A), T in terms.items():
    if T: byo[(i in A, ordx(sqrt(T)))] += 1
print("root-term orders (i in A?, ord): ", sorted(byo.items()))
# leading mask of S: alpha = ord S ; which terms contain it?
a = ordx(S); carriers = [(ks[i], tuple(ks[x] for x in A)) for (i, A), T in terms.items() if T and sum(1 for m in sqrt(T) if m & a == a) % 2]
print(f"terms whose root has an odd count on the mask {a}:", len(carriers), carriers[:20])
