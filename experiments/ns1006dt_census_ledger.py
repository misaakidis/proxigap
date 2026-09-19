r"""Do the geometric series give the census the prize needs?  A ledger in bits.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 157.
Prize: n = 2^20, N = 2^19, log2 p = 254.857, eps* = 2^-128, budget A = log2(eps* p) = 126.857 bits of bad gammas per line.
  L1  incidences (sections 150, 155): one box gives <= t + 1, the fold tower S(a) ~ 2t, a line lies in <= N^2/a boxes by dimension count: all of it <= ~2^44 -- 80 bits under the budget
  L2  aliases (section 62): log2 E#{T} = log2 binom(n,t) - (a-1) log2 p is hugely negative at a*; threshold a_0 = n / log2 p
  L3  the census that decides (section 86 / section 27 of this note, O026): at 8192 the ternary attack 3^82 = 2^129.97 > A; at a* = 8193 the extremal census known is
      1.35 binom(128,62) = 2^124.52, and the budget allows 6.84 binom(128,62): margin 2.34 bits.  The tower over the fold levels is SUPER-geometric: binom(128,.), binom(64,.),
      binom(32,.) ... -- it is the EXPONENTS n/2^mu that form the geometric series, so only the leading coefficient K (how many top classes one line carries) matters.
      Closed form of the bracket [C]: s* = ceil(log2(c n / A)), c = (1/2) log2 3: the rung where the geometric series c n 2^-i of the exponents crosses the budget
All numbers asserted; nothing here is a proof (the census being the maximum over all lines is (R) + (K); the constant 1.35 is Step B).
"""
import math
lg = math.log2
n, N, lp, A = 1 << 20, 1 << 19, 254.857, 254.857 - 128
def lbinom(n, k): return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(2)
a = 8193; t = N - a
inc = lg(t + 1) + lg(N * N / a)
assert 43 < inc < 45 and A - inc > 80
print(f"L1  incidences at a*: one box t+1 = 2^{lg(t+1):.1f}, boxes per line <= N^2/a = 2^{lg(N*N/a):.1f}: at most 2^{inc:.1f}  vs budget 2^{A:.3f}  ({A-inc:.0f} bits under)")
al = lbinom(n, t) - (a - 1) * lp
assert al < -1e6 and abs(n / lp - 4114) < 1
print(f"L2  aliases at a*: log2 E#T = {lbinom(n,t):.0f} - {(a-1)*lp:.0f} = {al:.0f}; alias threshold a_0 = n/log2 p = {n/lp:.0f}")
c = 0.5 * lg(3)
att = 82 * lg(3); top = lbinom(128, 62) + lg(1.35); allow = A - lbinom(128, 62)
assert abs(att - 129.967) < 1e-3 and att > A and abs(top - 124.515) < 2e-3 and abs(A - top - 2.34) < 0.01 and abs(2 ** allow - 6.84) < 0.01
print(f"L3  at 8192: ternary attack 3^82 = 2^{att:.3f} > 2^{A:.3f};  at 8193: 1.35 binom(128,62) = 2^{top:.3f}, margin {A-top:.2f} bits; the budget allows {2**allow:.2f} binom(128,62)")
tower = [lbinom(128 >> m, 62 >> m) for m in range(4)]
print("    the tower over the fold levels, log2 binom(128/2^m, 62/2^m):", [round(x, 1) for x in tower], " -- ratios of consecutive terms:", [f"2^-{tower[m]-tower[m+1]:.0f}" for m in range(3)])
assert all(tower[m] - tower[m + 1] > 0.45 * (128 >> m) for m in range(3))                 # super-geometric: each term is the square root of the one before, roughly
s13 = math.ceil(lg(c * n / A)); assert s13 == 13 and (1 << s13) + 1 == a
print(f"    bracket [C]: s* = ceil(log2(c n / A)) = ceil({lg(c*n/A):.2f}) = {s13}, a* = 2^{s13} + 1 = {a}")
print("PASS L1-L3  the two incidence series are 80+ bits under the budget; the deciding census is a binomial coefficient times a constant K, and only the EXPONENTS form a geometric series")
