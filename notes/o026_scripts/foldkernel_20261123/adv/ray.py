"""Ray tracing through the folds: twisted-pair targets and the pinhole level.

Level-j image of a support E (indices k, x = w^k): S_j = {k mod N/2^j} (x -> x^(2^j)); level-j charge
c_j(E) = #{y in S_j : y + N/2^(j+1) not in S_j}  (images without their antipode at that level).
Pinhole level of E = least j with c_j(E) <= a - 1 (the light passes the hole after j reflections).
Targets ('twist{t}-res'): unions of twisted pairs {k, k + N/2^(t+1)} (x and zeta_{2^(t+1)} x; charged at levels < t,
neutral at level t) plus a common residual; 'twist{t}-free' without the common residual.
usage: python3 ray.py N D a p trials seed kinds
"""
import sys, collections
src = open(__file__.replace('ray.py', 'adv.py')).read().split("print(f\"N={N}")[0]
exec(src)


def charge_at(E, j):
    m = N >> j
    S = {k % m for k in E}
    return sum(1 for y in S if (y + m // 2) % m not in S) if m >= 2 else 0


def pinhole(E):
    j = 0
    while (N >> j) >= 2:
        if charge_at(E, j) <= a - 1:
            return j
        j += 1
    return None


def twist_targets(k, t, common):
    shift = N >> (t + 1)
    pairs = []
    used = set()
    for s in range(N):
        if s in used or (s + shift) % N in used:
            continue
        pairs.append((s, (s + shift) % N)); used |= {s, (s + shift) % N}
    nres = e % 2
    out = set(); tries = 0
    R = tuple(sorted(rng.sample(range(N), nres))) if common else None
    while len(out) < k and tries < 5000:
        tries += 1
        res = R if common else tuple(sorted(rng.sample(range(N), nres)))
        pool = [p for p in pairs if not set(p) & set(res)]
        S = set(res)
        for p in rng.sample(pool, (e - nres) // 2):
            S |= set(p)
        if len(S) == e:
            out.add(tuple(sorted(S)))
    return list(out)


import os
K = int(os.environ.get("KF", K))
for kind in KINDS:
    t = int(kind[5]); common = kind.endswith('-res')
    forced = collections.Counter(); extra = collections.Counter(); nl = 0; amps = collections.Counter()
    for _ in range(TR):
        tg = twist_targets(K, t, common)
        if len(tg) < K:
            continue
        ls = rand_lams(K); f = force(tg, ls)
        if f is None:
            continue
        b = bad(f[0], f[1])
        if b is None:
            continue
        nl += 1
        fr_ = radius(f[0], f[1])
        amps[(len(b) - K, 'f=e+1' if fr_ == e + 1 else 'f>=e+2')] += 1
        for lam, ks in b.items():
            ph = min((pinhole(subs[k]) for k in ks), key=lambda v: 99 if v is None else v)
            (forced if lam in ls else extra)[ph] += 1
    print(f"{kind:12s} lines={nl} amplification {dict(sorted(amps.items(), key=str))}\n"
          f"             pinhole level of forced {dict(sorted(forced.items(), key=str))} | of extras {dict(sorted(extra.items(), key=str))}",
          flush=True)
