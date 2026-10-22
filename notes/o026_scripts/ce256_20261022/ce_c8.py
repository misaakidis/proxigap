"""Cube emptiness at conductor d for prime p: L = {v in Z^(d/2) : sum v_e a^e = 0 mod p}, a of order d.
Phases: LLL, BKZ with rising blocksize (record shortest vector, ternary check, membership check),
optional unpruned enumeration below radius^2 R2 (only if the fplll node estimate is small),
optional extreme-pruned enumeration rounds (probabilistic, labelled).  Results -> JSON + basis file.
usage: python3 ce.py <p> <d> <R2> <betas comma> <max_enum_nodes> <pruned_rounds> <tag>
"""
import sys, json, math, time, random
from fpylll import IntegerMatrix, LLL, BKZ, GSO, Enumeration, EnumerationError, FPLLL
from fpylll.algorithms.bkz2 import BKZReduction
from fpylll.fplll.pruner import Pruning
from fpylll.util import gaussian_heuristic

p = int(sys.argv[1]); d = int(sys.argv[2]); R2 = int(sys.argv[3])
betas = [(int(x.split(":")[0]), int(x.split(":")[1]) if ":" in x else 6) for x in sys.argv[4].split(",") if x]; max_nodes = float(sys.argv[5]); pruned_rounds = int(sys.argv[6]); tag = sys.argv[7]
n = d // 2
assert (p - 1) % d == 0
FPLLL.set_precision(200)

def order_d_element(p, d):
    # random g, a = g^((p-1)/d), check exact order d
    while True:
        g = random.randrange(2, p - 1)
        a = pow(g, (p - 1) // d, p)
        if pow(a, d // 2, p) != 1:
            return a
random.seed(1)
a = order_d_element(p, d)
apow = [pow(a, e, p) for e in range(n)]

def member(v): return sum(int(v[e]) * apow[e] for e in range(n)) % p == 0
def ternary(v): return all(abs(int(x)) <= 1 for x in v)
def norm2(v): return sum(int(x) * int(x) for x in v)

B = IntegerMatrix(n, n)
B[0, 0] = p
for e in range(1, n):
    B[e, 0] = (-apow[e]) % p
    B[e, e] = 1
log = open(f"{tag}.log", "a")
def out(*s):
    msg = " ".join(str(x) for x in s); print(msg); log.write(msg + "\n"); log.flush()
out(f"== p bits {p.bit_length()} d {d} n {n} R2 {R2} a={a}")
t0 = time.time()
LLL.reduction(B)
M = GSO.Mat(B); M.update_gso()
gh = gaussian_heuristic([M.get_r(i, i) for i in range(n)])
out(f"LLL done {time.time()-t0:.1f}s  GH lambda1^2 ~ {gh:.1f}  shortest row^2 {min(norm2(B[i]) for i in range(n))}")
res = {"p": p, "d": d, "n": n, "a": a, "R2": R2, "GH": gh, "phases": []}
bkz = BKZReduction(B)
best = None
for beta, loops in betas:
    t1 = time.time()
    par = BKZ.Param(beta, max_loops=loops, flags=BKZ.MAX_LOOPS | BKZ.GH_BND)
    bkz(par)
    rows = [[int(x) for x in B[i]] for i in range(n)]
    norms = [norm2(v) for v in rows]
    i0 = min(range(n), key=lambda i: norms[i])
    assert all(member(v) for v in rows), "membership failure"
    tern = [i for i in range(n) if ternary(rows[i])]
    below = [norms[i] for i in range(n) if norms[i] <= R2]
    best = (norms[i0], rows[i0])
    M = GSO.Mat(B); M.update_gso()
    prof = [M.get_r(i, i) for i in range(n)]
    out(f"BKZ-{beta} {time.time()-t1:.0f}s shortest^2 {norms[i0]} weight {sum(1 for x in rows[i0] if x)} maxabs {max(abs(x) for x in rows[i0])} "
        f"ternary_rows {len(tern)} rows_below_R2 {len(below)} logGS first/mid/last {math.log2(prof[0])/2:.2f}/{math.log2(prof[n//2])/2:.2f}/{math.log2(prof[-1])/2:.2f}")
    res["phases"].append({"beta": beta, "shortest2": norms[i0], "ternary_rows": len(tern), "rows_below_R2": sorted(below), "secs": time.time()-t1})
    if tern:
        out("TERNARY VECTOR IN LATTICE:", rows[tern[0]])
        res["ternary_found"] = rows[tern[0]]
    json.dump(res, open(f"{tag}.json", "w"), indent=1)
    with open(f"{tag}_basis.txt", "w") as f:
        for v in rows: f.write(" ".join(map(str, v)) + "\n")

# enumeration cost estimate for the full ball of radius^2 R2 (fplll node estimate from the GS profile)
M = GSO.Mat(B); M.update_gso()
r = [M.get_r(i, i) for i in range(n)]
try:
    pr = Pruning.run(R2, 2.0**60, [r], 1.0, flags=Pruning.GRADIENT)   # target prob 1 -> unpruned cost estimate
    full_cost = pr.expectation  # (not used)
except Exception as ex:
    pr = None
# manual node estimate: sum over levels of vol(ball_k(sqrt R2)) / prod last k GS norms
est = 0.0
for k in range(1, n + 1):
    logvol = (k / 2) * math.log2(math.pi) + (k / 2) * math.log2(R2) - math.log2(math.gamma(k / 2 + 1))
    logdet = 0.5 * sum(math.log2(x) for x in r[n - k:])
    est += 2 ** (logvol - logdet)
out(f"full enumeration node estimate (radius^2 {R2}): 2^{math.log2(est):.1f}")
res["enum_nodes_log2"] = math.log2(est)
json.dump(res, open(f"{tag}.json", "w"), indent=1)

if math.log2(est) <= math.log2(max_nodes):
    t2 = time.time()
    E = Enumeration(M, nr_solutions=10000)
    try:
        sols = E.enumerate(0, n, R2 + 0.5, 0)
        vecs = []
        for (nrm, coeffs) in sols:
            v = [0] * n
            for i, c in enumerate(coeffs):
                c = int(round(c))
                if c:
                    for e in range(n): v[e] += c * int(B[i][e])
            vecs.append((norm2(v), v))
        out(f"FULL ENUMERATION {time.time()-t2:.0f}s: {len(vecs)} vectors with norm^2 <= {R2}; ternary among them: {sum(1 for _, v in vecs if ternary(v))}")
        res["full_enum"] = {"count": len(vecs), "norms": sorted(set(x for x, _ in vecs)), "ternary": [v for _, v in vecs if ternary(v)]}
        if all(member(v) for _, v in vecs): out("all enumerated vectors verified in lattice")
    except EnumerationError:
        out(f"FULL ENUMERATION {time.time()-t2:.0f}s: EMPTY ball of radius^2 {R2}: lambda_1^2 > {R2} CERTIFIED (unpruned)")
        res["full_enum"] = {"count": 0, "certified_empty": True}
    json.dump(res, open(f"{tag}.json", "w"), indent=1)

# extreme pruning rounds (probabilistic)
if pruned_rounds > 0:
    t3 = time.time(); cum_fail = 1.0
    for rd in range(pruned_rounds):
        M = GSO.Mat(B); M.update_gso(); r = [M.get_r(i, i) for i in range(n)]
        pr = Pruning.run(R2, 2.0**35, [r], 0.05, flags=Pruning.GRADIENT)
        E = Enumeration(M, nr_solutions=1)
        try:
            sols = E.enumerate(0, n, R2 + 0.5, 0, pruning=pr.coefficients)
            nrm, coeffs = sols[0]
            v = [0] * n
            for i, c in enumerate(coeffs):
                c = int(round(c))
                if c:
                    for e in range(n): v[e] += c * int(B[i][e])
            out(f"PRUNED round {rd}: FOUND vector norm^2 {norm2(v)} ternary {ternary(v)} member {member(v)}: {v}")
            res.setdefault("pruned_found", []).append(v)
            break
        except EnumerationError:
            cum_fail *= (1 - pr.expectation)
            out(f"PRUNED round {rd}: none; per-round success prob {pr.expectation:.3f}; cumulative P(no vector | ball nonempty) <= {cum_fail:.3f}  [{time.time()-t3:.0f}s]")
        bkz.randomize_block(0, n, density=3)
        par = BKZ.Param(min(betas[-1][0], 50), max_loops=2, flags=BKZ.MAX_LOOPS | BKZ.GH_BND)
        bkz(par)
    res["pruned_cum_fail"] = cum_fail
    json.dump(res, open(f"{tag}.json", "w"), indent=1)
out("done", f"{time.time()-t0:.0f}s")
