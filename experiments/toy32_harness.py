"""Harness for notes/TOY32_PRIZE_20261021.md — the 32-point prize RS[F_p, mu_32, 16], p = 5440012289, eps* = p^(-1/2), threshold 73756.

Claims (asserted below):
  (H1) [P]+[T] Rung 2 is attacked: the line u = x^31 + x^17, w = x^16 has 14732005 bad sets and 5992353 distinct challenges in
       characteristic 0 (completable signatures; toy32_signatures.c, recomputed here, ~1 min), all distinct at p under the 16 embeddings,
       far above sqrt(p) = 73756.
  (H2) [T] Census of the 3375 pull-back-direction pencils (w = x^16, u with <= 2 terms, mu_32 coefficients) at p
       (pb_t13..pb_t10.txt from toy32_pullback_census.c, 5-50 min per rung): lines with a bad set 251, 251, 33, 33 and maxima 449, 449,
       4, 4 at rungs 3, 4, 5, 6; lines that are not pull-backs from mu_16 reach at most 80, 56, 1, 1. Two rung-6 lines recomputed by
       toy16_line_count.c agree (validate_t10.txt).
  (H3) [T] Rung-3 candidates (mirror_candidates_r3.txt from toy32_line_dfs.c): the best is e1 + e16 | e3 + e14 with 4890 challenges;
       its anatomy (mirror_e1e16_e3e14_sets.txt): 5821 bad sets, all 5005 members of {1} u six mirror pairs bad (4574 values), the
       other 816 sets in mirror pairs adding 316 values.
  (H4) [P] Counting bounds against 2^16.17: Johnson A(32, 2a, t) = 2^20.58, 2^16.96, 9585, 659 at rungs 3-6; the 11-subset bound at
       rung 3 >= 2^23.98.
  (H5) [D] The margins table of section 2b (reflection family about -4 bits at every matched octave; Klein -6.2 at 32, -1.3 at 64).
  (H6) [P] Rung 4, far lines: Delsarte LP A(32, 8, 12) <= 86570.4 with an exact rational dual certificate (0.23 bits above the
       threshold); sanity A(24,8,8) = 759, A(24,8,12) = 2576, A(23,8,7) = 253; rung 3: A(32, 6, 13) <= 1264544.
  (H7) [P] RM(2,5) has 13888 weight-12 words (pairwise intersections <= 8), so A(32, 8, 12) >= 13888.
  (H8) [T] Rung 4: the 16 inversion-symmetric rung-3 leaders give at most 14 (mirror_candidates_r4.txt); best known line 449.
  (H9) [T] The level-2 line of lane F (o026gb.line_for(32, 16)), recomputed at the toy prime: rung 3: 6271 challenges (55310 sets),
       rung 4: 280, rung 5: 167, rung 6: 0 (level2_r*.txt from toy32_line_dfs.c); the rung-3 leader, 3.56 bits below the threshold.
Runtime: about 1 minute. Needs gcc.
"""
import math, os, subprocess, collections

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "notes", "o026_scripts", "toy32_20261021")
p = 5440012289
TH = math.sqrt(p)
assert round(TH) == 73756

# (H1)
exe = os.path.join(OUT, "toy32_signatures_h")
subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "toy32_signatures.c")], check=True)
out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout
assert "bad sets 14732005, distinct challenges (char 0) 5992353" in out
assert "minimum number of distinct challenges 5992353" in out
assert 5992353 > TH
print("(H1) rung-2 attack on mu_32: 14732005 sets, 5992353 challenges > 73756")

# (H2)
expect = {13: (251, 449, 80), 12: (251, 449, 56), 11: (33, 4, 1), 10: (33, 4, 1)}
for t, (nl, mx, mxnon) in expect.items():
    rows = [tuple(map(int, l.split())) for l in open(os.path.join(OUT, f"pb_t{t}.txt"))]
    pull = [r for r in rows if r[0] % 2 == 0 and r[1] % 2 == 0 and (r[2] == -1 or r[2] % 2 == 0)]
    non = [r for r in rows if r not in pull]
    assert len(rows) == nl and max(r[4] for r in rows) == mx and max(r[4] for r in non) == mxnon, (t, len(rows))
v = open(os.path.join(OUT, "validate_t10.txt")).read()
assert v.count("bad sets 1104, Lambda 4") == 2
rows10 = {(r[0], r[1], r[2]): r[3:] for r in (tuple(map(int, l.split())) for l in open(os.path.join(OUT, "pb_t10.txt")))}
assert rows10[(8, 0, -1)] == (1104, 4) and rows10[(4, 12, 4)] == (1104, 4)
print("(H2) pull-back census: maxima 449, 449, 4, 4 at rungs 3-6; non-pull-backs at most 80, 56, 1, 1; rung-6 lines cross-checked")

# (H3)
lam = [int(l.split("Lambda")[1]) for l in open(os.path.join(OUT, "mirror_candidates_r3.txt")) if l.startswith("line")]
assert len(lam) == 16 and max(lam) == 4890 and lam[1] == 4890
sets = collections.defaultdict(list)
for l in open(os.path.join(OUT, "mirror_e1e16_e3e14_sets.txt")):
    if l.startswith("SET"):
        _, L, g, m = l.split(); m = int(m)
        sets[int(g)].append(tuple(i for i in range(32) if m >> i & 1))
allT = [T for v_ in sets.values() for T in v_]
mirror = lambda T: tuple(sorted((-x) % 32 for x in T)) == T
fam = [T for T in allT if mirror(T) and 0 in T and 16 not in T]
famvals = {g for g, v_ in sets.items() if any(mirror(T) and 0 in T and 16 not in T for T in v_)}
assert len(allT) == 5821 and len(sets) == 4890 and len(fam) == 5005 == math.comb(15, 6) and len(famvals) == 4574
nonfam = [(g, T) for g, v_ in sets.items() for T in v_ if not (mirror(T) and 0 in T and 16 not in T)]
assert len(nonfam) == 816 and all(tuple(sorted((-x) % 32 for x in T)) in sets[g] for g, T in nonfam)
print("(H3) rung-3 leader e1+e16 | e3+e14: 4890 challenges; 5005 family sets all bad (4574 values) + 816 mirror-paired sets (316 values)")

# (H4)
def johnson(n, d2, w):
    delta = d2 // 2
    return n // delta if w == delta else (n * johnson(n - 1, d2, w - 1)) // w
assert [johnson(32, 2 * a, 16 - a) for a in (3, 4, 5, 6)] == [1568898, 127336, 9585, 659]
assert johnson(32, 6, 13) > TH and johnson(32, 8, 12) > TH and johnson(32, 10, 11) < TH
assert abs(math.log2(math.comb(32, 11) * 10 / math.comb(13, 11)) - 23.98) < 0.01
print("(H4) counting: far-line Johnson bounds 2^20.58, 2^16.96 (fail), 9585, 659 (safe); 11-subset bound 2^23.98 (fails)")

# (H5)
for N, mir in ((16, 4.39), (32, 12.29), (64, 27.98), (128, 59.58), (256, 123.13)):
    th = (math.log2(math.comb(N, N // 2)) + 3.18) / 2
    assert abs(math.log2(math.comb(N // 2 - 1, N // 4 - 2)) - mir) < 0.01 and -4.4 < mir - th < -3.8
assert abs(math.log2(1030) - (math.log2(math.comb(32, 16)) + 3.18) / 2 + 6.16) < 0.02
assert abs(math.log2(1686268908) - (math.log2(math.comb(64, 32)) + 3.18) / 2 + 1.27) < 0.02
print("(H5) margins: reflection family -3.8..-4.4 bits at every matched octave; Klein -6.16 (32), -1.27 (64)")

# (H6) the Delsarte bound for far lines at rung 4, with an exact rational dual certificate
import sys  # noqa: E402
sys.path.insert(0, HERE)
from toy32_delsarte import delsarte  # noqa: E402
for n, w, d, known in [(24, 8, 4, 759), (24, 12, 4, 2576), (23, 7, 4, 253)]:
    pr, cert, _ = delsarte(n, w, d)
    assert abs(float(cert) - known) < 1e-3
pr, cert, _ = delsarte(32, 12, 4)
assert 86570 < float(cert) < 86571 and float(cert) > TH and math.log2(float(cert) / TH) < 0.24
pr3, cert3, _ = delsarte(32, 13, 3)
assert 1264543 < float(cert3) < 1264545
print(f"(H6) Delsarte: A(32,8,12) <= {float(cert):.1f} (exact certificate; 0.23 bits above 73756); A(32,6,13) <= {float(cert3):.0f}")

# (H7) RM(2,5) has 13888 words of weight 12; minimum distance 8 makes them pairwise meet in <= 8 points: A(32,8,12) >= 13888
import itertools  # noqa: E402
pts = list(itertools.product([0, 1], repeat=5))
mons = [()] + [(i,) for i in range(5)] + list(itertools.combinations(range(5), 2))
rows = [sum(1 << j for j, pt in enumerate(pts) if all(pt[i] for i in m)) for m in mons]
wd = collections.Counter()
for c in range(1 << len(rows)):
    v = 0
    for b in range(len(rows)):
        if c >> b & 1:
            v ^= rows[b]
    wd[bin(v).count("1")] += 1
assert dict(wd) == {0: 1, 8: 620, 12: 13888, 16: 36518, 20: 13888, 24: 620, 32: 1}
print("(H7) RM(2,5) weight distribution verified: 13888 weight-12 words, so 13888 <= A(32,8,12)")

# (H8) rung 4: the best lines found (pull-back census 449; the rung-3 reflection leaders give at most 14)
lam4 = [int(l.split("Lambda")[1]) for l in open(os.path.join(OUT, "mirror_candidates_r4.txt")) if l.startswith("line")]
assert len(lam4) == 16 and max(lam4) == 14
print("(H8) rung 4: inversion-symmetric rung-3 leaders give at most 14; best known rung-4 line 449 (7.4 bits below the threshold)")
# (H9) the level-2 line of lane F (o026gb.line_for(32, 16)) recomputed at the toy prime (level2_r*.txt from toy32_line_dfs.c)
want = {3: (55310, 6271), 4: (4284, 280), 5: (189, 167), 6: (0, 0)}
for a, (nsets, lam_) in want.items():
    txt = open(os.path.join(OUT, f"level2_r{a}.txt")).read()
    assert f"bad sets {nsets} Lambda {lam_}" in txt, (a, txt)
U = "16 " + " ".join(f"{2 * i + 1} {i} {2 * i + 2} {i + 16}" for i in range(8))
assert open(os.path.join(OUT, "level2_args.txt")).read().split() == (U + " 4 1 0 2 16 15 7 16 23").split()
assert 6271 < TH and abs(math.log2(TH / 6271) - 3.56) < 0.01
print("(H9) level-2 line: rung 3 6271 (55310 sets), rung 4 280, rung 5 167, rung 6 0; rung-3 leader 3.56 bits below the threshold")
print("all toy32 claims hold")
