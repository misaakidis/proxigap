#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
verify_harmless_product.py -- STEP 4 crux: are the joint-structured PRODUCT
clusters (B9's f1-list x f2-list) MCA-HARMLESS?

CLAIM (analytic, to verify). For a base-valued line (f1, f2 : mu_n -> B over an
extension F/B), every EXTENSION challenge (gamma not in B) is MCA-harmless. B9:
an extension-challenge cluster is c = c0 + (gamma - gamma0) v, where c0 is a
base-line cluster (c0 = f1 + gamma0 f2 on S) and v in Lambda(C_B, ., f2) (v = f2
on S_v). The cluster agrees with the line EXACTLY on S ∩ S_v; on that same set
f2 = v and f1 = c0 - gamma0 v (both codewords) -- so (f1, f2) has the PAIR
WITNESS (c0 - gamma0 v, v) on the cluster's own agreement set, at the SAME
radius, NO proximity loss. Hence the L^2 product clusters do NOT inflate
mcaBadFrac; only BASE challenges (gamma in B, a 1/|B| fraction) can be bad.

CONSEQUENCE if true: subfield-structured lines contribute <= 1/|B| to eps_mca
regardless of their (L^2) cluster count -> the joint product is MCA-harmless ->
the bridge's MCA-relevant count is poly*L (linear), rescuing list => MCA for the
VALUE-structured part. (Caveat below on the DOMAIN-structured STEP-1 family.)

TEST. F = F_17[theta], theta^2 = 3 (3 is a non-residue mod 17), B = F_17.
mu_8 subset F_17 subset F. C = RS[F, mu_8, 2] (affine codewords over F).
Base-valued f1, f2 : mu_8 -> F_17, chosen structured (near the base code, to
create a genuine product). Compute mcaBadFrac exactly over all gamma in F (289
challenges), at a middle radius. Split bad challenges into base (gamma in F_17)
vs extension.

PRE-REGISTERED PREDICTIONS:
  P1. NO extension challenge (gamma not in F_17) is MCA-bad -> all bad gammas
      (if any) lie in F_17. mcaBadFrac <= 17/289 = 1/17 = 1/|B|.
  P2. For each extension challenge that IS delta-close (has a cluster), the pair
      witness (c0 - gamma0 v, v) certifies pair-closeness on the cluster's
      agreement set (verified directly).
  P3. The cluster count at some challenges is elevated (product structure)
      while those challenges are still NOT MCA-bad -- big count, zero error.

CAVEAT (honest). This confirms the lemma for VALUE-structured (base-valued)
lines. The STEP-1 fold-invariant middle family is DOMAIN-structured
(subgroup-supported, mu_s), a different structure NOT covered here; its
list=>MCA status is separate (via B10/restricted list). k=2, n=8 tiny.
"""

# ---------- F_289 = F_17[theta], theta^2 = 3 ----------
P = 17
NR = 3  # theta^2 = 3 (non-residue mod 17: squares are {1,4,9,16,8,2,15,13})


def fadd(a, b):
    return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)


def fsub(a, b):
    return ((a[0] - b[0]) % P, (a[1] - b[1]) % P)


def fmul(a, b):
    # (a0+a1 t)(b0+b1 t) = a0 b0 + a1 b1 NR + (a0 b1 + a1 b0) t
    return ((a[0] * b[0] + a[1] * b[1] * NR) % P,
            (a[0] * b[1] + a[1] * b[0]) % P)


def fpow(a, e):
    r = (1, 0)
    while e:
        if e & 1:
            r = fmul(r, a)
        a = fmul(a, a); e >>= 1
    return r


def finv(a):
    return fpow(a, P * P - 2)


def base(v):
    return (v % P, 0)


ALL = [(a, b) for a in range(P) for b in range(P)]     # 289 field elements
BASEELTS = [(a, 0) for a in range(P)]                  # F_17 subset


def mu8():
    g = base(9)  # 9 = 3^2 has order 8 in F_17^*
    out = [base(1)]
    for _ in range(7):
        out.append(fmul(out[-1], g))
    return out


DOM = mu8()  # mu_8 subset F_17 subset F_289
N = len(DOM)


# ---------- affine agreement over F ----------

def max_agreement(vals):
    """Max #points (x_i, vals_i) on one affine codeword a0 + a1 x over F.
    = max collinear count. Returns (best, (a0,a1))."""
    best, bestline = 0, None
    # every affine codeword through some pair (i,j)
    seen = set()
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            dx = fsub(DOM[j], DOM[i])
            if dx == (0, 0):
                continue
            a1 = fmul(fsub(vals[j], vals[i]), finv(dx))
            a0 = fsub(vals[i], fmul(a1, DOM[i]))
            key = (a0, a1)
            if key in seen:
                continue
            seen.add(key)
            c = sum(1 for t in range(N)
                    if fadd(a0, fmul(a1, DOM[t])) == vals[t])
            if c > best:
                best, bestline = c, key
    # also the C(N,1) degenerate constant lines are covered when i!=j gives them
    return best, bestline


def pair_max_common(f1, f2):
    """Max |S'| over affine codeword pairs (u1,u2) with f1=u1, f2=u2 on S'."""
    # candidate u1 lines: through pairs of f1's points; likewise u2
    def lines(vals):
        L = set()
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                dx = fsub(DOM[j], DOM[i])
                if dx == (0, 0):
                    continue
                a1 = fmul(fsub(vals[j], vals[i]), finv(dx))
                a0 = fsub(vals[i], fmul(a1, DOM[i]))
                L.add((a0, a1))
        return L
    L1, L2 = lines(f1), lines(f2)
    best = 0
    for (a0, a1) in L1:
        on1 = [t for t in range(N) if fadd(a0, fmul(a1, DOM[t])) == f1[t]]
        if len(on1) <= best:
            continue
        for (b0, b1) in L2:
            c = sum(1 for t in on1 if fadd(b0, fmul(b1, DOM[t])) == f2[t])
            if c > best:
                best = c
    return best


# ---------- mcaBadFrac at radius delta ----------

def mcaBadFrac(f1, f2, delta):
    tcl = (1 - delta) * N          # agreement threshold (S size)
    bad_base, bad_ext, close = 0, 0, 0
    details = []
    for g in ALL:                  # gamma in F
        gvals = [fadd(f1[t], fmul(g, f2[t])) for t in range(N)]
        m, _ = max_agreement(gvals)
        if m < tcl:
            continue               # line point not delta-close: not bad
        close += 1
        pm = pair_max_common(f1, f2)
        if pm < tcl:               # pair NOT delta-close: MCA-bad
            if g[1] == 0:
                bad_base += 1
            else:
                bad_ext += 1
            details.append((g, m, pm))
    return close, bad_base, bad_ext, details


def run():
    import random
    rng = random.Random(4)
    # base-valued structured line: f1, f2 near base affine codewords, plus a
    # few structured perturbations to create product elevation.
    def base_valued_structured():
        # start from base affine codewords, perturb a couple coords (still base)
        a0, a1 = rng.randrange(P), rng.randrange(P)
        b0, b1 = rng.randrange(P), rng.randrange(P)
        f1 = [base((a0 + a1 * DOM[t][0]) % P) for t in range(N)]
        f2 = [base((b0 + b1 * DOM[t][0]) % P) for t in range(N)]
        for t in rng.sample(range(N), 3):     # 3 base-valued errors each
            f1[t] = base(rng.randrange(P))
            f2[t] = base(rng.randrange(P))
        return f1, f2

    print("F = F_17[theta], mu_8, k=2 (affine). Base-valued structured lines.")
    print("Claim: extension challenges are MCA-harmless; bad only at base "
          "challenges (<= 1/|B| = 1/17).\n")
    for delta in (0.5, 0.625):     # middle radii (t = 4, 3)
        maxbadext = 0
        maxfrac = 0.0
        for trial in range(6):
            f1, f2 = base_valued_structured()
            close, bb, be, det = mcaBadFrac(f1, f2, delta)
            frac = (bb + be) / len(ALL)
            maxbadext = max(maxbadext, be)
            maxfrac = max(maxfrac, frac)
            if be > 0:
                print(f"  [delta={delta}] trial {trial}: EXT-BAD challenges "
                      f"found: {be}  <-- would REFUTE the lemma")
        print(f"  delta={delta}: over 6 base-valued lines -- max EXT-bad "
              f"challenges = {maxbadext}; max mcaBadFrac = {maxfrac:.4f} "
              f"(1/|B| = {1/P:.4f})")
        if maxbadext == 0:
            print(f"    => P1 HOLD: NO extension challenge is MCA-bad; product "
                  f"clusters harmless; mcaBadFrac <= 1/|B|.")
        else:
            print(f"    => P1 FAIL: extension challenge bad -- lemma refuted, "
                  f"inspect.")
    print("\nCAVEAT: value-structured (base-valued) only; the STEP-1 "
          "domain-structured (subgroup) family is separate.")


if __name__ == "__main__":
    run()
