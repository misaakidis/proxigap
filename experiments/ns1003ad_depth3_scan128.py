#!/usr/bin/env python3
"""
NS1003 section 61(c) -- the depth-3 question at conductor 128, two-point defects, every layer.

Section 57 refuted (K1+) with T = [0,32) \\ {0,16} at n = 64 (depth 2), and section 58 proved the
worst family's depth saturates at 2.  The handoff named the next data point: the full defect scan
at n = 128, |W| = 2, 0 in W, over ALL layers j.  This harness runs it (15 s) and asserts:
  - no record of any T = [0,64) \\ {0,w} at any layer reaches depth 3  (v >= 3h = 192);
  - depth 2 is reached exactly once, by the section-58 family (w = 32, j = 31) with v = 154 = 5h/2 - 6;
  - every record is nonzero  ((K1) holds on the family).
Validation only.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from ns1003y_ground_state import erec, val

def main():
    h = 64                                   # conductor n = 128
    hist, deep2, zero = {}, [], 0
    for w in range(1, h):
        T = [x for x in range(h) if x not in (0, w)]
        E = erec(T, h)
        for j in range(1, len(T)):
            if not any(E[j]): zero += 1; continue
            v = val(E[j], h); d = v // h
            hist[d] = hist.get(d, 0) + 1
            if d >= 2: deep2.append((w, j, v))
    print(f"n = 128, |W| = 2, all layers: {sum(hist.values())} records, zero records: {zero}")
    print(f"depth histogram: {dict(sorted(hist.items()))}; depth >= 2 at (w, j, v): {deep2}")
    assert zero == 0, "(K1) fails on the family"
    assert max(hist) == 2, "depth 3 reached"
    assert deep2 == [(32, 31, 154)], "the unique depth-2 record must be the section-58 family at the middle"
    print("PASS")

if __name__ == "__main__":
    main()
