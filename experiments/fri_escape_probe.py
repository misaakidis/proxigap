"""FRI-escape probe (bridging_lemma.md / lines_above_johnson.md §7.5).

Question: for words r FAR from RS[mu_16, k=4], where does the odd part r_o
land relative to RS[mu_8, k'=2]?  The fold generator is f2 = r_o; B8's
exceptional set is near-codeword generators (large e2 = agreement of r_o
with the code).  The nuance:
  - r_o EXACTLY a codeword  -> f2 - v = 0 -> degenerate line -> B2 safe (1/q)
  - r_o NEAR but not codeword -> large-Z leader line -> persistent sector (OPEN)
  - r_o generic (e2 ~ k')    -> B8 annealed -> safe
So the danger is a MIDDLE BAND of e2 (say 4..7 here: above generic k'=2,
below codeword n'=8).  FRI escapes the kernel iff far-from-code words do
NOT populate that band.

Setting: mu_16 in F_97, k=4; fold r(x)=r_e(x^2)+x r_o(x^2) over mu_8;
compare r_o to RS[mu_8, 2].  "Far" := max agreement of r with RS[mu_16,4]
< (1 - delta)*16, delta = 1/2 (agreement < 8, i.e. above ~Johnson).
Generic e2 ~ 2-3; codeword e2 = 8.

PREDICTIONS (pre-registered):
 P1 adversarial r = rand_even(x^2) + x*v(x^2) with v in RS[mu_8,2]: r is
    far (random even part) and e2(r_o) = 8 -> the exceptional set IS
    reachable by an adversary who controls the committed word.
 P2 GENERIC far words (rejection-sampled): histogram of e2(r_o).  The
    finding is whether the middle band (4..7) is populated (persistent
    sector real for FRI) or empty/rare (FRI escapes generically).
 P3 the exactly-codeword case (e2 = 8) is B2-safe, so only the middle
    band (4..7) is the genuine FRI-relevant danger; report its frequency.
"""
import itertools
import random
random.seed(83)

p, N, k = 97, 16, 4
g = 5
while any(pow(g, (p - 1) // q, p) == 1 for q in (2, 3)):
    g += 1
xi = pow(g, (p - 1) // N, p)
L = [pow(xi, i, p) for i in range(N)]
assert len(set(L)) == N
# fold: pair x with -x; y = x^2 lands in mu_8
inv2 = pow(2, p - 2, p)
Lh = sorted(set(pow(x, 2, p) for x in L))
assert len(Lh) == 8
INV = [0] * p
for a in range(1, p):
    INV[a] = pow(a, p - 2, p)

def interp_eval(xs, ys, pts, kk):
    out = []
    for x in pts:
        tot = 0
        for i in range(kk):
            num, den = 1, 1
            for j in range(kk):
                if j != i:
                    num = num * (x - xs[j]) % p
                    den = den * (xs[i] - xs[j]) % p
            tot = (tot + ys[i] * num * INV[den % p]) % p
        out.append(tot)
    return out

def max_agreement(dom, fvals, kk):
    """max agreement of a word on dom with RS[dom, kk] (exact via kk-subsets)."""
    best = 0
    m = len(dom)
    for S in itertools.combinations(range(m), kk):
        xs = [dom[i] for i in S]
        ys = [fvals[i] for i in S]
        ev = interp_eval(xs, ys, dom, kk)
        best = max(best, sum(1 for i in range(m) if ev[i] == fvals[i]))
    return best

def odd_part(r):
    """r : L -> F ; return r_o on Lh via r_o(x^2) = (r(x)-r(-x))/(2x)."""
    ro = {}
    for i, x in enumerate(L):
        y = pow(x, 2, p)
        if y in ro:
            continue
        mx = (p - x) % p
        j = L.index(mx)
        ro[y] = (r[i] - r[j]) % p * inv2 % p * INV[x] % p
    return [ro[y] for y in Lh]

def rand_word():
    return [random.randrange(p) for _ in range(N)]

# P1: adversarial far word with codeword odd part
def codeword_on(dom, kk):
    coef = [random.randrange(p) for _ in range(kk)]
    return [sum(coef[j] * pow(x, j, p) for j in range(kk)) % p for x in dom]

vodd = codeword_on(Lh, 2)                          # a codeword of RS[mu_8,2]
# build r with r_o = vodd, r_e = random
re_rand = [random.randrange(p) for _ in Lh]
yidx = {y: t for t, y in enumerate(Lh)}
r_adv = [(re_rand[yidx[pow(x, 2, p)]] + x * vodd[yidx[pow(x, 2, p)]]) % p
         for x in L]
adv_far = max_agreement(L, r_adv, k)
adv_e2 = max_agreement(Lh, odd_part(r_adv), 2)
print(f"P1 adversarial r: max-agr with RS[16,4] = {adv_far} (far iff <8); "
      f"e2(r_o) = {adv_e2} (codeword iff 8)")

# P2/P3: generic far words, histogram e2 of odd part
from collections import Counter
hist = Counter()
nfar = 0
tries = 0
while nfar < 400 and tries < 20000:
    tries += 1
    r = rand_word()
    if max_agreement(L, r, k) < 8:                 # far: below delta=1/2
        nfar += 1
        hist[max_agreement(Lh, odd_part(r), 2)] += 1
print(f"\nP2 generic FAR words (agr<8 with RS[16,4]): {nfar} sampled")
print(f"   e2(r_o) histogram: " +
      "  ".join(f"{e}:{hist[e]}" for e in sorted(hist)))
mid = sum(hist[e] for e in (4, 5, 6, 7))
print(f"P3 middle band e2 in 4..7 (genuine FRI danger): {mid}/{nfar} "
      f"= {100*mid/max(nfar,1):.1f}%   (e2=8 codeword/B2-safe: {hist[8]})")
