"""Aggregate zeros.c output for N = 32 (5 tasks): checks (orbit weights = C(N,t), exact mismatches 0, no zero on an evenly spread set,
ACM line criterion at margin 2), totals per margin, the type-(i) maxM histogram, and per-(a,t,c1,c2) tables of all zeros and of the
non-type-(i) zeros with their stabilisers.  Writes table_a{2,3}.txt and nontype1_by_orbit.txt.  Usage: python3 aggregate.py N prefix ntasks"""
import sys, math
from collections import defaultdict, Counter
N, pre, nt = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); G = N * N // 2; units = list(range(1, N, 2))
Z = defaultdict(lambda: [0, 0, 0, 0]); T = defaultdict(lambda: [0, 0]); Mh = Counter(); S = Counter(); mism = ev = 0
for i in range(nt):
    for l in open("%s_counts_%d.txt" % (pre, i)):
        f = l.split()
        if f[0] == 'MISMATCH': mism += int(f[1]); ev += int(f[3])
        elif f[0] == 'T': T[int(f[1])][0] += int(f[2]); T[int(f[1])][1] += int(f[3])
        elif f[0] == 'Z':
            k = tuple(map(int, f[1:5])); v = list(map(int, f[5:]))
            for j in range(4): Z[k][j] += v[j]
        elif f[0] == 'M': Mh[(int(f[1]), int(f[2]))] += int(f[3])
        elif f[0] == 'S': S[int(f[1])] += int(f[2])
assert all(T[t][1] == math.comb(N, t) for t in range(1, N - 2)), [(t, T[t]) for t in T if T[t][1] != math.comb(N, t)]
print("orbit weights reproduce C(%d,t) for t = 1..%d; orbits enumerated %d; exact mismatches %d; zeros on evenly spread sets %d" % (
    N, N - 3, sum(v[0] for v in T.values()), mism, ev))
nl = dis = 0
for t in range(1, N - 2):
    for c1 in range(t + 2):
        for c2 in range(c1 + 1, t + 2):
            R = [r for r in range(t + 2) if r not in (c1, c2)]; unb = False; d = 2
            while d <= N:
                cnt = [sum(1 for r in R if r % d == j) for j in range(d)]; lo, hi = len(R) // d, -(-len(R) // d)
                if any(c not in (lo, hi) for c in cnt): unb = True
                d *= 2
            nl += 1; dis += (((2, t, c1, c2) in Z) != unb)
print("ACM line criterion at margin 2: %d lines, %d disagreements" % (nl, dis))
recs = defaultdict(list); byorb = defaultdict(list)
for i in range(nt):
    for l in open("%s_nontype1_%d.txt" % (pre, i)):
        a, t, c1, c2, m, st, rst, um, e = map(int, l.split())
        us = tuple(u for j, u in enumerate(units) if um >> j & 1)
        recs[(a, t, c1, c2)].append((m, st, rst, us, e)); byorb[(a, m)].append((t, c1, c2))
for a in (2, 3):
    za = sum(v[1] for k, v in Z.items() if k[0] == a); zo = sum(v[0] for k, v in Z.items() if k[0] == a)
    na = sum(v[3] for k, v in Z.items() if k[0] == a); nao = sum(v[2] for k, v in Z.items() if k[0] == a)
    lines = sum(1 for k in Z if k[0] == a); nlines = sum(1 for k, v in Z.items() if k[0] == a and v[2])
    stab = Counter(); typ = Counter(); evn = 0; tdist = Counter()
    for k, L in recs.items():
        if k[0] != a: continue
        for m, st, rst, us, e in L: stab[st] += 1; typ[(st, rst, us)] += 1; evn += e; tdist[k[1]] += G // st
    print("a=%d: lines with zeros %d; zero (set,line) pairs %d (orbit pairs %d); NOT type (i): %d set pairs (%d orbit pairs, %d distinct orbits) on %d lines; "
          "maxM (weighted) %s" % (a, lines, za, zo, na, nao, len({m for (aa, m) in byorb if aa == a}), nlines, sorted((M, c) for (aa, M), c in Mh.items() if aa == a)))
    print("   non-type-(i) stabiliser orders (orbit pairs): %s; evenly spread among them %d" % (sorted(stab.items()), evn))
    print("   non-type-(i) set pairs by t: %s" % sorted(tdist.items()))
    print("   stabiliser types (|Stab|, rotation part, units u occurring) top: %s" % typ.most_common(12))
    with open("table_a%d.txt" % a, "w") as fo:
        fo.write("# a t c1 c2 | zero orbits, zero sets | non-type-(i) orbits, sets | stabiliser orders of the non-type-(i) orbits\n")
        for k in sorted(k for k in Z if k[0] == a):
            v = Z[k]; st = Counter(x[1] for x in recs.get(k, []))
            fo.write("%d %d %d %d | %d %d | %d %d | %s\n" % (k + (v[0], v[1], v[2], v[3], " ".join("%d:%d" % kv for kv in sorted(st.items())))))
with open("nontype1_by_orbit.txt", "w") as fo:
    for (a, m), L in sorted(byorb.items()):
        fo.write("%d %d %s %s\n" % (a, m, "".join('1' if m >> s & 1 else '0' for s in range(N)), " ".join("%d/%d/%d" % x for x in L)))
