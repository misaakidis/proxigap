"""Exotic e_7 = 0 reps (exotic_e7.txt): (a) single-single ties x -> xy, x' -> x'/y: the core B = T - {x, x'} has e_6(B) = 0 and
e_7(B) + x x' e_5(B) = 0; classify e_6(B) = 0 by mechanism (A/B/C/P/exotic); (b) the reps with no tie among |A| + |C| <= 4: extend
to |A| + |C| <= 6; report how many stay isolated."""
exec(open('combined.py').read().split("out = open('exotic_e7.txt', 'w')")[0])
def three_group_sizes(T, k, sizes):
    n = len(T); full = (1 << n) - 1; found = []
    tabs = [subset_e_tables([PW32[q][x] for x in T], q, k) for q in Q]
    for sa, sc in sizes:
        MA = []; MC = []
        for Aset in itertools.combinations(range(n), sa):
            ma = sum(1 << i for i in Aset); rest = [i for i in range(n) if not ma >> i & 1]
            for Cset in itertools.combinations(rest, sc): MA.append(ma); MC.append(sum(1 << i for i in Cset))
        MA = np.array(MA, dtype=np.int64); MC = np.array(MC, dtype=np.int64); MB = full ^ MA ^ MC
        good = np.ones(len(MA), dtype=bool)
        for q, tab in zip(Q, tabs):
            ea, ec, eb = tab[MA], tab[MC], tab[MB]; coef = {}
            for j in range(min(sa, k) + 1):
                for l in range(min(sc, k - j) + 1):
                    coef[j - l] = (coef.get(j - l, 0) + (ea[:, j] * ec[:, l]) % q * eb[:, k - j - l]) % q
            for v in coef.values(): good &= (v == 0)
        found += [(int(a), int(c)) for a, c in zip(MA[good], MC[good])]
    return found
reps_ex = [list(map(int, l.split()))[1:] for l in open('exotic_e7.txt') if l.split()[0] == '7']
coremech = Counter(); kappa_pairs = Counter(); n_ss = 0; iso_reps = []
for T in reps_ex:
    f = three_group_sizes(T, 7, [(1, 1)])
    if f: n_ss += 1
    for ma, mc in f:
        x = T[(ma & -ma).bit_length() - 1]; xp = T[(mc & -mc).bit_length() - 1]
        B = frozenset(T) - {x, xp}
        coremech[explained(B, 6, 3) or 'EXOTIC'] += 1
    if not termwise_splits(frozenset(T), 7) and not three_group_sizes(T, 7, [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2)]): iso_reps.append(T)
print("exotic reps %d; with a single-single tie %d; mechanism of e_6(core) = 0 over all such ties: %s" % (len(reps_ex), n_ss, dict(coremech)), flush=True)
t0 = time.time(); still = []
for T in iso_reps:
    if not three_group_sizes(T, 7, [(a, s - a) for s in (5, 6) for a in range(1, s)]): still.append(T)
print("isolated at |A|+|C| <= 4: %d reps; still isolated at |A|+|C| <= 6: %d reps (%.0f s)" % (len(iso_reps), len(still), time.time() - t0))
sz = Counter(); dsc = Counter()
for T in still:
    s, nz = descent(T, 7); sz[s] += 1; dsc[(len(nz[0]), len(nz[1]))] += 1
print("   still-isolated: (|T_e|,|T_o|) %s; descent nonzero terms (A,B) %s" % (dict(sz), dict(dsc)))
for T in still[:4]: print("   example", T)
open('isolated_e7.txt', 'w').write("\n".join(" ".join(map(str, T)) for T in still) + "\n")
