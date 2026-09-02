"""O026z -- THE LIFT SUB-CASE OF THE EVEN-SPLIT LAW: reductions, one proved digit, and the pure reflection  [P + M].

Odd-odd pair (A, B) with A a LIFT (one sub-half empty, a = (a', 0)).  From the exact reflection (O026 §29 addendum):
   N_A = 0  =>  (alpha)  E2'_B = e2(B') + eta' e2(B'') = 0     and     (beta)  gamma(b)_e = gamma(b)_o
   i.e. y^{-1} e2(B) and y^{-1} gamma(b) are both squares (Frobenius images).  Then A' is pinned: e2(A') = eta'(b'b'' + gamma(b)_o), gamma'(a') = eta' gamma(b)_o.
 (1) BOTH HALVES LIFTS OF THE SAME PARITY  =>  mass 2  [P]:  the pincer forces a' e2(B') = e2(A') b' = 0, so both are points (point theorem).
 (2) (alpha) & (beta)  =>  |B| = 1   [M, exhaustive N = 16: 192 odd 9-sets satisfy (alpha), none satisfies (beta)];
     with k = v'(b'') (the even sub-half's sum depth), (beta) at digit k+1 reads  [b' Gamma'(b')]_{k+1} = 1  [P]
     (P = b'+Q, Q = b''; P^2 gamma'(P) = b'^2 gamma'(b') + (depth >= k+1 terms whose digit k+1 is k mod 2); the other terms of the E/N-laws
     contribute 1 and k mod 2), impossible for k <= 2 because Gamma'(unit) in (w'^4): the failure digit is k+1 = 2 for k = 1 (64 sets), 4 for k = 3 (128 sets).
 (3) THE PURE REFLECTION (alpha) alone has many solutions: e2(U) = eta e2(V) for U odd, V even (n = 8: 96 nontrivial; n = 16: 20k),
     including sigma3-dilated intervals: sigma3(e2([0,m+1))) = eta e2([0,m)) for m = 4 (e.g. U = 3*[0,5), V = [0,4)).  So (beta) is what kills.
Run: python3 experiments/o026z_lift_subcase.py   (~1 min)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026i_harmonics import harmonics
from o026b_spine_defect import ek, depth, sigma3
from collections import Counter, defaultdict
N = 16; n = 8
# (1) both halves lifts of the same parity: S = 4A' u (4B'+1) phase  <=>  e2(A') = e2(B') = 0 etc. -> exhaustive over odd A', B' in Z/8
import itertools
cnt = 0
for mA in range(1, 1 << n):
    if bin(mA).count('1') % 2 == 0: continue
    for mB in range(1, 1 << n):
        if bin(mB).count('1') % 2 == 0: continue
        A = [4 * j for j in range(n) if mA >> j & 1]; B = [4 * j + 1 for j in range(n) if mB >> j & 1]
        S = sorted(A + B)
        if len(S) < 6: continue
        v = [0] * 32
        for a, b, c in itertools.combinations(S, 3): v[(a + b + c) % 32] ^= 1
        assert any(v); cnt += 1
print(f"(1) both halves lifts of the same parity: no phase member of mass >= 6 among {cnt} pairs (h = 32)")
# (2) (alpha) & (beta) at N = 16, and the failure digit k+1
C = Counter(); D = Counter()
for m in range(1, 1 << N):
    if bin(m).count('1') % 2 == 0: continue
    B = [j for j in range(N) if m >> j & 1]; h = harmonics(B, N)
    if any(h['E2p']): continue
    same = h['ge'] == h['go']; C[(len(B), same)] += 1
    if len(B) >= 3:
        B1 = [b // 2 for b in B if b % 2 == 0]; B2 = [b // 2 for b in B if b % 2]
        Q = B2 if len(B1) % 2 else B1; q = ek(Q, 1, n); k = depth(q, n) if any(q) else n
        d = next((j for j in range(n) if h['ge'][j] != h['go'][j]), n); D[(k, d)] += 1
assert C == Counter({(1, True): 16, (9, False): 192}) and D == Counter({(1, 2): 64, (3, 4): 128}), (C, D)
print("(2) (alpha): (|B|, beta holds) ->", dict(C), "; (k, failure digit of beta) ->", dict(D))
# (3) the pure reflection and the interval identity
byE2 = defaultdict(list)
for m in range(1 << n):
    byE2[tuple(ek([j for j in range(n) if m >> j & 1], 2, n))].append(m)
sols = 0
for mV in range(1 << n):
    V = [j for j in range(n) if mV >> j & 1]
    if len(V) % 2: continue
    e = ek(V, 2, n); target = tuple(e[(i - 1) % n] for i in range(n))
    sols += sum(1 for mU in byE2.get(target, []) if bin(mU).count('1') % 2 == 1 and mU.bit_count() > 1)
assert sols == 96
ok = [m for m in range(2, 12) if sigma3(ek(list(range(m + 1)), 2, 16), 16) == [ek(list(range(m)), 2, 16)[(i - 1) % 16] for i in range(16)]]
print(f"(3) pure reflection at n = 8: {sols} nontrivial solutions; interval identity sigma3(e2([0,m+1))) = eta e2([0,m)) at n = 16 holds for m in {ok}")
print("all assertions passed")
