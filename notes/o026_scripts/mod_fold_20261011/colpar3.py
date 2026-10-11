import json, collections, sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026kt_square_waves import W_tree
n = 64
R = [json.loads(l) for l in open('acc64.jsonl')]
bit = lambda x, j: (x >> j) & 1
rows = []
for r in R:
    if not (W_tree(r['cs'], n) == 48 and r['p'] == 2 and r['sk'] == 44): continue
    cs = r['cs']
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    octo = sorted((c0 + 16 * j) % n for j in range(4))
    rest = sorted(k for k in cs if k not in octo)
    rows.append((c0, rest, r['fe']))
# per free point: digits 2..6 of (k - c0) mod 128 (bit 6 = whether k < c0 for lift-0 exponents)
tab = collections.defaultdict(collections.Counter)
for c0, rest, fe in rows:
    d = sorted(((k - c0) % 128) for k in rest)
    P = tuple(sum(bit(x, j) for x in d) % 2 for j in range(2, 7))
    tab[P][fe] += 1
print('octagon sk44: relative column parities P2..P6 (mod 128) -> fe')
for k in sorted(tab): print('  ', k, dict(tab[k]))
# finer: the free points' relative residues mod 32 plus the parity of digit 5 and 6 columns
tab = collections.defaultdict(collections.Counter)
for c0, rest, fe in rows:
    d = [((k - c0) % 128) for k in rest]
    shape = tuple(sorted(x % 16 for x in d))
    P5 = sum(bit(x, 4) for x in d) % 2; P6 = sum(bit(x, 5) for x in d) % 2; P7 = sum(bit(x, 6) for x in d) % 2
    tab[(shape, P5, P6, P7)][fe] += 1
print('octagon sk44: (free residues mod 16 rel. c0, P4, P5, P6) -> fe')
for k in sorted(tab): print('  ', k, dict(tab[k]))
