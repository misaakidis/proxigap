import json, itertools, collections
n = 64; M = 6
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
R = [json.loads(l) for l in open('census64.jsonl')]
def tiles_of(cs):
    occ = collections.defaultdict(list)
    for c in cs: occ[c % (n // 2)].append(c)
    return occ
def word(cs):
    """binary tile word: for each tile label t (k mod n/2), occupancy and the within-tile bit (bit M-1 of the class)."""
    occ = tiles_of(cs)
    return {t: sorted((c >> (M - 1)) & 1 for c in v) for t, v in occ.items()}
# the square class in tile language
tab = collections.Counter()
for cs, p, o, off, excT in R:
    occ = tiles_of(cs)
    full = sorted(t for t, v in occ.items() if len(v) == 2)
    singles = sorted(t for t, v in occ.items() if len(v) == 1)
    if len(full) != 2: continue
    ta, tb = full
    split = v2(ta ^ tb)              # tree level where the two full tiles separate (bit index)
    # singles: their tree level of separation from each full tile, and from each other
    rel = tuple(sorted((v2(s ^ ta), v2(s ^ tb)) for s in singles))
    tab[(split, rel, off, excT >= 60)] += 1
for k in sorted(tab): print(k, tab[k])
