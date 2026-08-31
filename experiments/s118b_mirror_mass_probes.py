# S118b: mechanism probes that discovered THE MIRROR LAW and MASS QUANTIZATION,
# plus the kernel identification. Archived per the S075 lesson (save every harness).
# Results (2026-08-31): h=8 exhaustive + h=16 (500k samples, 284 phase shadows):
#   MIRROR LAW: every phase shadow SET is reflection-symmetric (exists c: S = c-S). 0 violations.
#   MASS QUANTIZATION: every phase shadow set has |S| = 2 (mod 4). 0 violations.
#     => the bit1=0 (transparency) stratum is EMPTY of phase set-members.
#   Kernel of PsiBar|_{M_S}: dim in {3,5} (odd, >= 3); elements = reflection-pair combos.
#   Converse: c-symmetric with |S| = 2 mod 4 is ~1.7% phase (necessary, far from sufficient).
#   Class-certificate probe: single <3>-orbit functionals certify only ~25% of members.

import itertools, random
exec(open("experiments/s118_local_frame_verification.py").read().split("# ---------- PART A")[0])
random.seed(99)

def phase_set(S, h):
    T = [0]*h
    for t in itertools.combinations(sorted(S), 3):
        T[sum(t) % h] += 1
    return all(x % 2 == 0 for x in T)

def refl_center(S, h):
    Sset = set(S)
    for c in range(h):
        if all((c - s) % h in Sset for s in S):
            return c
    return None

def kernel_subsets(S, h):
    cols = [PsiBar(1 << x, S, h) for x in S]
    rows = [(cols[i], 1 << i) for i in range(len(S))]
    basis, null = [], []
    for v, c in rows:
        for bv, bc in basis:
            if v > (v ^ bv):
                v ^= bv; c ^= bc
        if v: basis.append((v, c))
        else: null.append(c)
    return null

if __name__ == "__main__":
    for h in (8, 16):
        n_ph = viols_refl = viols_mass = 0
        pool = range(1, 1 << h) if h == 8 else (random.randrange(1, 1 << h) for _ in range(500000))
        for Sm in pool:
            S = [s for s in range(h) if (Sm >> s) & 1]
            if len(S) < 3 or not phase_set(S, h): continue
            n_ph += 1
            if refl_center(S, h) is None:
                viols_refl += 1; print(f"h={h} REFL VIOLATION: {S}")
            if len(S) % 4 != 2:
                viols_mass += 1; print(f"h={h} MASS VIOLATION: {S}")
        print(f"h={h}: phase shadows={n_ph}, refl violations={viols_refl}, mass violations={viols_mass}")
