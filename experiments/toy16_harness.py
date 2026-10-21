"""Harness for notes/TOY16_PRIZE_20261021.md — the 16-point prize RS[F_p, mu_16, 8], p = 114689, eps* = p^(-1/2).

Claims (asserted below):
  (H1) [P]+[T] Rung 2 is attacked: for u = x^9 + x^15, w = x^8 the bad sets are the 497 six-subsets of mu_16 with product -1 and the
       challenge is their sum; the distinct sums are 449 in Z[zeta_16] (= the signature count) and 449 at p under all 8 embeddings;
       449 > sqrt(p) = 338.66.
  (H2) [T] The extremal binomial pencils: rung 3 line u = e1 + e8, w = e3 + e6 has 23 bad sets and 22 challenges (21 mirror-family sets),
       rung 4 line u = e1 + e7, w = e3 - e5 has 6 (antipodal unions), in characteristic 0 and at p (all 8 embeddings).
  (H3) [P] Rung 3 is safe for every line: kmax(tau) = 6 on 528 triples and 5 on 32, sum 3328, so every line has at most 332 bad points,
       332 < 338.66 (exhaustive search in experiments/toy16_triple_bound.c over the 21 dihedral orbits of triples).
  (H4) [P] Rung 2 bound for every line: three quadratics (z - x_i)(z - x_j) are independent, so kmax <= 2 and Lambda <= 1456.
  (H5) [D] Scaling of the triple bound: Johnson bound A(16,6,5) <= 48; at N = 32 rung 3 the bound is 2^23.98 against 2^16.17; at the
       horizon (256, t = 125, a = 3) it is at least 2^244.
  (H6) [T] From the named longer runs in notes/o026_scripts/toy16_20261021/: the binomial census maxima 449, 22, 6, 4, 2, 0 at rungs 2-7,
       equal in char 0 and at p; at p the only differences are rung-2 accidents (117 lines, 306 events, extra sets only)
       (census_binomial.json, toy16_census.py, 9 min).
  (H7) [T] The nine extremal lines at every prime = 1 mod 16 below 2^18, all 8 primes above each (primes_sweep.json, toy16_primes.py,
       ~35 min): the attack line is exceptional at 82 primes, all <= 34129, by merges only; it beats sqrt(p') at all 2247 primes below
       201601; the rung-3 extremal lines are exceptional only at 17.
  (H8) [T] Octaves and fold (octaves_below.txt, toy16_octaves.py; octave_up.txt, toy16_line_count.c): mu_8 maxima 51, 6, 2; the fold
       x -> x^2 preserves Lambda from margin 2 (1560/506/586 at margin 1 -> 2); the extremal lines pulled back to mu_32 keep 449, 22, 6.
  (H9) [T] The bad-challenge list (bad_challenges_all.jsonl.gz, toy16_bad_challenges.py, 6 min): 2908 records, 52859 challenges, 154599
       witnesses verified by interpolation; the triple bound on all 560 triples without symmetry reduction (sum 3328); the census
       symmetry reduction exact on 194 random pencils (symmetry_check.txt, toy16_symmetry_check.py).
  (H10) [T] The whole census at 296 primes (sweepC_*.txt, toy16_census_sweep.c, 46 s per prime): class maxima equal char 0 except in
       small fields; highest rung attacked within the class is 4 at p = 17, 3 below 484, 2 elsewhere.
  (H11) [T] The tube reduction's gapped counts N(p; 16, j, j - 8) vanish for j = 9..15 while the rung-2 attack line has 449: the
       reduction bounds the model lines only (section 7b).
Runtime: about 1 minute (the C search dominates). Needs gcc.
"""
import itertools, json, math, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from toy16_primes import sigma, bad, gammas, root16, char0  # noqa: E402

p = 114689
g = root16(p)
SQ = math.sqrt(p)
OUT = os.path.join(HERE, "..", "notes", "o026_scripts", "toy16_20261021")

# (H1) the rung-2 attack in closed form
X = [pow(g, i, p) for i in range(16)]
S = [T for T in itertools.combinations(range(16), 6) if sum(T) % 16 == 8]
assert len(S) == 497
for j in range(1, 16, 2):
    z = pow(g, j, p)
    sums = {sum(pow(z, i, p) for i in T) % p for T in S}
    assert len(sums) == 449, (j, len(sums))
sig_count = 0
for c in itertools.product((0, 1, -1), repeat=8):
    w = sum(1 for x in c if x)
    if w % 2 or w > 6:
        continue
    s = sum(i + (8 if x == -1 else 0) for i, x in enumerate(c) if x)
    zeros = [i for i, x in enumerate(c) if x == 0]
    if any((s + sum(2 * a + 8 for a in P)) % 16 == 8 for P in itertools.combinations(zeros, (6 - w) // 2)):
        sig_count += 1
assert sig_count == 449
S0, lam0 = char0([(1, 0), (7, 0)], [(8, 0)], 2)
assert len(S0) == 497 and lam0 == 449 and 449 > SQ
print(f"(H1) rung 2 attack: 497 sets with product -1, 449 distinct sums (char 0 and all 8 embeddings at p) > sqrt(p) = {SQ:.2f}")

# (H2) extremal binomial pencils at rungs 3 and 4
for su, sw, a, nsets, lam in [([(1, 0), (8, 0)], [(3, 0), (6, 0)], 3, 23, 22), ([(1, 0), (7, 0)], [(3, 0), (5, 8)], 4, 6, 6)]:
    S0, l0 = char0(su, sw, a)
    assert (len(S0), l0) == (nsets, lam), (a, len(S0), l0)
    t = 8 - a
    for j in range(1, 16, 2):
        z = pow(g, j, p)
        sig = sigma(p, z, t)
        A, B, ok, Bnz = bad(sig, su, sw, a, t, p, z)
        idx = np.nonzero(ok & Bnz)[0]
        assert len(idx) == nsets and len(np.unique(gammas(A, B, idx, p))) == lam
Ts5 = list(itertools.combinations(range(16), 5))
sig = sigma(p, g, 5)
A, B, ok, Bnz = bad(sig, [(1, 0), (8, 0)], [(3, 0), (6, 0)], 3, 5, p, g)
mirror = [Ts5[i] for i in np.nonzero(ok & Bnz)[0] if sorted((-x) % 16 for x in Ts5[i]) == list(Ts5[i])]
assert len(mirror) == 21 and all(0 in T for T in mirror)
print("(H2) rung 3 line e1+e8 | e3+e6: 23 sets, 22 challenges, 21 mirror-family sets; rung 4 line: 6 antipodal unions")

# (H3) the triple bound, exhaustive search in C
exe = os.path.join(OUT, "toy16_triple_bound_h")
subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "toy16_triple_bound.c")], check=True)
orbits = {}
for tau in itertools.combinations(range(16), 3):
    c = min(tuple(sorted((s * x + r) % 16 for x in tau)) for r in range(16) for s in (1, -1))
    orbits.setdefault(c, []).append(tau)
assert len(orbits) == 21
total, hist = 0, {}
for rep, members in orbits.items():
    out = subprocess.run([exe, str(p), str(g), *map(str, rep)], check=True, capture_output=True, text=True).stdout.split()
    k = int(out[out.index("kmax") + 1])
    total += k * len(members)
    hist[k] = hist.get(k, 0) + len(members)
assert hist == {6: 528, 5: 32} and total == 3328 and total // 10 == 332 < SQ
print(f"(H3) rung 3, every line: sum kmax = {total}, at most {total // 10} bad points < {SQ:.2f}")

# (H4) rung 2: three quadratics (z - x_i)(z - x_j) on three distinct points are independent
for i, j, k in itertools.combinations(range(16), 3):
    qs = []
    for a_, b_ in ((i, j), (i, k), (j, k)):
        qs.append([X[a_] * X[b_] % p, (-X[a_] - X[b_]) % p, 1])
    M = qs
    det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
           + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])) % p
    assert det != 0
assert 2 * math.comb(16, 5) // 6 == 1456
print("(H4) rung 2, every line: kmax <= 2, Lambda <= 1456")

# (H5) scaling
assert (16 * ((15 * (14 // 3)) // 4)) // 5 == 48
b32 = math.comb(32, 11) * 10 / math.comb(13, 11)
assert abs(math.log2(b32) - 23.98) < 0.01 and abs(math.log2(math.sqrt(5440012289)) - 16.17) < 0.01
bh = math.comb(256, 123) * ((256 - 123) // 2) / math.comb(125, 123)
assert math.log2(bh) > 244
print(f"(H5) triple bound at N=32 rung 3: 2^{math.log2(b32):.2f} vs 2^16.17; at the horizon >= 2^{math.log2(bh):.1f} vs 2^126.86")

# (H6) the named longer runs
C = json.load(open(os.path.join(OUT, "census_binomial.json")))
assert C["nlines"] == 2780
maxima = [C["rungs"][str(a)]["max_lam0"] for a in range(2, 8)]
maxp = [C["rungs"][str(a)]["max_lamp"] for a in range(2, 8)]
assert maxima == [449, 22, 6, 4, 2, 0] and maxp == maxima, (maxima, maxp)
mism = [C["rungs"][str(a)]["mismatch_lines"] for a in range(2, 8)]
assert mism == [117, 0, 0, 0, 0, 0], mism
ev = [0, 0, 0]
for L, s0, l0, sp, lp in C["rungs"]["2"]["all"]:
    for s, l in zip(sp, lp):
        if (s, l) != (s0, l0):
            assert s > s0 and l > l0  # accidents only: extra sets, more challenges
            ev[0] += 1
assert ev[0] == 306
print(f"(H6) census of 2780 binomial pencil orbits: maxima {maxima} (char 0 = at p); rung-2 accidents in 117 lines, 306 events")

# (H7) the nine extremal lines at every prime = 1 mod 16 below 2^18 (primes_sweep.json, toy16_primes.py, ~35 min)
PS = json.load(open(os.path.join(OUT, "primes_sweep.json")))
exc = {k: sorted({e["p"] for e in v["exceptional"]}) for k, v in PS.items()}
assert len(exc["R2_449"]) == 82 and max(exc["R2_449"]) == 34129
assert all(e["extra"] == 0 and e["lost"] == 0 for e in PS["R2_449"]["exceptional"])  # the attack's bad sets never change
assert exc["R3_22"] == [17] and exc["R3_20"] == [17] and exc["R3_19"] == [17] and exc["R4_6"] == []
from toy16_primes import isprime  # noqa: E402
lam_at = {}
for e in PS["R2_449"]["exceptional"]:
    lam_at.setdefault(e["p"], {})[e["emb"]] = e["lam"]
below = [q for q in range(17, 201601, 16) if isprime(q)]
assert len(below) == 2247
assert all(max(lam_at.get(q, {}).get(j, 449) for j in range(1, 16, 2)) > math.sqrt(q) for q in below)
print("(H7) attack line exceptional only at 82 primes <= 34129 (merges only); attack holds at all 2247 primes = 1 mod 16 below 201601;"
      " rung-3 extremal lines exceptional only at 17")

# (H8) octaves and fold (octaves_below.txt from toy16_octaves.py; octave_up.txt from toy16_line_count.c)
ob = open(os.path.join(OUT, "octaves_below.txt")).read()
assert "rung 1 (t = 3): max Lambda at p = 51" in ob and "rung 2 (t = 2): max Lambda at p = 6" in ob and "rung 3 (t = 1): max Lambda at p = 2" in ob
assert "rung 1 -> 2: Lambda equal, all bad sets fold-closed 1560; Lambda equal with extra non-closed sets 506; Lambda larger 586" in ob
assert "rung 2 -> 4: Lambda equal, all bad sets fold-closed 2612; Lambda equal with extra non-closed sets 40; Lambda larger 0" in ob
assert "rung 3 -> 6: Lambda equal, all bad sets fold-closed 2652; Lambda equal with extra non-closed sets 0; Lambda larger 0" in ob
ou = open(os.path.join(OUT, "octave_up.txt")).read()
for s in ("N 32 a 4 t 12: bad sets 497, Lambda 449", "N 32 a 6 t 10: bad sets 23, Lambda 22", "N 32 a 8 t 8: bad sets 6, Lambda 6"):
    assert s in ou
print("(H8) mu_8 maxima 51, 6, 2; fold exact from margin 2; pull-backs to mu_32 keep 449, 22, 6")

# (H9) the bad challenges (bad_challenges_all.jsonl.gz from toy16_bad_challenges.py) and the 560-triple cross-check
import gzip  # noqa: E402
nrec = nch = npairs = 0
with gzip.open(os.path.join(OUT, "bad_challenges_all.jsonl.gz"), "rt") as f:
    for line in f:
        r = json.loads(line)
        nrec += 1; nch += r["Lambda"]; npairs += sum(len(v) for v in r["challenges"].values())
assert (nrec, nch, npairs) == (2908, 52859, 154599)
k560 = [int(l.split()[l.split().index("kmax") + 1]) for l in open(os.path.join(OUT, "kmax_114689_all560.txt")) if l.startswith("tau")]
assert len(k560) == 560 and sum(k560) == 3328
assert "symmetry reduction exact on 194" in open(os.path.join(OUT, "symmetry_check.txt")).read()
print("(H9) 2908 records, 52859 bad challenges, 154599 verified witnesses; all 560 triples sum 3328; symmetry reduction exact")

# (H10) the whole census at 296 primes (sweepC_*.txt from toy16_census_sweep.c: every prime < 2000, every fifth prime up to p)
import glob, collections  # noqa: E402
rows = collections.defaultdict(dict)
for fn in glob.glob(os.path.join(OUT, "sweepC_*.txt")):
    for line in open(fn):
        w = list(map(int, line.split()))
        if len(w) == 10:
            rows[w[0]][w[1]] = w[2:]
ps = sorted(q for q in rows if len(rows[q]) == 5)
assert len(ps) == 296 and sum(q < 2000 for q in ps) == 34
assert [q for q in ps if rows[q][3][0] != 22] == [17]
assert all(rows[q][4][0] == 6 and rows[q][5][0] == 4 and rows[q][6][0] == 2 for q in ps)
assert all(rows[q][2][0] == 449 for q in ps if q > 30000)
top = collections.Counter(max([a for a in (2, 3, 4, 5, 6) if rows[q][a][0] > math.sqrt(q)], default=None) for q in ps)
assert top == {4: 1, 3: 10, 2: 285}
print("(H10) census at 296 primes: rung-3 max 22 except p = 17, rungs 4-6 unchanged, rung-2 max 449 above 30000; highest attacked rung"
      " 4 (once), 3 (10 primes < 484), 2 (285)")
# (H11) the tube reduction's gapped counts vanish at the toy while the attack line has 449 bad challenges (section 7b)
def elem_sym(A):
    e = [1] + [0] * len(A)
    for i in A:
        for kk in range(len(A), 0, -1):
            e[kk] = (e[kk] + e[kk - 1] * X[i]) % p
    return e
for j in range(9, 16):
    h = j - 8
    assert not any(all(elem_sym(A)[i] == 0 for i in range(1, h + 1)) for A in itertools.combinations(range(16), j)), j
print("(H11) N(p; 16, j, j-8) = 0 for j = 9..15, against 449 bad challenges at j = 10: the tube reduction is model-case only")
print("all toy16 claims hold")
