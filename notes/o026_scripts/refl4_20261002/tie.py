# All 128 sheet lifts of the fold {1,17,33,49} + (5,37) + 9 at horizon 64: (w0, h2, h', v) and the prediction after a tie
# v = min(n + h', w0 + n/2) where h' is the second nonzero position of the carry digit.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shadow import build, val_level, mod_1pi, ord_at_1
from final_case import imag, x_coeffs
from itertools import product
from collections import Counter
n = 64; base = [1, 17, 33, 49, 5, 37, 9]
rows = Counter()
for bits in product([0, 1], repeat=7):
    ks = [((k + 64 * b + n) % (2 * n)) - n for k, b in zip(base, bits)]
    Q1, Q2, G = build(ks); Gpp = {e: (a // 2, b // 2) for e, (a, b) in G.items()}
    g = imag(Gpp); c = x_coeffs(g, 400)
    w0 = next(j for j in range(400) if c[j] % 2)
    carry = [j for j in range(w0) if c[j] % 4]
    h2 = carry[0] if carry else None; hp = carry[1] if len(carry) > 1 else None
    v = val_level(Gpp, n)
    tie = (w0 == n + h2)
    pred = min(n + hp, w0 + n // 2) if tie and hp is not None else (w0 if w0 < n + h2 else n + h2)
    rows[(w0, h2, hp, v, pred, v == pred, "tie" if tie else ("regime3" if w0 > n + h2 else "steep"))] += 1
for k, cnt in sorted(rows.items(), key=lambda kv: (kv[0][6], kv[0][0], kv[0][3])):
    print(cnt, "lifts:", dict(zip(["w0", "h2", "h'", "v", "pred", "ok", "regime"], k)))
