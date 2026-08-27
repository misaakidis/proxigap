# THE CO-BALL LAW: branching collision supports are S = Z/h \ (B \ P), B a 2-adic ball (coset of 2^a Z),
# P a pair inside ONE HALF-BALL of B (or P empty when |B| = 2).
# (1) verify every predicted member solves the collision equation (all scales, h = 16, 32, 64)
# (2) verify census-completeness at h = 16 (predicted set == measured branching members)
from itertools import combinations

def in_B(S, h):
    cnt = [0]*h
    for T in combinations(S, 3):
        cnt[sum(T) % h] ^= 1
    return not any(cnt)

def predicted(h):
    out = []
    k = h.bit_length() - 1
    for a in range(1, k):            # ball scale: B = c + 2^a Z, |B| = h / 2^a
        size = h >> a
        for c in range(1 << a):
            B = [c + (i << a) for i in range(size)]
            if size == 2:
                M = B                 # P empty
                S = tuple(sorted(set(range(h)) - set(M)))
                out.append((a, S))
            else:
                # half-balls of B: split by next bit: elements with bit a equal
                for hb in (0, 1):
                    H = [x for x in B if ((x >> a) & 1) == hb]
                    for P in combinations(H, 2):
                        M = set(B) - set(P)
                        S = tuple(sorted(set(range(h)) - M))
                        out.append((a, S))
    return out

for h in (16, 32, 64):
    preds = predicted(h)
    ok = sum(1 for a, S in preds if in_B(S, h))
    from collections import Counter
    print(f"h={h}: predicted members {len(preds)} (by scale: {dict(Counter(a for a,_ in preds))}); solve the equation: {ok}/{len(preds)}")

# census completeness at h=16: branching measured members vs predicted
h = 16
measured = set()
for m in range(3, h+1):
    for S in combinations(range(h), m):
        ev = [c for c in S if c%2==0]; od=[c for c in S if c%2]
        if ev and od and in_B(S, h): measured.add(tuple(sorted(S)))
pred16 = set(S for _, S in predicted(h))
print(f"h=16: measured branching members {len(measured)}; predicted {len(pred16)}; equal: {measured == pred16}")
