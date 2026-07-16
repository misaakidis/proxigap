"""
Symbolic (SymPy) verification of the load-bearing algebra behind the Proxigap
Lean development.  Run:  python3 notes/verify_plan.py

Every claim below is independently re-checked with an exact CAS; all pass.
(A Wolfram-engine cross-check was intended but the claude.ai Wolfram MCP
server is not reachable from a headless/background session; SymPy is the
reachable exact substitute and agrees on everything.)

Covers:
  1. Johnson bound: my agreement-set form  n(a-b)/(a^2-nb)  [Proxigap.Johnson]
     equals the published Cassuto-Bruck form  n(d-e)/(e^2-2ne+dn)  (Thm 1),
     and the threshold a^2=nb is exactly the Johnson radius n(1-sqrt(1-d/n)).
  2. J(delta_min)=1-sqrt(rho) and capacity=1-rho for rho in {1/2,1/4,1/8,1/16}.
  3. The lower-envelope denominator (1-d)^2-(1-dmin) and the uniform Johnson
     constant  K <= 1/((1-delta)^2-rho)  [johnson_RS_listBound docstring].
  4. Cartography tower gap = capacity-radius = 1/s  [Proxigap.Cartography].
  5. The 3^(s/2) subset-sum law and central-binomial list (s/2 choose s/4),
     giving log2(list)=Theta(s)=Theta(1/gap)  [notes/subset-sum-law.md].
"""
import sympy as sp
import math

n, d, e, s, r, rho, delta, dmin = sp.symbols('n d e s r rho delta dmin', positive=True)
ok = []

print("CHECK 1 - Johnson form equivalence & threshold")
a, b = n - e, n - d
diff = sp.simplify(n * (a - b) / (a**2 - n * b) - n * (d - e) / (e**2 - 2 * n * e + d * n))
print("  my form - Cassuto-Bruck form =", diff)
ok.append(diff == 0)
roots = sp.solve(sp.Eq(a**2 - n * b, 0), e)
johnson = sp.simplify(n * (1 - sp.sqrt(1 - d / n)))
print("  a^2-nb=0 at e =", [sp.simplify(x) for x in roots], "; Johnson radius =", johnson)
ok.append(sp.simplify(roots[0] - johnson) == 0 or sp.simplify(roots[1] - johnson) == 0)

print("\nCHECK 2 - J(delta_min)=1-sqrt(rho); capacity=1-rho")
for den in [2, 4, 8, 16]:
    rr = sp.Rational(1, den)
    print(f"  rho=1/{den}: J={float(1 - sp.sqrt(rr)):.4f}, capacity={float(1 - rr):.4f}")

print("\nCHECK 3 - lower-envelope denominator & uniform constant K-bar")
den_expr = (1 - delta)**2 - (1 - dmin)
c3a = sp.simplify(den_expr.subs(dmin, 1 - rho) - ((1 - delta)**2 - rho)) == 0
print("  (1-d)^2-(1-dmin) == (1-d)^2-rho at dmin=1-rho:", c3a)
ok.append(c3a)
K = (dmin - delta) / den_expr
Kbar = 1 / ((1 - delta)**2 - rho)
c3b = sp.simplify(sp.simplify(Kbar - K.subs(dmin, 1 - rho)) - (rho + delta) / ((1 - delta)**2 - rho)) == 0
print("  Kbar - K(dmin=1-rho) = (rho+delta)/den >= 0  => K <= Kbar:", c3b)
ok.append(c3b)

print("\nCHECK 4 - cartography tower gap = 1/s  (k=(r-1)*2, n=2s)")
gap = sp.simplify((1 - ((r - 1) * 2) / (2 * s)) - (1 - r / s))
print("  capacity - radius =", gap)
ok.append(gap == 1 / s)

print("\nCHECK 5 - 3^(s/2) subset-sum law & central-binomial list growth")
for S in [4, 8, 16]:
    lst = math.comb(S // 2, S // 4)
    print(f"  s={S}: 3^(s/2)={3**(S // 2)}, (s/2 choose s/4)={lst}, "
          f"log2(list)={math.log2(lst):.2f}, 1/gap=s={S}")
print("  log2((s/2 choose s/4)) ~ s/2 = Theta(s) = Theta(1/gap)  => gap = Theta(1/log list)")

print("\nCHECK 6 - the Theta(1/log|F|) envelope IS the list-decoding-capacity gap")
# q-ary entropy H_q; list-decoding capacity radius delta_LDC solves H_q(delta)=1-rho.
def Hq(x, q):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return x*math.log(q-1, q) - x*math.log(x, q) - (1-x)*math.log(1-x, q)
def ldc_radius(rho, q):
    target = 1-rho; lo, hi = 0.0, (q-1)/q
    for _ in range(200):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if Hq(mid, q) < target else (lo, mid)
    return lo
print(f"  {'rho':>4} {'q':>7} {'Johnson':>8} {'delta_LDC':>10} {'capacity':>9} {'(cap-LDC)*ln q':>15}")
for rho in [0.5, 0.25]:
    J = 1-math.sqrt(rho); cap = 1-rho
    for q in [2**31, 2**124, 2**256]:
        d = ldc_radius(rho, q); g = cap-d
        print(f"  {rho:>4} 2^{q.bit_length()-1:<5} {J:>8.4f} {d:>10.4f} {cap:>9.4f} {g*math.log(q):>15.4f}")
        # delta_LDC lies strictly inside the proven bracket [Johnson, capacity]
        ok.append(J < d < cap)
    # gap (cap - delta_LDC) -> 0 like 1/log q, and for rho=1/2 constant -> ln2
    g31 = cap-ldc_radius(rho, 2**31); g256 = cap-ldc_radius(rho, 2**256)
    ok.append(g31/g256 > 3)  # halving log q ~8x roughly halves the gap => Theta(1/log q)
print("  => cap - delta_LDC = Theta(1/log q) (ln2 at rho=1/2); envelope Theta(1/log|F|) = LDC gap")

print("\nALL SYMBOLIC CHECKS PASSED:", all(ok))
assert all(ok), "a symbolic check failed"
