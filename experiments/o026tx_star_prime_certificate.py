"""o026tx -- the (star') certificate at BLS12-381: the attack half of the answer point at the named prime.

(star') (O026 section 157; THE_PROOF_CHAIN_20260920 section 3): the rank-84 lattice
    L = {v in Z^84 : sum_j v_j g^(a_j) = 0 mod r},   r the BLS12-381 scalar field order, g a primitive 256th root of unity mod r,
    a_j the 82 exponents of the chosen antipodal classes followed by the parity gadget 127, 126,
has no non-zero vector in the box |v_j| <= 2 (j < 82), |v_j| <= 1 (j = 82, 83).  Then the 3^82 = 2^129.96 ternary certificates of the
two-term line at rung 8192 are pairwise distinct mod r, which exceeds eps*|F| = 2^126.86, so rung 8192 is attacked at BLS12-381 and
delta*_C <= 1/2 - 8193/2^20 there.

The exact enumeration (notes/o026_scripts/star/star_count.c, no heuristic pruning, a rigorous Hoelder cut with floating-point margin
TOL = 1e-6, every leaf re-tested in exact integer arithmetic) ran from 2026-09-20 to 2026-09-24 on the BKZ-60 basis
basis_bkz60v.txt and finished COMPLETE: 145534 jobs, 2 666 853 727 256 + 190 752 nodes, 0 lattice vectors reaching a leaf, 0 in the
box.  The record is notes/o026_scripts/star/RESULT_bkz60_20260924.md; the run logs are gitignored and checked here when present.

Claims.
  (1) [P, exact arithmetic] basis_bkz60v.txt spans L: every row lies in L and |det| = r.
  (2) [T] its FNV-1a hash in star_count.c's convention is 435dd710ec3e27db, the hash in the run's state header.
  (3) [T] the record states COMPLETE, 145534 jobs, 0 leaves, no box vector; when the logs are present: done.log has 145534 distinct
          jobs, the header hash above, a leaf total of 0 and the recorded sha256, progress.log ends COMPLETE, findings.log has no
          'VECTOR IN THE BOX' line.
  (4) [P] 3^82 > 2^126.857: the restricted ternary family alone exceeds the budget at BLS12-381.
Runtime: about 10 s (the determinant).
"""
import hashlib
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STAR = os.path.join(HERE, "..", "notes", "o026_scripts", "star")
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
DONE_SHA256 = "5f82a89695b580a1271369ccb2d07fe2568a3ac775e2042d0fd1010e01d00dcb"
HASH = 0x435dd710ec3e27db


def lattice_exponents():
    zeta = pow(7, (r - 1) // 256, r)
    assert pow(zeta, 128, r) == r - 1
    G = {0, 1, 2, 4, 8, 16, 32, 64}
    parity = {126, 127}
    couples = set()
    for a in range(65, 83):
        couples |= {a, 128 - a}
    C0 = G | parity | couples
    A0 = [a for a in range(128) if a not in C0]
    assert len(A0) == 82
    return zeta, A0 + [127, 126]


def load_basis(path):
    rows = []
    for line in open(path):
        line = line.strip(" []\n")
        if line:
            rows.append([int(x) for x in line.split()])
    return rows


def det_bareiss(M):
    M = [row[:] for row in M]
    n, sign, prev = len(M), 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def fnv(rows):
    h = 1469598103934665603
    for row in rows:
        for v in row:
            h ^= v & 0xFFFFFFFFFFFFFFFF
            h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def main():
    zeta, idx = lattice_exponents()
    w = [pow(zeta, a, r) for a in idx]
    rows = load_basis(os.path.join(STAR, "basis_bkz60v.txt"))
    assert len(rows) == 84 and all(len(x) == 84 for x in rows)
    assert all(sum(a * b for a, b in zip(v, w)) % r == 0 for v in rows)
    assert abs(det_bareiss(rows)) == r
    print("(1) basis_bkz60v.txt: 84 rows in L, |det| = r exactly")
    assert fnv(rows) == HASH
    print(f"(2) basis hash {fnv(rows):016x}")

    rec = open(os.path.join(STAR, "RESULT_bkz60_20260924.md")).read()
    for needle in ("COMPLETE", "145534 jobs", "leaves: 0", "VECTOR IN THE BOX: none", DONE_SHA256, f"{HASH:016x}"):
        assert needle in rec, needle
    print("(3) record: COMPLETE, 145534 jobs, 0 leaves, no box vector")
    run = os.path.join(STAR, "run_bkz60")
    if os.path.isdir(run):
        done = os.path.join(run, "done.log")
        lines = open(done).read().splitlines()
        hdr = lines[0].split()
        assert hdr[0] == "H" and int(hdr[1], 16) == HASH and int(hdr[3]) == 145534
        jobs = {int(x.split()[1]) for x in lines[1:] if x.startswith("J ")}
        leaves = sum(int(x.split()[3]) for x in lines[1:] if x.startswith("J "))
        assert len(jobs) == 145534 and jobs == set(range(min(jobs), min(jobs) + 145534)) and leaves == 0
        assert hashlib.sha256(open(done, "rb").read()).hexdigest() == DONE_SHA256
        assert open(os.path.join(run, "progress.log")).read().rstrip().splitlines()[-1].split("  ", 1)[1].startswith("COMPLETE")
        assert "VECTOR IN THE BOX" not in open(os.path.join(run, "findings.log")).read()
        print("    logs present and consistent: 145534 distinct jobs, leaf total 0, sha256 matches, COMPLETE, no box vector")
    else:
        print("    run logs not present in this checkout (gitignored); the record's hashes are the reference")

    assert 82 * math.log2(3) > 126.857
    print(f"(4) 3^82 = 2^{82 * math.log2(3):.2f} > eps*|F| = 2^126.857")


if __name__ == "__main__":
    main()
    print("all claims hold")
