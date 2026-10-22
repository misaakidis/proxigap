"""o026wm: re-verification of the conductor-256 lattice package at the prize prime (spectral note §5.9999, experiment lane 2026-10-22).

L = {v in Z^(d/2) : sum_e v_e omega^e = 0 mod r}, the degree-one prime (r, zeta_d - omega) of Z[zeta_d] in the power basis,
r = BLS12-381 scalar field (255 bits), omega = 5^((r-1)/d) mod r.  Package: notes/o026_scripts/ce256_20261022/ (basis files,
best vectors, params, verify.py written by the experiment lane; copied here so the certificate is re-verifiable from the repo).

Claims checked (asserts):
  [T] conductor 128 (dim 64): the 64 saved rows generate L (every row in L, |det| = r), and COMPLETE unpruned enumeration finds
      no nonzero vector with norm^2 <= 64, so lambda_1^2 > 64 (heights predicted this; the lane also certified > 700 in 137 s).
  [T] conductor 256 (dim 128): the 128 saved BKZ-70 rows generate L; the 19 saved short vectors are in L; none is ternary;
      the shortest has norm^2 242 against the Gaussian heuristic 124.1; the full-enumeration node estimate for radius^2 128
      exceeds 2^95, so NOTHING is certified at conductor 256 (no ternary vector found = no counterexample).
Runtime: about 2 s (pure Python plus one 91-node fpylll enumeration).
"""
import json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.join(HERE, "..", "notes", "o026_scripts", "ce256_20261022")
r = 52435875175126190479447740508185965837690552500527637822603658699938581184513

def rows(prefix):
    return [list(map(int, l.split())) for l in open(os.path.join(PKG, prefix + "_basis.txt")) if l.strip()]

def member(v, omega):
    return sum(c * pow(omega, i, r) for i, c in enumerate(v)) % r == 0

for prefix, d in (("c128", 128), ("r256", 256)):
    P = json.load(open(os.path.join(PKG, prefix + "_params.json")))
    assert int(P["p"]) == r and P["N"] == d
    omega = int(P["omega"]); assert omega == pow(5, (r - 1) // d, r) and pow(omega, d // 2, r) == r - 1
    B = rows(prefix); assert len(B) == d // 2 and all(member(v, omega) for v in B)

out = subprocess.run([sys.executable, "verify.py", "c128", "--enum", "--radius2", "64"], cwd=PKG, capture_output=True, text=True).stdout
assert "|det| == p: True" in out and "COMPLETE (unpruned) enumeration: 0 vectors" in out, out
print("c128: rows generate L; complete enumeration below norm^2 64 is empty")

out = subprocess.run([sys.executable, "verify.py", "r256", "--enum"], cwd=PKG, capture_output=True, text=True).stdout  # refuses above 2^40 nodes, prints the estimate
assert "|det| == p: True" in out, out
vecs = [list(map(int, l.split())) for l in open(os.path.join(PKG, "r256_vectors.txt")) if l.strip() and not l.startswith("#")]
omega = pow(5, (r - 1) // 256, r)
norms = sorted(sum(c * c for c in v) for v in vecs)
assert all(member(v, omega) for v in vecs) and not any(all(abs(c) <= 1 for c in v) for v in vecs)
assert norms[0] == 242, norms[:3]
est = float(out.split("node estimate 2^")[1].split()[0]) if "node estimate 2^" in out else None
print(f"r256: {len(vecs)} short vectors in L, none ternary, shortest norm^2 {norms[0]} (GH 124.1); enumeration estimate 2^{est}")
assert est is not None and est > 95 and "refused" in out, out[-300:]
print("o026wm: conductor-128 emptiness below 64 re-verified; conductor 256: no ternary vector found, nothing certified")
