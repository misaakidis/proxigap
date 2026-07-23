#!/usr/bin/env python3
"""
Completion sweep for the judge-corrected f=2 ceiling window (workflow wf_2a690104-61b
judge, MEDIUM correction): the archimedean ceiling uses the corpus convention
k = |supp f_D| <= 16 for disjoint m=8 pairs, so |N| <= (2k)^{n/4} = 32^8 = 2^40 and the
f=2 window is q^4 <= 2^40 => q <= 1024 (NOT 256, which is empirically falsified:
measured |R| up to ~2^34.9 on this config space).

This script runs the SAME census (imports f2_exceptional_check) on every f=2 prime
q in (260, 1024], q = 15,17,31 mod 32, closing the window exhaustively.
Appends to f2_ceiling_window_completion_out.txt.
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f2_exceptional_check as F

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "f2_ceiling_window_completion_out.txt")

def main():
    out = open(OUT, "w")
    def emit(s):
        print(s, flush=True); out.write(s + "\n"); out.flush()
    qs = [q for q in range(261, 1025)
          if F.is_prime(q) and q % 32 in (15, 17, 31)]
    emit(f"f=2 ceiling-window completion: corrected ceiling 32^8 = 2^40 (k=|supp|<=16),")
    emit(f"window q <= 1024; primes to test in (260,1024]: {qs} ({len(qs)} primes)")
    combos = F.build_combos()
    emit(f"[combos] N_bf = {combos.shape[0]}")
    for q in qs:
        t0 = time.time()
        F.analyze(combos, q, 2, f"f2-window", out)
        emit(f"[t] q={q} done in {time.time()-t0:.1f}s")
    emit("[done] window (260,1024] complete.")

if __name__ == "__main__":
    main()
