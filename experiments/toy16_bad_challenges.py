"""Toy prize at N = 16 (notes/TOY16_PRIZE_20261021.md, section 2b): generate the bad challenges.

For every binomial pencil orbit (census_binomial.json) and every rung 2..7, at p = 114689 with zeta -> g (g = root16(p), the first
of the 8 embeddings), list every bad challenge gamma in F_p together with all its witness sets T (exponents i of the points g^i).
Each (gamma, T) is verified independently of the window formula: the word v = u + gamma*w (u = sum zeta^e x^(16-j) over the syndrome
terms (j, e) of s_u, likewise w) agrees off T with a polynomial of degree < 8, and w does not (so (u, w) is not jointly close there).
Outputs (in notes/o026_scripts/toy16_20261021/):
  bad_challenges_extremal.txt   human-readable list for the lines attaining the class maximum at each rung
  bad_challenges_all.jsonl      one record per (line, rung) with Lambda > 0: {"u", "w", "rung", "Lambda", "challenges": {gamma: [T, ...]}}
Usage: python3 toy16_bad_challenges.py        (about 2-4 minutes)
"""
import itertools, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from toy16_primes import sigma, bad, root16  # noqa: E402

p = 114689
g = root16(p)
X = [pow(g, i, p) for i in range(16)]
OUT = os.path.join(HERE, "..", "notes", "o026_scripts", "toy16_20261021")


def word(terms):
    """Syndrome terms (j, e) -> values of the word sum zeta^e x^(16-j) on mu_16 (zeta -> g)."""
    return [sum(pow(g, e % 16, p) * pow(x, 16 - j, p) for j, e in terms) % p for x in X]


def fits(vals, pts):
    """Do the values on the points agree with one polynomial of degree < 8?"""
    base = pts[:8]
    for q in pts[8:]:
        s = 0
        for k, xk in enumerate(base):
            num, den = 1, 1
            for l, xl in enumerate(base):
                if l != k:
                    num = num * (X[q] - X[xl]) % p
                    den = den * (X[xk] - X[xl]) % p
            s = (s + vals[xk] * num * pow(den, p - 2, p)) % p
        if s != vals[q]:
            return False
    return True


def challenges(su, sw, a):
    t = 8 - a
    Ts = list(itertools.combinations(range(16), t))
    sig = sigma(p, g, t)
    A, B, ok, Bnz = bad(sig, su, sw, a, t, p, g)
    out = {}
    for i in np.nonzero(ok & Bnz)[0]:
        r0 = int(np.argmax(B[i] != 0))
        gam = int(-A[i, r0] * pow(int(B[i, r0]), p - 2, p) % p)
        out.setdefault(gam, []).append(Ts[i])
    return out


def verify(su, sw, ch):
    u, w = word(su), word(sw)
    for gam, sets in ch.items():
        v = [(a + gam * b) % p for a, b in zip(u, w)]
        for T in sets:
            S = [x for x in range(16) if x not in T]
            assert fits(v, S), (su, sw, gam, T)
            assert not fits(w, S), (su, sw, gam, T)


def fmt_terms(terms):
    return " + ".join((f"z^{e}·" if e % 16 else "") + f"x^{16 - j}" for j, e in terms)


def signature(T):
    """Characteristic-0 form of e_1(T) in the basis zeta^0..zeta^7: c_i = [i in T] - [i+8 in T]."""
    c = [(i in T) - ((i + 8) in T) for i in range(8)]
    return " ".join(("+" if ci > 0 else "-") + f"z^{i}" for i, ci in enumerate(c) if ci) or "0"


if __name__ == "__main__":
    t0 = time.time()
    C = json.load(open(os.path.join(OUT, "census_binomial.json")))
    nrec = nch = nver = 0
    with open(os.path.join(OUT, "bad_challenges_all.jsonl"), "w") as fa, open(os.path.join(OUT, "bad_challenges_extremal.txt"), "w") as fe:
        fe.write(f"Bad challenges of the extremal binomial pencils, RS[F_{p}, mu_16, 8], zeta -> g = {g}; threshold sqrt(p) = {p ** 0.5:.2f}\n")
        fe.write("Points are g^i, written by the exponent i; z = zeta_16. Each (gamma, T) verified by interpolation.\n\n")
        for a in range(2, 8):
            rung = C["rungs"][str(a)]
            mx = rung["max_lam0"]
            for L, s0, l0, sp, lp in rung["all"]:
                su, sw = [[tuple(x) for x in s] for s in L]
                ch = challenges(su, sw, a)
                if not ch:
                    continue
                verify(su, sw, ch)
                nver += sum(len(v) for v in ch.values())
                assert len(ch) == lp[0], (L, a, len(ch), lp[0])
                fa.write(json.dumps({"u": fmt_terms(su), "w": fmt_terms(sw), "syndromes": L, "rung": a, "Lambda": len(ch),
                                     "challenges": {str(k): v for k, v in sorted(ch.items())}}) + "\n")
                nrec += 1; nch += len(ch)
                if l0 == mx and mx > 0:
                    fe.write(f"=== rung {a} (t = {8 - a}): u = {fmt_terms(su)}, w = {fmt_terms(sw)}; Lambda = {len(ch)}, bad sets {sum(len(v) for v in ch.values())}\n")
                    for gam, sets in sorted(ch.items(), key=lambda kv: (-len(kv[1]), kv[0])):
                        extra = ""
                        if a == 2 and su == [(1, 0), (7, 0)] and sw == [(8, 0)]:
                            extra = f"   gamma = e_1(T) = {signature(sets[0])}"
                        fe.write(f"  gamma = {gam:6d}  sets {len(sets)}: {' '.join('{' + ','.join(map(str, T)) + '}' for T in sets)}{extra}\n")
                    fe.write("\n")
            print(f"rung {a}: done ({time.time() - t0:.0f}s)", flush=True)
    print(f"{nrec} (line, rung) records with Lambda > 0, {nch} bad challenges, {nver} (gamma, T) pairs verified by interpolation")
