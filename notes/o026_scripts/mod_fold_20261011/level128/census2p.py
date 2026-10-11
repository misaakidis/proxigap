"""Census of all Galois representatives of seven-point class sets with exactly two quarter-turn pairs at level n, every lift.

Output (pickle): list of dicts {cs, a, sk, E, fe (list of 2^7 floor excesses, lift pattern L: bit i lifts cs[i])}.
a = v2 of the offset of the two pairs (W = n/2 + 2^a).  fe = v(G) - (28 + n + E_min), sk = v(S1) - 20 - E_min.
usage: python3 census2p.py n out.pkl [nproc] [filter_a]
"""
import itertools
import pickle
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from fastcyc import Batch, Fast, emin, v2  # noqa: E402


def reps(n):
    cls = list(range(1, n, 4))
    pairs = [(c, c + n // 2) for c in cls if c < n // 2]
    mults = list(range(1, n, 4))
    out = set()
    p0 = (1, 1 + n // 2)
    for q in pairs:
        if q == p0:
            continue
        rest = [p for p in pairs if p not in (p0, q)]
        for tri in itertools.combinations(rest, 3):
            for choice in itertools.product((0, 1), repeat=3):
                cs = list(p0) + list(q) + [t[c] for t, c in zip(tri, choice)]
                key = min(tuple(sorted((m * c) % n for c in cs)) for m in mults)
                out.add(key)
    return sorted(out)


def offset_a(cs, n):
    prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % n == n // 2]
    assert len(prs) == 2
    return v2((prs[0][0] - prs[1][0]) % (n // 2))


_B = {}


def work(args):
    n, cs = args
    if n not in _B:
        _B[n] = (Batch(n), Fast(n))
    B, F = _B[n]
    E = emin(cs, n)
    sk = F.skeleton_raw(cs) - 20 - E
    vg = B.vG(list(cs), list(range(128)))
    fe = [int(x) - (28 + n + E) for x in vg]
    return {"cs": tuple(cs), "a": offset_a(cs, n), "sk": sk, "E": E, "fe": fe}


if __name__ == "__main__":
    n = int(sys.argv[1])
    out = sys.argv[2]
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    fa = set(int(x) for x in sys.argv[4].split(",")) if len(sys.argv) > 4 else None
    t0 = time.time()
    R = reps(n)
    if fa is not None:
        R = [cs for cs in R if offset_a(cs, n) in fa]
    print(f"{len(R)} representatives [{time.time() - t0:.0f} s]", flush=True)
    res = []
    with Pool(nproc) as P:
        for i, r in enumerate(P.imap(work, [(n, cs) for cs in R], chunksize=8)):
            res.append(r)
            if i % 500 == 0:
                print(f"{i} done [{time.time() - t0:.0f} s]", flush=True)
    pickle.dump(res, open(out, "wb"))
    print(f"wrote {len(res)} rows to {out} [{time.time() - t0:.0f} s]", flush=True)
