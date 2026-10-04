# (A) Induction on the number of pairs: v_64(G''(H' u couple)) = 8 + v_64(G''(H')) when the reduction H' is non-degenerate?
# (B) Octave structure of the sheets on the shadow: Gbar(flip i) = Gbar_0 + x^n D_i Gbar_0 mod x^{2n}; orders of Gbar_0, Gbar(e_i), Gbar(e_i) + Gbar_0.
import sys, random
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
from shadow import build, mod_1pi, ord_at_1
n = 64; mul, add, mono, scal, tau, val = ring(n); ZERO = [0] * n
def vG(ks):                                  # v_64(G''(zeta_128)) for any odd number of points (ladders with m = (n1-1)/2)
    n1 = len(ks); m = (n1 - 1) // 2
    ys = [add(mono(k), mono(-k)) for k in ks]; e = esym(ys, mul, add, n); a = ZERO; b = ZERO
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    Q1 = add(mul(e[1], a), b); Q2 = add(mul(e[3], a), mul(e[2], b)); tQ1 = tau(Q1); tQ2 = tau(Q2)
    G = add(add(mul(Q2, tQ1), mul(tQ2, Q1)), scal(mul(Q1, tQ1), 2 * (n1 - 1)))
    v = val(G); return None if v is None else v - 64
rng = random.Random(11); labels = [1 + 4 * j for j in range(32)]
def admissible(ks):
    s = set(k % 128 for k in ks)
    return len(s) == len(ks) and all((k + 64) % 128 not in s for k in ks)
print("(A) five points H' + one couple {s, i s} (s = t^k, i s = t^(k+32)):   v(G''(H)) - v(G''(H'))  (prediction 8 if no tie)")
for trial in range(8):
    while True:
        H = rng.sample(labels, 5); k = rng.choice(labels); H2 = H + [k, (k + 32) % 128]
        if admissible(H2): break
    vp = vG(H); v7 = vG(H2); print(f"   H'={H} couple at {k}: v(H') = {vp}, v(H' u couple) = {v7}, difference {v7 - vp}")
print("(A') three points + two couples (reduction degenerate, G_0 = 0):")
for trial in range(4):
    while True:
        H = rng.sample(labels, 3); k1, k2 = rng.sample(labels, 2); H2 = H + [k1, (k1 + 32) % 128, k2, (k2 + 32) % 128]
        if admissible(H2): break
    print(f"   core {H} couples at {k1},{k2}: v(G''(H)) = {vG(H2)}   (v(core) = {vG(H)}, three pairs: certificate identically zero)")
print("(A'') five points + one couple + sheet flips of the couple's second point (orientation):")
H = [1, 9, 21, 45, 61]; k = 5
for second in ((k + 32) % 128, (k + 96) % 128):
    print(f"   H'={H} couple ({k},{second}): v = {vG(H + [k, second])}, v(H') = {vG(H)}")
print("(B) octave structure of the sheets on the shadow, failing fold, n = 64: orders over F_2 of Gbar_0, Gbar(e_i), Gbar(e_i) + Gbar_0")
fold = [1, 17, 33, 49, 5, 37, 9]
def shadow(ks):
    Q1, Q2, G = build(ks); G2 = {e: (a // 2, b // 2) for e, (a, b) in G.items()}; return mod_1pi(G2)
S0 = shadow(fold)
print(f"   ord Gbar_0 = {ord_at_1(S0)}")
for i, k in enumerate(fold):
    ks = fold[:]; ks[i] = k + 64; Si = shadow(ks)
    print(f"   flip {k:3d}: ord Gbar(e_i) = {ord_at_1(Si):4d}, ord(Gbar(e_i) + Gbar_0) = {ord_at_1(Si ^ S0):4d}  -> ord D_i Gbar_0 = {ord_at_1(Si ^ S0) - 64}")
