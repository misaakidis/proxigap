from itertools import combinations
from math import comb, log2
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])
print("structural families at rung 2:  {e_1 = 0} (the crystal) vs {e_2 = 0}")
print(f"{'n':>4} {'s0':>4} {'|e1=0|':>9} {'rate':>7} {'|e2=0|':>9} {'rate':>7} "
      f"{'#bad g (j=2)':>13} {'#bad g (j=1)':>13} {'winner':>8}")
print("-"*92)
for n in [12, 14, 16, 18, 20, 22, 24]:
    s0 = n//2 + (n//2) % 2          # even s0 near n/2
    if s0 > n: continue
    p = find_p(n, 10**6); L = domain(n, p)
    c1 = c2 = 0; g1 = set(); g2 = set()
    for S in combinations(L, s0):
        e1 = 0; e2 = 0
        for i, x in enumerate(S):
            e1 = (e1 + x) % p
        for i in range(len(S)):
            for j in range(i+1, len(S)):
                e2 = (e2 + S[i]*S[j]) % p
        if e1 == 0: c1 += 1; g2.add(e2)
        if e2 == 0: c2 += 1; g1.add((-e1) % p)
    print(f"{n:>4} {s0:>4} {c1:>9} {log2(c1)/n if c1 else 0:>7.4f} {c2:>9} "
          f"{log2(c2)/n if c2 else 0:>7.4f} {len(g2):>13} {len(g1):>13} "
          f"{('j=1' if len(g1)>len(g2) else 'j=2' if len(g2)>len(g1) else 'tie'):>8}")
