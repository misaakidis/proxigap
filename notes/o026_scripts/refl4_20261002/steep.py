# Direct test of (Steep): ord_eps(Gbar) [F_2, unreduced exponents]  ==  v_{n0}(G'') = 2 v(Q1) + v(Psi) [exact, at the horizon]
import sys, random, itertools
from psi import analyse
def f2_mul(A, B):
    h = {}
    for a in A:
        for b in B: h[a + b] = h.get(a + b, 0) ^ 1
    return {e for e, c in h.items() if c}
def f2_add(*S):
    out = set()
    for s in S: out ^= s
    return out
def esym_f2(xs):
    e = [{0}]
    for x in xs:
        e = [e[0]] + [f2_add(e[k], f2_mul(e[k - 1], x)) for k in range(1, len(e))] + [f2_mul(e[-1], x)]
    return e
def ord_at_1(A):
    if not A: return None
    lo = min(A); P = [0] * (max(A) - lo + 1)
    for e in A: P[e - lo] = 1
    w = 0
    while True:
        if sum(P) % 2: return w
        Q = [0] * (len(P) - 1); c = 0
        for j in range(len(P) - 1):
            c ^= P[j]; Q[j] = c
        P = Q; w += 1
def w0_shadow(ks):
    n1 = len(ks)
    e = esym_f2([{k, -k} for k in ks])
    Q1 = f2_add(f2_mul(e[1], e[n1 - 1]), e[n1]); Q2 = f2_add(f2_mul(e[3], e[n1 - 1]), f2_mul(e[2], e[n1]))
    sp = lambda A, r: {x for x in A if x % 4 == r}
    G = f2_add(f2_mul(sp(Q1, 1), sp(Q2, 1)), f2_mul(sp(Q1, 3), sp(Q2, 3)))
    return ord_at_1(G)
n = int(sys.argv[1]); mode = sys.argv[2]
labels = [1 + 4 * j for j in range(n // 4)]
configs = []
if mode == "all":
    n1 = int(sys.argv[3])
    for labs in itertools.combinations(labels, n1):
        for bits in itertools.product((0, 1), repeat=n1 - 1):
            configs.append([labs[0]] + [l + n * b for l, b in zip(labs[1:], bits)])
else:
    rng = random.Random(int(sys.argv[4])); n1 = int(sys.argv[3])
    for _ in range(int(mode)):
        configs.append([l + n * rng.randint(0, 1) for l in rng.sample(labels, n1)])
ok = bad = 0; worst = []
for ks in configs:
    kb = [((k + n) % (2 * n)) - n for k in ks]                 # balanced representatives
    w0 = w0_shadow(kb)
    r = analyse(n, ks); vG = 2 * r['vQ1'] + r['vPsi']
    if w0 == vG: ok += 1
    else:
        bad += 1; worst.append((ks, w0, vG))
print(f"n0={n} n1={n1}: (Steep) holds [ord(Gbar) == 2v(Q1)+v(Psi)] in {ok} of {ok+bad} configurations; failures: {worst[:5]}")
