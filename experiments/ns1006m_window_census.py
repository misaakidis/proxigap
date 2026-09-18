"""Exhaustive joint-budget census at n = 16: for every t-subset T of mu_16 in F_p (one sheet; the others are Galois twists of T),
count single vanishing records e_j(T) = 0 and WINDOWS e_j(T) = e_{j+1}(T) = 0, against the independent guess.
pair-free sets and sets containing an antipodal pair are reported separately (a pair can vanish exactly: periods)."""
import itertools
def census(n, p, t):
    g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p); X = [pow(w, i, p) for i in range(n)]; h = n // 2
    out = {}
    for cls in ("pair-free", "with pairs"):
        sets = single = window = 0
        for T in itertools.combinations(range(n), t):
            pf = not any((a + h) % n in T for a in T)
            if pf != (cls == "pair-free"): continue
            e = [1]
            for i in T:
                x = X[i]; e = [(e[j] if j < len(e) else 0) + (x * e[j - 1] if j > 0 else 0) for j in range(len(e) + 1)]
                e = [v % p for v in e]
            z = [e[j] == 0 for j in range(1, t)]
            sets += 1; single += sum(z); window += sum(1 for j in range(t - 2) if z[j] and z[j + 1])
        out[cls] = (sets, single, window)
    return out
if __name__ == "__main__":
    n = 16
    for p in (97, 113, 193, 241, 257, 337, 353, 401):
        for t in (5, 6, 7, 8):
            r = census(n, p, t)
            s, one, win = r["pair-free"]; q = one / (s * (t - 1)) if s else 0
            s2, one2, win2 = r["with pairs"]
            print(f"p={p:4d} t={t}: pair-free {s:5d} sets, records vanishing {one:5d} (rate {q*p:4.2f}/p), WINDOWS {win:3d} (independent guess {s*(t-2)*q*q:5.1f}) | with pairs: {s2:5d} sets, windows {win2:4d}")
