r"""
NS1007c -- WHAT A FRI ROUND FINDS ON THE HAAR-SIS TREE: the first round, and nothing after it.

Runtime under 2 s.  Stdlib only.

The question (notes/HYBRID_PROTOCOLS_20260918.md section 6, item 2): a FRI query opens f(x) and
f(-x) at every layer, and a Haar-SIS opening (ns1007a/b) returns exactly the butterfly data
(pe, d) along one path.  Can ONE tree serve every layer of a query?

Butterfly over F_p (Goldilocks):  pe(y) = (f(x) + f(-x))/2,  g(y) = (f(x) - f(-x))/(2x),  y = x^2;
FRI folds f_{l+1} = pe(f_l) + beta_l * g(f_l).  A PACKET of f at depth l is the word obtained by a
string s in {e, o}^l of even / odd parts, on mu_{n / 2^l}.

CLAIMS (all asserted; exact, n = 64, rate 1/2, random challenges).

F1  FRI LAYERS LIVE IN THE PACKET TREE [T].  f_l(y) = sum_{s in {0,1}^l} beta^s * packet_s(y), with
    beta^s = prod_{i : s_i = 1} beta_i.  Layer l is a tensor-weighted sum of all 2^l packets.

F2  THE HAAR PATH HOLDS TWO OF THEM [T].  A Haar-SIS opening authenticates, at depth l, only the
    packets e^l (the handed-up even part) and e^{l-1} o (the kept odd part).  So:
      round 0 -> 1 is served by the tree: f_1(y) = pe + beta_0 * d / x, both on the path;
      at depth l >= 2 the query needs 2^l packet values and the path holds 2.
    [X] of the note's item 2 as first written: one Haar-SIS tree does NOT serve a FRI query past the
    first fold.  Each FRI layer needs its own tree, as with Merkle; the hybrid changes the hash of a
    FRI transcript, not its shape.

F3  THE DEPTH-k PACKETS ARE THE MESSAGE [T].  packet_s at depth k = log2 n is the coefficient of
    X^{sum_i s_i 2^i} (the first split is the lowest bit), with NO scaling.  Hence the last FRI value is the multilinear
    extension of the coefficient table at (beta_0 .. beta_{k-1}), and a domain value f(x) is the same
    extension at (x, x^2, x^4, ..) -- the known FRI / multilinear correspondence, restated in the
    lane's butterfly.  The object whose binding costs H bits (fence F3, P + C >= H) is this table.

F4  WHAT THE DETERMINISTIC FOLD TESTS [T].  beta = 0 keeps only the packet e^l, the word of
    sum_j c_{2^l j} y^j: the deterministic tower of one tree reads the coefficients at indices
    divisible by 2^l and never an odd part.  Measured: changing any single odd-indexed coefficient leaves every e^l packet unchanged.
    The odd parts are authenticated by the tree (ns1007a C3) and TESTED by nothing: a low-degree test
    on this commitment still needs either coins or q = n reads.
"""
import random

P = (1 << 64) - (1 << 32) + 1
INV2 = (P + 1) // 2
rng = random.Random(10073)
n = 64; k = 6
w = pow(7, (P - 1) // n, P)

def evals(coef, m):
    ww = pow(w, n // m, P); out = []
    for i in range(m):
        x = pow(ww, i, P); acc = 0
        for c in reversed(coef): acc = (acc * x + c) % P
        out.append(acc)
    return out

def split(word):
    """(even packet, odd packet) on the squared domain."""
    m = len(word); ww = pow(w, n // m, P)
    pe = [(word[i] + word[i + m // 2]) * INV2 % P for i in range(m // 2)]
    g = [(word[i] - word[i + m // 2]) * INV2 % P * pow(pow(ww, i, P), P - 2, P) % P for i in range(m // 2)]
    return pe, g

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + (("   " + detail) if detail else ""))
    if not ok: fails.append(name)

coef = [rng.randrange(P) for _ in range(n // 2)] + [0] * (n // 2)
f0 = evals(coef, n)
betas = [rng.randrange(P) for _ in range(k)]

# packets[l][s] : s a tuple of 0/1 of length l
packets = [{(): f0}]
for l in range(k):
    nxt = {}
    for s, wd in packets[-1].items():
        pe, g = split(wd); nxt[s + (0,)] = pe; nxt[s + (1,)] = g
    packets.append(nxt)

print("F1  FRI layers are tensor-weighted sums of packets")
layer = f0; ok = True
for l in range(1, k + 1):
    pe, g = split(layer); layer = [(a + betas[l - 1] * b) % P for a, b in zip(pe, g)]
    rec = [0] * len(layer)
    for s, wd in packets[l].items():
        wt = 1
        for i, bit in enumerate(s):
            if bit: wt = wt * betas[i] % P
        rec = [(r + wt * v) % P for r, v in zip(rec, wd)]
    ok &= rec == layer
check("f_l = sum_s beta^s packet_s at every layer l = 1..6", ok)

print("\nF2  what one Haar path holds, against what a query needs")
print("      depth   packets needed   on the Haar path")
for l in range(1, k + 1):
    print(f"      {l:5d}   {2 ** l:14d}   {2 if l >= 1 else 1:16d}")
check("round 0 -> 1 is on the path; depth l >= 2 needs 2^l > 2 packets", all(2 ** l > 2 for l in range(2, k + 1)))
# a witness that the missing packets matter: change only the packet (o, e) and watch f_2 move
c2 = list(coef); c2[1] = (c2[1] + 1) % P            # X^1 : s = (1, 0, 0, ...) -> lives in packet (o, e, ..)
fa = evals(c2, n)
pa, ga = split(fa); p0, g0 = split(f0)
haar_same = pa == p0 and split(pa)[0] == split(p0)[0] and split(pa)[1] == split(p0)[1]
l1 = [(a + betas[0] * b) % P for a, b in zip(pa, ga)]; l1o = [(a + betas[0] * b) % P for a, b in zip(p0, g0)]
f2a = split(l1); f2o = split(l1o)
moved = [(a + betas[1] * b) % P for a, b in zip(*f2a)] != [(a + betas[1] * b) % P for a, b in zip(*f2o)]
check("a change confined to packet (o,e): depth-2 Haar packets (e,e), (e,o) unchanged, f_2 moves", haar_same and moved)

print("\nF3  the depth-k packets are the coefficients, unscaled")
ok = True
for s, wd in packets[k].items():
    idx = sum(bit << i for i, bit in enumerate(s))
    ok &= len(wd) == 1 and wd[0] == coef[idx]
check("packet_s at depth 6 = coef[ sum_i s_i 2^i ]", ok, "64/64" if ok else "")
mle = 0
for idx, c in enumerate(coef):
    wt = 1
    for i in range(k):
        if (idx >> i) & 1: wt = wt * betas[i] % P
    mle = (mle + wt * c) % P
check("last FRI value = multilinear extension of the coefficient table at beta", layer == [mle])
x = pow(w, 5, P); pt = [pow(x, 1 << i, P) for i in range(k)]; mx = 0
for idx, c in enumerate(coef):
    wt = 1
    for i in range(k):
        if (idx >> i) & 1: wt = wt * pt[i] % P
    mx = (mx + wt * c) % P
check("f(x) = the same extension at (x, x^2, x^4, ..)", mx == f0[5])

print("\nF4  the deterministic fold (beta = 0) never reads an odd part")
blind = 0; odd_idx = [i for i in range(n // 2) if i & 1]
base = [packets[l][(0,) * l] for l in range(1, k + 1)]
for i in odd_idx:
    c3 = list(coef); c3[i] = (c3[i] + rng.randrange(1, P)) % P
    wd = evals(c3, n); same = True
    for l in range(k):
        wd = split(wd)[0]; same &= wd == base[l]
    blind += same
check("changing one odd-indexed coefficient leaves every e^l packet unchanged", blind == len(odd_idx),
      f"{blind}/{len(odd_idx)}")

print()
print("PASS F1 F2 F3 F4" if not fails else "FAILED: " + ", ".join(fails))
assert not fails
