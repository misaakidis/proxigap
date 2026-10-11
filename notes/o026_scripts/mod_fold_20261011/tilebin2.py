import json, collections
v2 = lambda x: 99 if x == 0 else (x & -x).bit_length() - 1
bit = lambda x, j: (x >> j) & 1
def analyse(cs, n):
    M = n.bit_length() - 1; T = n // 2
    occ = collections.defaultdict(list)
    for c in cs: occ[c % T].append(c % n)
    full = sorted(t for t, v in occ.items() if len(v) == 2)
    singles = sorted(t for t, v in occ.items() if len(v) == 1)
    return M, full, singles
# (a) level 64 octagon family: carry rule
R = [json.loads(l) for l in open('census64.jsonl')]
tab = collections.Counter()
for cs, p, o, off, excT in R:
    M, full, singles = analyse(cs, 64)
    if len(full) != 2 or v2(full[0] ^ full[1]) != 4: continue
    t0 = [t for t in full if bit(t, 4) == 0][0]
    other = [s for s in singles if v2(s ^ t0) == 2]
    cousin = [s for s in singles if v2(s ^ t0) == 3]
    if not (len(other) == 2 and len(cousin) == 1): continue
    distinct3 = bit(other[0], 3) != bit(other[1], 3)
    pred = distinct3 and bit(cousin[0], 4) == bit(t0, 3)
    tab[(distinct3, bit(cousin[0], 4) == bit(t0, 3), off, excT >= 60)] += 1
print('octagon cell (other-half singles differ in bit 3?, cousin bit4 == bit3(t0)?, offset, square):')
for k in sorted(tab): print('  ', k, tab[k])
# (b) no-octagon square rule at 64 and at 128: full tiles split at bit M-3, singles fill both siblings (bit M-2 partners), third single in the other half
def rule(cs, n):
    M, full, singles = analyse(cs, n)
    if len(full) != 2 or v2(full[0] ^ full[1]) != M - 3: return False
    sib = {full[0] ^ (1 << (M - 2)), full[1] ^ (1 << (M - 2))}
    rest = [s for s in singles if s not in sib]
    return sib <= set(singles) and len(rest) == 1 and v2(rest[0] ^ full[0]) == 2
c64 = collections.Counter((rule(cs, 64), excT >= 60, o) for cs, p, o, off, excT in R if p == 2)
print('level 64, two-pair sets (rule, square, octagon):', dict(c64))
rows = []
for f in ('two128v_21.jsonl', 'two128v_22.jsonl', 'two_128_12.jsonl', 'oct_128_11.jsonl'):
    for l in open(f):
        r = json.loads(l); rows.append((r['ks'], r['excT'], r.get('pell')))
c128 = collections.Counter((rule([k % 128 for k in ks], 128), excT >= 124) for ks, excT, off in rows)
print('level 128 samples (rule, square):', dict(c128))
