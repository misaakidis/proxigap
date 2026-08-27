# COMPLETE census of B_{j=3}(h) = { S subset Z/h, |S| >= 3 : all triple-sum fiber counts even }.
# Classify: family / single-class (=doubled) / other.
from itertools import combinations

def in_B(S, h):
    cnt = [0]*h
    for T in combinations(S, 3):
        cnt[sum(T) % h] ^= 1
    return not any(cnt)

def classify(S, h):
    S = sorted(S)
    ev = [c for c in S if c % 2 == 0]; od = [c for c in S if c % 2]
    if not ev or not od: return 'single-class'
    for P, Q in ((ev, od), (od, ev)):
        if len(P) == h//2 and len(Q) == 2 and (Q[0]-Q[1]) % 4 == 0:
            return 'family'
    return 'OTHER'

for h in (8, 16):
    from collections import Counter
    found = Counter(); others = []
    for m in range(3, h+1):
        for S in combinations(range(h), m):
            if in_B(S, h):
                cl = classify(S, h)
                found[(m, cl)] += 1
                if cl == 'OTHER': others.append(S)
    print(f"h={h}: B_j3 census by (mass, class): {dict(sorted(found.items()))}")
    for S in others[:12]: print("   OTHER:", S)
