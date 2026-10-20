"""N = 32, a = 2, monomial lines (one per reversal pair (i,j) ~ (L+1-j, L+1-i)): minimal supports from minsup.c in rotation mode
(every support containing index 0).  Expands to full counts by rotation (distinct rotations of each canonical representative),
stabilisers in G_l = G (all x -> zeta^b x^u preserve a monomial plane), rho rows, free test on the H-equivariant family (<= 400 members
exhaustive, else 120 samples), trivial-stabiliser census by size, parity-class closure, distinct gamma (gamma -> gamma zeta^{b(i-j)})."""
import sys, struct, json, random, itertools, math, glob
from collections import Counter, defaultdict
sys.argv = ['x', '32', '2', 'ms_lines_32_2_monored.txt', 'ms_meta_32_2_monored.json']
exec(open('ms_analyse.py').read().split("recs_all = {}")[0])
FULL = (1 << N) - 1
def rot(mask, b): b %= N; return ((mask << b) | (mask >> (N - b))) & FULL if b else mask
def canon(mask): return min(rot(mask, b) for b in range(N))
UMAP = {u: [(u * k) % N for k in range(N)] for u in range(1, N, 2)}
def umask(mask, u):
    out = 0; m = mask; k = 0
    while m:
        if m & 1: out |= 1 << UMAP[u][k]
        m >>= 1; k += 1
    return out
def stab(mask):
    H = []
    for u in range(1, N, 2):
        um = umask(mask, u)
        for b in range(N):
            if rot(um, b) == mask: H.append((b, u))
    return H
reps = {}   # (canonical mask, line) -> (size, flags, gamma of one rotation, rotation offset)
for fn in glob.glob('ms32/rec_*.bin'):
    data = open(fn, 'rb').read()
    for p in range(0, len(data), 16):
        mask, li, sz, fl, gm = struct.unpack_from('<QHBBI', data, p)
        c = canon(mask)
        if (c, li) not in reps:
            b = next(b for b in range(N) if rot(mask, b) == c)
            reps[(c, li)] = (sz, fl, gm, b)
print("canonical representatives:", len(reps), flush=True)
def quick_free(li, H, E, nsamp=60):
    ln = LINES[li]; orbs = orbits_of(H); inE = [O for O in orbs if O <= E]; prof = Counter(len(O) for O in inE)
    bysize = defaultdict(list)
    for O in orbs: bysize[len(O)].append(O)
    rng = random.Random(len(E) * 7919 + sum(E))
    for n in range(nsamp):
        F = frozenset()
        for sz, cnt in sorted(prof.items()): F = F.union(*rng.sample(bysize[sz], cnt))
        if not is_support(ln, sorted(F)): return False, n, n + 1
    return True, nsamp, nsamp
fail_types = Counter(); fail_size = Counter(); dtriv_size = Counter(); dtriv_par = Counter()
stats = Counter(); triv_size = Counter(); triv_par = Counter(); stab_types = Counter(); fails = []; per_line = defaultdict(Counter)
gam = defaultdict(set); free_cache2 = {}
z = PW[P1][1]
for (c, li), (sz, fl, gm, b0) in sorted(reps.items(), key=lambda kv: (kv[0][1], kv[1][0])):
    H = stab(c); orbit = N // sum(1 for g in H if g[1] == 1)       # distinct rotations
    i, j = meta[li][1], meta[li][2]
    # gamma of the record's own set; gamma of rotation by d: gamma * zeta^{d (i - j)}; record set = rot(c, -b0)
    if not fl & 2:
        for d in range(N): gam[li].add(gm * pow(z, (d * (i - j)) % N, P1) % P1)
    per_line[li]['min'] += orbit
    if not fl & 1: stats['not extendable to a rank-one 14-set'] += orbit
    E = frozenset(k for k in range(N) if c >> k & 1)
    if len(H) == 1:
        stats['trivial stabiliser'] += orbit; triv_size[sz] += orbit; per_line[li]['triv'] += orbit
        pe, po, empty = parity_closed(E); triv_par[(pe, po, empty)] += orbit
        stats['dihedral-trivial (u = +-1 part trivial)'] += orbit; dtriv_size[sz] += orbit; dtriv_par[(pe, po, empty)] += orbit
    else:
        M = rot_order(H); refl = any(u == N - 1 for b, u in H); gal = any(u not in (1, N - 1) for b, u in H)
        stab_types[(len(H), M, refl, gal)] += orbit
        rho = rho_rows(LINES[li], sz, M) if M > 1 else None
        fa, ok, n = quick_free(li, H, E)
        v = 'free' if fa else 'NOT free'
        stats['stabilised: ' + v] += orbit
        if M > 1: stats['stabilised with rotations: rho<=1' if rho <= 1 else 'stabilised with rotations: rho>1'] += orbit
        hd = [g for g in H if g[1] in (1, N - 1)]
        par = any(g in H for g in ((0, 1 + L), (L, 1 + L)))
        typ = ('rot%d' % M if M > 1 else '') + ('+refl' if refl else '') + ('+parity-closure' if par else '') + ('+otherGal' if any(u not in (1, N - 1, 1 + L) for b, u in H) else '')
        if v == 'NOT free':
            fails.append((meta[li], sorted(E), len(H), typ, rho, (ok, n))); fail_types[typ] += orbit; fail_size[sz] += orbit
        if len(hd) == 1:
            stats['dihedral-trivial (u = +-1 part trivial)'] += orbit; dtriv_size[sz] += orbit
            pe, po, empty = parity_closed(E); dtriv_par[(pe, po, empty)] += orbit
print("N=32 a=2 monomial lines (64 reversal classes = all 120 lines): minimal supports (all rotations) %d" % sum(v['min'] for v in per_line.values()))
for k, v in sorted(stats.items()): print("   %-45s %d" % (k, v))
print("   trivial stabiliser by size:", dict(sorted(triv_size.items())))
print("   trivial stabiliser parity (even closed, odd closed, one class empty):", dict(triv_par))
print("   stabiliser types (|H|, rotation order, reflection, other Galois):", dict(sorted(stab_types.items())))
print("   per line (i,j): minimal, trivial-stabiliser, distinct gamma:")
for li in sorted(per_line): print("      %s %d %d %d" % (meta[li][1:], per_line[li]['min'], per_line[li]['triv'], len(gam[li])))
print("   dihedral-trivial by size:", dict(sorted(dtriv_size.items())), " parity (even closed, odd closed, one empty):", dict(dtriv_par))
print("   (i) NOT-free stabilised supports by stabiliser type (weighted):", dict(fail_types), " by size:", dict(sorted(fail_size.items())))
print("   (i) failures (canonical reps):", len(fails))
for f in fails[:15]: print("      ", f)
