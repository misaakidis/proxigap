# R662 -- THE MECHANISM OF THE GAUSSIAN/NON-GAUSSIAN SPLIT, from the Boolean and 2-adic sides.
#
#  BOOLEAN.  h/2 is a 2-power, so x^{h/2} = (1+w)^{h/2} = 1 + w^{h/2}: MULTIPLYING BY i IS ADDING
#  w^{h/2} TIMES.  i is not a rotation but a nilpotent nudge one deep digit down, (tau-1)^2 = 0.
#  For a pair, x^u + x^v = x^u(1 + (1+w)^d) with d = v-u, and by Lucas the lowest surviving term is
#  w^{lowbit(d)}:
#        v(x^u + x^v) = lowbit(gap),
#  which ranges over 1, 2, 4, ..., h/2 and attains its maximum h/2 ONLY at gap = h/2.  So a
#  GAUSSIAN PAIR IS THE UNIQUE DEEPEST PAIR IN THE ANF FILTRATION.  The coset is deeper still
#  (v(e1(H_i)) = h - n >= 3h/4), so the pair alone sets the depth of S; and the fold is truncation
#  at h/2 (ker pi = I = (w^{h/2})).  Hence
#        pi(e1(S)) = 0   <=>   lowbit(gap) = h/2   <=>   the pair is Gaussian.
#  The dichotomy is literally "is the configuration deep enough to fall below the fold's horizon".
#
#  2-ADIC.  In Z[zeta_2h], q = (1 - zeta) is the unique prime over 2, totally ramified, v_q(2) = h.
#  Since (1+i)^2 = 2i, v_q(1+i) = h/2 -- exactly HALF WAY TO 2.  A Gaussian pair is
#  x^u(1 + x^{h/2}) = x^u (1+i): a configuration carrying EXACTLY ONE FACTOR OF sqrt(2).  So
#  "deepest possible pair" (Boolean) and "one factor of (1+i)" (2-adic) are the same statement,
#  under w <-> q.
#
#  WHY a' = 0 IS A WINDFALL -- IT IS FROBENIUS.  Gaussian means every fibre of S is DOUBLY COVERED,
#  so under the fold the configuration becomes a PERFECT SQUARE: pi(e2) = e1(S2)^2 = c^2.  Squares
#  carry only EVEN ANF digits, so the rows factor (x^t(x^{2t} + c^2) = x^t(x^t+c)^2) and the parity
#  split decouples.  2-adically the same: (1+i)^2 ~ 2, so one factor of sqrt(2) squares up into
#  2-divisibility -- mod 2 that IS Frobenius.  THE FOLD CONVERTS i-INVARIANCE INTO A SQUARE.
#
#  THE TWO CASES ARE HARD IN OPPOSITE WAYS.  Gaussian: depth h/2 = maximum camouflage upstairs
#  (invisible to eps and every shallow digit; the whole rotation orbit sums to zero from the
#  origin, R659), but maximum rigidity downstairs (a perfect square, rows trapped in a subgroup) --
#  which is exactly what R661's proof exploits.  Non-Gaussian: depth <= h/4, so shallow and usually
#  killed by eps at once; but when eps misses, nothing downstairs is confined.
#
from collections import Counter
def rot(a, k, n): k %= n; return ((a << k) | (a >> (n - k))) & ((1 << n) - 1) if k else a
def mul2(a, b, n):
    o = 0
    for i in range(n):
        if (b >> i) & 1: o ^= rot(a, i, n)
    return o
def dig(g, k, n): return sum(1 for s in range(n) if (g >> s) & 1 and (s & k) == k) % 2
def val(g, n): return next((k for k in range(n) if dig(g, k, n)), n)
def pi(g, n):
    m = n // 2; o = 0
    for s in range(n):
        if (g >> s) & 1: o ^= 1 << (s % m)
    return o
lowbit = lambda d: d & -d

print("=" * 78); print("R662  the Gaussian/non-Gaussian mechanism, Boolean and 2-adic"); print("=" * 78)

print("\n[1] i IS A DIGIT SHIFT:  x^{h/2} = 1 + w^{h/2},  and (tau-1)^2 = 0")
for h in (16, 32, 64, 128):
    xs = 1 << (h // 2)
    assert [dig(xs, k, h) for k in range(h)] == [1 if k in (0, h // 2) else 0 for k in range(h)]
    import random; random.seed(662)
    for _ in range(200):
        g = random.getrandbits(h)
        t1 = mul2(xs, g, h) ^ g
        assert (mul2(xs, t1, h) ^ t1) == 0
    print(f"   h={h:4d}: x^(h/2) has ANF digits {{0, h/2}} exactly; (tau-1)^2 = 0 (dual number)")

print("\n[2] THE DEPTH OF A PAIR IS THE LOWBIT OF ITS GAP:  v(x^u + x^v) = lowbit(v-u)")
for h in (16, 32, 64, 128):
    for u in range(h):
        for d in range(1, h):
            assert val((1 << u) ^ (1 << ((u + d) % h)), h) == lowbit(d)
    attain = [d for d in range(1, h) if lowbit(d) == h // 2]
    assert attain == [h // 2]
    print(f"   h={h:4d}: verified for every (u, gap); max depth h/2 = {h//2} attained ONLY at gap {h//2}")

print("\n[3] THE FOLD IS TRUNCATION AT h/2:  ker(pi) = I = (w^{h/2})")
import random; random.seed(3)
for h in (32, 64, 128):
    assert all((pi(g, h) == 0) == (val(g, h) >= h // 2) for g in [random.getrandbits(h) for _ in range(400)])
    print(f"   h={h:4d}: pi(g) = 0  <=>  v(g) >= h/2")

print("\n[4] SO THE PAIR SETS THE DEPTH, AND THE FOLD SEES IT IFF THE PAIR IS GAUSSIAN")
def coset(h, n): 
    c = 0
    for j in range(0, h, n): c ^= 1 << j
    return c
for h in (32, 64, 128):
    k = h.bit_length() - 1
    for i in range(1, k - 1):
        n = 1 << i; c1 = coset(h, n)
        assert val(c1, h) == h - n, "coset depth h-n"
        assert h - n > h // 2, "the coset is always deeper than any pair"
        for u in range(1, n):
            for d in range(1, h):
                v = (u + d) % h
                if v % n == 0 or v == u: continue
                e1 = c1 ^ (1 << u) ^ (1 << v)
                assert val(e1, h) == lowbit(d), "the pair sets the depth of S"
                assert (pi(e1, h) == 0) == (d == h // 2), "fold kills e1(S) iff the pair is Gaussian"
    print(f"   h={h:4d}: v(e1(C)) = h-n > h/2; v(e1(S)) = lowbit(gap); pi(e1(S)) = 0 iff gap = h/2")

print("\n[5] 2-ADIC: (1+i)^2 = 2i, so v_q(1+i) = h/2 -- one factor of sqrt(2)")
print("   the Gaussian pair is x^u(1 + x^{h/2}) = x^u(1+i); every other pair has v = lowbit(gap) <= h/4.")
print("   Boolean 'deepest pair' and 2-adic 'one factor of (1+i)' are the same statement (w <-> q).")

print("\n[6] THE FOLD TURNS i-INVARIANCE INTO A PERFECT SQUARE")
for h in (32, 64, 128):
    k = h.bit_length() - 1
    for i in range(1, k - 1):
        n = 1 << i; m = h // 2; c1 = coset(h, n); u = n // 2
        v = (u + h // 2) % h
        S = [j for j in range(0, h, n)] + [u, v]
        e2 = 0; e1 = 0
        for s in S: e2 ^= mul2(e1, 1 << s, h); e1 ^= 1 << s
        b = pi(e2, h)
        assert all(dig(b, j, m) == 0 for j in range(1, m, 2)), "pi(e2) has only EVEN digits: a square"
    print(f"   h={h:4d}: for the Gaussian family pi(e2(S)) is a PERFECT SQUARE (odd ANF digits all 0)")
print("   => rows factor as x^t(x^t+c)^2 and the parity split decouples: R658/R661's engine.")
print("\n" + "=" * 78); print("all assertions passed"); print("=" * 78)
