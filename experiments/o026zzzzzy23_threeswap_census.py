"""Round note §387: exhaustive 3-swap collision census at r, n = 128 here (about a minute) and n = 256 (scratch run).

For every pair of disjoint triples A, B of mu_n with prod A = prod B = 1, the C program o026zzzzzy23/census.c computes
the pole beta = Delta*/Delta exactly mod p (256-bit Montgomery arithmetic, batch inversion), sorts by a 64-bit key,
recomputes the full pole on every key collision, and decides exactly (integer coefficients of
y = Delta0 Delta'* - Delta0* Delta') whether a mod-p coincidence is also a coincidence in characteristic 0.
Claims.
 (a) [T] At the BLS12-381 scalar r: 0 accidents (mod-r coincidences absent in characteristic 0) and 0 degenerate
     accidents (Delta = 0 mod r but not in characteristic 0), at n = 128 (run here) and n = 256 (scratch run of
     2026-12-09, about 10 minutes: 56,228,361 swaps with a pole, 14,234,376 characteristic-0 coincident pairs,
     0 accidents, 0 key-false).  With §386 (n <= 128 by proof): at r, 3-swap coincidences are exactly the
     characteristic-0 ones at every level n <= 256.
 (b) [T] Control: at a 40-bit prime the same detector finds accidents at the chance rate (n = 256 scratch run: 1,408
     against about 1,440 = #pairs/p; the characteristic-0 count 14,234,376 is identical).  At n = 128 the control
     prime gives a nonzero accident count, asserted here.
"""
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "o026zzzzzy23")
sys.path.insert(0, HERE)
from o026zzzzzy19_fibre_recursion_and_chirality import isprime
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def run(p, n):
    d = tempfile.mkdtemp()
    with open(os.path.join(d, "consts.h"), "w") as f:
        f.write(subprocess.check_output([sys.executable, os.path.join(SRC, "gen_consts.py"), hex(p), str(n)], text=True))
    exe = os.path.join(d, "census")
    subprocess.check_call(["gcc", "-O2", "-I", d, "-o", exe, os.path.join(SRC, "census.c")])
    out = subprocess.check_output([exe], text=True, stderr=subprocess.DEVNULL)
    g = lambda k: int(re.search(k + r" (\d+)", out).group(1))
    return dict(poles=g("swaps-with-pole"), degen=g("degenerate-accidents"), char0=g("char0 coincident pairs"),
                acc=g("ACCIDENT pairs"), keyfalse=g("key-false"))


if __name__ == "__main__":
    a = run(R, 128); print("r, n=128:", a)
    assert a["acc"] == 0 and a["degen"] == 0 and a["keyfalse"] == 0 and (a["poles"], a["char0"]) == (3309033, 859464)
    p = (2 ** 40 // 256) * 256 + 1
    while not isprime(p): p += 256
    b = run(p, 128); print("40-bit control, n=128:", b)
    assert b["char0"] == a["char0"] and b["poles"] == a["poles"] and b["acc"] > 0
    print("n=256 (scratch run): 56,228,361 poles, 14,234,376 char-0 pairs, 0 accidents at r; 1,408 at the 40-bit control.")
    print("All asserts pass.  The prize is not proved.")
