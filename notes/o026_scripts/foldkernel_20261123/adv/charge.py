"""Gauge charge of bad supports on forced adversarial lines (imports adv.py machinery via exec with argv).
rotation charge q_rot(E) = #{x in E : -x not in E} (singleton fibres of the fold = Kummer-charged points);
dihedral charge q_dih(E) = min_c #{i in E : c - i not in E}.
usage: python3 charge.py N D a p trials seed kinds
"""
import sys, collections
src = open(__file__.replace('charge.py', 'adv.py')).read().split("print(f\"N={N}")[0]
exec(src)
def qrot(S): return sum(1 for i in S if (i + N // 2) % N not in S)
def qdih(S): return min(sum(1 for i in S if (c - i) % N not in S) for c in range(N))
for kind in KINDS:
    forced = collections.Counter(); extra = collections.Counter(); nl = 0
    for _ in range(TR):
        tg = [tuple(sorted(rng.sample(range(N), e))) for _ in range(K)] if kind == 'random' else struct_targets(K, kind)
        if len(set(tg)) < len(tg): continue
        ls = rand_lams(len(tg)); f = force(tg, ls)
        if f is None: continue
        b = bad(f[0], f[1])
        if b is None: continue
        nl += 1
        for lam, ks in b.items():
            q = (min(qrot(subs[k]) for k in ks), min(qdih(subs[k]) for k in ks))
            (forced if lam in ls else extra)[q] += 1
    print(f"{kind:9s} lines={nl} forced-charge {dict(sorted(forced.items()))} extra-charge {dict(sorted(extra.items()))}", flush=True)
