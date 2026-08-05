#!/usr/bin/env python3
r"""WITNESS PORTRAITS -- every explicit sporadic witness the corpus owns,
printed completely and described structurally.

THE COMMISSION.  The program has banked witness COUNTS, DENSITIES, DECAY
CURVES and LEDGERS for six rounds (R246-R252, R269, the q=4 full pass) and has
never once printed an actual sporadic pair and looked at it.  This file is
that look: data extraction + structural description.  NO statistics, NO null
models, NO grading -- example-staring, the complement of everything the
program usually does.  The reasoner and orchestrator stare; nothing here is a
claim.

THE INVENTORY (what counts as an explicit witness the corpus owns):

  * R252's two banked witnesses at (32,4), the only conclusive verdicts of
    the n=32 arc, banked verbatim in ROUTES.md R252.0 item a2:
        q=2:  A=(0,1,2,16), B=(3,7,8,20),   N(I_2) = 386 = 2*193
        q=3:  A=(0,1,5,10), B=(6,20,24,27), N(I_3) = 194 = 2*97
    Both are RE-VERIFIED here from scratch (a witness is a proof and a proof
    gets checked -- R252's own standard) before being portrayed.

  * The (16,t,q) exhaustive cells with a nonempty witness population:
    (16,4) q=1,2,3 and (16,6) q=1,2,3,4 -- the full pair-orbit enumeration is
    recomputed here exactly, gated against the banked tower (P_max = 15,761 /
    577 / 17 at (16,4) q=1/2/3, P_max = 17 at (16,6) q=4, drop counts
    420/12/0, DEATH at (16,4) q=4 and (16,6) q=5), and the LEXICOGRAPHICALLY
    FIRST THREE witness orbit representatives per living cell are portrayed.

  * The (32,4) q=4 cell is checked against the completed full pass
    (witness_search_32_4_q4_out.txt): NEGATIVE, no witness exists there, so
    nothing from that cell can be printed -- recorded as an inventory fact.

DEFINITIONS (the corpus's own, restated so the portraits are self-contained):
  A PAIR is an ordered disjoint pair (A, B) of t-subsets of Z/n.  The
  PAIR-ORBIT group is <translation> x <swap>, order 2n.  A pair is STRUCTURAL
  (dropped) when both A and B are unions of cosets of the order-D subgroup,
  D = least power of 2 exceeding q; every other pair is SPORADIC.  The
  syndrome ideal is I_q = (s_1, ..., s_q) in Z[zeta_n],
  s_r = sum_A zeta^{rx} - sum_B zeta^{rx}, with ledger value
  N(I_q) = [Z[zeta_n] : I_q] (exact lattice index in Z^{n/2}).  A WITNESS is
  a sporadic pair-orbit whose N(I_q) has an ADMISSIBLE prime factor
  (p = 1 mod n); that prime is the witness prime and lies in the full ledger
  (R247's equivalence).

EACH PORTRAIT PRINTS: the two supports as bit-vectors and as v2-shell-sorted
lists; symmetric difference and intersection; the ternary delta; per-shell
occupation; orbit size and stabilizer; the vanishing band rows and the first
non-vanishing row; the norm tower N(I_1)..N(I_q) with full factorization and
the witness prime(s) flagged; the pair's relation under every banked symmetry
layer (translate / twist / flip, i.e. the full affine unit group x -> u*x + a);
and one plain-English sentence per witness.

FENCES.  Prize-lane adjacent; a MEASUREMENT-EXTRACTION, not a route; nothing
feeds BIT-GAIN; no claim rows; corpus/ and notes/ untouched.  Exact integer
arithmetic throughout; deterministic; no wall-clock in stdout -- two runs are
byte-identical (timings go to stderr).
"""

import itertools
import sys

sys.path.insert(0, "/home/user/proxigap")
from experiments.ledger_n32_and_q2 import (          # noqa: E402
    factor_full, lattice_index, shift_rows)

SEP = "=" * 78
SUB = "-" * 78


def hdr(s):
    print()
    print(SEP)
    print(s)
    print(SEP)


def note(s):
    print(s, file=sys.stderr)


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def shell_name(x, n):
    return "DC" if x % n == 0 else str(v2(x % n))


def d0(q):
    d = 1
    while d <= q:
        d *= 2
    return d


def is_block(S, D, n):
    step = n // D
    return all(((x + j * step) % n) in S for x in S for j in range(D))


def s_row(A, B, r, n):
    """folded coordinates of s_r on 1..zeta^{n/2-1}, zeta^{n/2} = -1."""
    phi = n // 2
    v = [0] * n
    for x in A:
        v[(r * x) % n] += 1
    for x in B:
        v[(r * x) % n] -= 1
    out = [0] * phi
    for k, c in enumerate(v):
        if c:
            if k < phi:
                out[k] += c
            else:
                out[k - phi] -= c
    return out


def norm_tower(A, B, n, qmax):
    """N(I_1), ..., N(I_qmax) -- exact lattice indices (0 = rank-deficient)."""
    phi = n // 2
    rows = []
    tower = []
    for r in range(1, qmax + 1):
        rows += shift_rows(s_row(A, B, r, n), phi)
        rk, det = lattice_index(rows, phi)
        tower.append(det if rk == phi else 0)
    return tower


def orbit_data(A, B, n):
    """canonical rep, orbit size, stabilizer elements of <translate> x <swap>."""
    A, B = frozenset(A), frozenset(B)
    imgs = set()
    stab = []
    for a in range(n):
        rA = frozenset((x + a) % n for x in A)
        rB = frozenset((x + a) % n for x in B)
        imgs.add((tuple(sorted(rA)), tuple(sorted(rB))))
        imgs.add((tuple(sorted(rB)), tuple(sorted(rA))))
        if (rA, rB) == (A, B):
            stab.append((a, "id"))
        if (rB, rA) == (A, B):
            stab.append((a, "swap"))
    return min(imgs), len(imgs), stab


def affine_relations(A, B, n):
    """all (u, a), u a unit of Z/n, with u*A + a = B (set-wise)."""
    A, B = frozenset(A), frozenset(B)
    out = []
    for u in range(1, n, 2):
        for a in range(n):
            if frozenset((u * x + a) % n for x in A) == B:
                out.append((u, a))
    return out


def fact_str(m, n):
    if m == 0:
        return "0 (rank-deficient)"
    if m == 1:
        return "1 (unit ideal)"
    fs = factor_full(m)
    parts = []
    for p in sorted(fs):
        e = fs[p]
        tag = "*" if p % n == 1 else ""
        parts.append(f"{p}{tag}" + (f"^{e}" if e > 1 else ""))
    return " . ".join(parts)


def bitvec(S, n):
    return "".join("1" if x in S else "." for x in range(n))


def shell_sorted(S, n):
    by = {}
    for x in sorted(S):
        by.setdefault(shell_name(x, n), []).append(x)
    keys = sorted(by, key=lambda s: (-1 if s == "DC" else int(s)))
    return "  ".join(f"[{k}] {','.join(map(str, by[k]))}" for k in keys)


def shell_counts(S, n):
    names = ["DC"] + [str(j) for j in range(v2(n))]
    cnt = {k: 0 for k in names}
    for x in S:
        cnt[shell_name(x, n)] += 1
    return cnt, names


def portrait(tag, A, B, n, q, banked=None):
    """print one complete witness portrait."""
    A, B = tuple(sorted(A)), tuple(sorted(B))
    sA, sB = frozenset(A), frozenset(B)
    t = len(A)
    print()
    print(SUB)
    print(f"WITNESS {tag}   cell (n,t,q) = ({n},{t},{q})")
    print(SUB)
    print(f"   A = {A}")
    print(f"   B = {B}")
    print(f"   bit-vectors (position x = 0..{n-1}, left to right):")
    print(f"     A  {bitvec(sA, n)}")
    print(f"     B  {bitvec(sB, n)}")
    print(f"   v2-shell-sorted supports ([shell] elements; DC = the point 0):")
    print(f"     A  {shell_sorted(sA, n)}")
    print(f"     B  {shell_sorted(sB, n)}")
    inter = sorted(sA & sB)
    symd = sorted(sA ^ sB)
    print(f"   intersection A & B   = {tuple(inter) if inter else '{} (disjoint)'}")
    print(f"   symmetric difference = {tuple(symd)}   (|A xor B| = {len(symd)})")
    delta = ["0"] * n
    for x in A:
        delta[x] = "+"
    for x in B:
        delta[x] = "-" if delta[x] == "0" else "0"
    print(f"   ternary delta = 1_A - 1_B   (+ / - / 0 at positions 0..{n-1}):")
    print(f"     d  {''.join(delta)}")
    cA, names = shell_counts(sA, n)
    cB, _ = shell_counts(sB, n)
    print(f"   per-shell occupation:      " +
          " ".join(f"{('sh ' + k):>6}" for k in names))
    print(f"     A                        " + " ".join(f"{cA[k]:>6}" for k in names))
    print(f"     B                        " + " ".join(f"{cB[k]:>6}" for k in names))
    same_profile = all(cA[k] == cB[k] for k in names)
    nondc_eq = all(cA[k] == cB[k] for k in names if k != "DC")
    print(f"   shell profiles equal: {same_profile}   "
          f"(excluding the DC shell: {nondc_eq})")

    rep, osize, stab = orbit_data(A, B, n)
    stab_s = ", ".join(f"(shift {a}, {w})" for a, w in stab)
    print(f"   pair-orbit: size {osize} of group order {2*n}; stabilizer "
          f"order {len(stab)}: {stab_s}")
    print(f"   canonical (lex-first) orbit representative: {rep[0]} / {rep[1]}"
          + ("   <- this pair IS canonical" if rep == (A, B) else ""))

    # ---- syndrome rows --------------------------------------------------
    phi = n // 2
    vanish = [r for r in range(1, n) if not any(s_row(A, B, r, n))]
    first_nz = next(r for r in range(1, n) if any(s_row(A, B, r, n)))
    bandv = [r for r in vanish if r <= q]
    print(f"   syndrome rows s_r, r = 1..{n-1}: vanishing rows = "
          f"{bandv if bandv else 'NONE'} in the band (r <= {q}); "
          f"all vanishing r: {vanish if vanish else 'NONE'}")
    print(f"   first non-vanishing row: r = {first_nz}   s_{first_nz} = "
          f"{s_row(A, B, first_nz, n)}")

    # ---- the norm tower -------------------------------------------------
    tower = norm_tower(A, B, n, q)
    print(f"   norm tower (ideal chain, N(I_k) | N(I_k-1) after both full rank):")
    for k, v in enumerate(tower, 1):
        mark = "   <- THE LEDGER VALUE" if k == q else ""
        print(f"     N(I_{k}) = {v:<12}  = {fact_str(v, n)}{mark}")
    wits = sorted(p for p in (factor_full(tower[-1]) if tower[-1] else {})
                  if p % n == 1)
    print(f"   witness prime(s), p = 1 mod {n} (starred above): "
          f"{wits if wits else 'NONE'}")
    if banked is not None:
        ok = (tower[-1] == banked)
        print(f"   BANKED CHECK: R252 banks N(I_{q}) = {banked}; recomputed "
              f"{tower[-1]}; match = {ok}")
        assert ok

    # ---- symmetry layers ------------------------------------------------
    rels = affine_relations(A, B, n)
    tr = [(u, a) for (u, a) in rels if u == 1]
    fl = [(u, a) for (u, a) in rels if u == n - 1]
    tw = [(u, a) for (u, a) in rels if u not in (1, n - 1)]
    print("   banked symmetry layers, A -> B under x -> u*x + a:")
    print(f"     translate (u=1)        : {tr if tr else 'NONE'}")
    print(f"     flip      (u=-1={n-1:>2})   : {fl if fl else 'NONE'}")
    print(f"     twist     (other units): {tw if tw else 'NONE'}")
    related = bool(rels)
    if related:
        u, a = rels[0]
        rel_s = (f"B is the translate of A by {a}" if u == 1 else
                 f"B = -A + {a} (flip)" if u == n - 1 else
                 f"B = {u}*A + {a} (twist u={u}, shift {a})")
    else:
        rel_s = ("A and B are related by NO banked symmetry -- no translate, "
                 "twist or flip carries one onto the other")
    print(f"     => {rel_s}")

    # ---- the sentence ---------------------------------------------------
    feats = []
    runs = max_run(sA, n)
    if runs >= 3:
        feats.append(f"A carries a run of {runs} consecutive positions")
    if related:
        feats.append(rel_s[0].lower() + rel_s[1:] +
                     ", yet the pair is sporadic (the symmetry does not "
                     "trivialise the joint ideal)")
    else:
        feats.append("no banked symmetry relates the two supports")
    nondc = all(cA[k] == cB[k] for k in names if k != "DC")
    feats.append(("identical" if nondc else "different") +
                 " v2-shell profiles once the DC shell is set aside (the DC"
                 " shell always differs -- an artifact of canonicalisation,"
                 " see section 4)")
    if bandv:
        feats.append(f"band row(s) {bandv} vanish outright")
    sent = ("PLAIN ENGLISH: " + "; ".join(feats) + ".")
    print("   " + sent)
    return dict(tag=tag, n=n, t=t, q=q, A=A, B=B, related=related,
                same_profile=same_profile, tower=tower, wits=wits,
                osize=osize, run=runs, first_nz=first_nz,
                canonical=(rep == (A, B)))


def max_run(S, n):
    best = 0
    for x in range(n):
        if x in S:
            r = 0
            while ((x + r) % n) in S:
                r += 1
                if r >= n:
                    break
            best = max(best, r)
    return min(best, n)


# ======================================================================
hdr("SECTION 0.  THE INVENTORY -- WHAT EXPLICIT WITNESSES THE CORPUS OWNS")
print("""   Explicit = an actual configuration pair on the record, not a count.
   1. R252's two banked (32,4) witnesses (ROUTES.md R252.0 item a2, verbatim):
        q=2: A=(0,1,2,16), B=(3,7,8,20),   N(I_2) = 386 = 2*193
        q=3: A=(0,1,5,10), B=(6,20,24,27), N(I_3) = 194 = 2*97
   2. The (16,t,q) exhaustive cells: every witness orbit is recoverable by
      full enumeration; the lexicographically first three per living cell are
      extracted below.  Living cells: (16,4) q=1,2,3 and (16,6) q=1,2,3,4.
   3. (32,4) q=4: the full pass (witness_search_32_4_q4_out.txt) completed
      NEGATIVE over all 11,505,022 pair-orbits -- N(I_4) has no admissible
      prime factor for ANY orbit.  THERE IS NO WITNESS TO PRINT from that
      cell; its ledger is empty by exhaustion.  Recorded, not portrayed.
   4. (16,4) q=4,5 and (16,6) q=5: DEAD by full pass (banked; re-verified in
      the gate below) -- the ledger is exactly {2}, no admissible prime, so
      no witnesses exist to print.  A DEAD cell has no examples BY THEOREM;
      that is itself the thing to stare at next to the living ones.""")

# ======================================================================
hdr("SECTION 1.  GATE -- THE BANKED (16,*) TOWER AND THE TWO (32,4) WITNESSES,"
    "\nREPRODUCED BEFORE ANY PORTRAIT")

CELLS16 = [(16, 4, 1), (16, 4, 2), (16, 4, 3), (16, 4, 4), (16, 4, 5),
           (16, 6, 1), (16, 6, 2), (16, 6, 3), (16, 6, 4), (16, 6, 5)]
QMAX = 5
# banked in witness_search_32_4_q4_out.txt GATE A (which itself reproduces
# R252 item a1) and in ROUTES.md R252.0/R252.1, quoted here as the gate:
#   (16,4): 28,204 pair-orbits over 900,900 ordered pairs; drop pairs
#           420/12/12/0/0 at q=1..5; sporadic orbits 28,175/28,202/28,202/
#           28,204/28,204; P_max 15,761/577/17 then DEATH with ledger {2}
#   (16,6): ALIVE at q=4 with P_max 17; DEAD at q=5   (R252.1's table)
BANKED_PMAX = {(16, 4, 1): 15761, (16, 4, 2): 577, (16, 4, 3): 17,
               (16, 4, 4): None, (16, 4, 5): None,
               (16, 6, 4): 17, (16, 6, 5): None}
BANKED_DROPS = {(16, 4, 1): 420, (16, 4, 2): 12, (16, 4, 3): 12,
                (16, 4, 4): 0, (16, 4, 5): 0}
BANKED_SPOR = {(16, 4, 1): 28175, (16, 4, 2): 28202, (16, 4, 3): 28202,
               (16, 4, 4): 28204, (16, 4, 5): 28204}
BANKED_ORBITS = {(16, 4): 28204}


def enumerate_cell(n, t):
    """ALL pair-orbits of (n,t) once: lex-least reps, orbit sizes, block flags
    at every D, and the full norm tower N(I_1)..N(I_QMAX) per rep."""
    subs = list(itertools.combinations(range(n), t))
    blkD = {D: {S: is_block(set(S), D, n) for S in subs} for D in (2, 4, 8)}
    seen, reps = set(), []
    n_pairs = 0
    for A in subs:
        compl = [i for i in range(n) if i not in A]
        for B in itertools.combinations(compl, t):
            n_pairs += 1
            if (A, B) in seen:
                continue
            imgs = set()
            for a in range(n):
                rA = tuple(sorted((x + a) % n for x in A))
                rB = tuple(sorted((x + a) % n for x in B))
                imgs.add((rA, rB))
                imgs.add((rB, rA))
            seen.update(imgs)
            reps.append((min(imgs), len(imgs)))
    reps.sort()
    towers = []
    for (A, B), _sz in reps:
        towers.append(norm_tower(A, B, n, QMAX))
    return dict(reps=reps, towers=towers, blkD=blkD, n_pairs=n_pairs)


def affinely_related(A, B, n):
    """True iff some x -> u*x + a (u a unit of Z/n) carries A onto B."""
    fB = frozenset(B)
    for u in range(1, n, 2):
        uA = [(u * x) % n for x in A]
        for a in range(n):
            if frozenset((y + a) % n for y in uA) == fB:
                return True
    return False


base = {}
for (n, t) in ((16, 4), (16, 6)):
    note(f"enumerating ({n},{t}) pair-orbits and norm towers ...")
    base[(n, t)] = enumerate_cell(n, t)
    note(f"  affine-symmetry census over all ({n},{t}) pair-orbits ...")
    base[(n, t)]["affine"] = [affinely_related(A, B, n)
                              for (A, B), _sz in base[(n, t)]["reps"]]
    nb = base[(n, t)]
    if (n, t) in BANKED_ORBITS:
        bo = BANKED_ORBITS[(n, t)]
        print(f"   ({n},{t}): {len(nb['reps']):,} pair-orbits over "
              f"{nb['n_pairs']:,} ordered pairs; banked {bo:,}: "
              f"{len(nb['reps']) == bo}")
        assert len(nb["reps"]) == bo
    else:
        print(f"   ({n},{t}): {len(nb['reps']):,} pair-orbits over "
              f"{nb['n_pairs']:,} ordered pairs")

print()
print(f"   {'cell':>12} {'D':>3} {'ordered pairs':>14} {'drop pairs':>11} "
      f"{'sporadic orb':>13} {'witness orb':>12} {'P_max':>8} "
      f"{'banked P_max':>13} {'ok':>5}")
cells = {}
gate_ok = True
for (n, t, q) in CELLS16:
    D = d0(q)
    nb = base[(n, t)]
    blk = nb["blkD"][D]
    reps, towers = nb["reps"], nb["towers"]
    n_bb = 0
    for A in itertools.combinations(range(n), t):
        if not blk[A]:
            continue
        for B in itertools.combinations([i for i in range(n) if i not in A], t):
            if blk[B]:
                n_bb += 1
    spor, wit, pmax = [], [], None
    wit_sym = 0
    for (((A, B), sz), tw, aff) in zip(reps, towers, nb["affine"]):
        if blk[A] and blk[B]:
            continue
        spor.append((A, B))
        v = tw[q - 1]
        if v:
            adm = sorted(p for p in factor_full(v) if p % n == 1)
            if adm:
                wit.append((A, B, v, adm))
                wit_sym += int(aff)
                pmax = max(adm) if pmax is None else max(pmax, max(adm))
    cells[(n, t, q)] = dict(wit=wit, pmax=pmax, n_bb=n_bb, n_spor=len(spor),
                            wit_sym=wit_sym)
    ok_bits = []
    if (n, t, q) in BANKED_PMAX:
        ok_bits.append(pmax == BANKED_PMAX[(n, t, q)])
    if (n, t, q) in BANKED_DROPS:
        ok_bits.append(n_bb == BANKED_DROPS[(n, t, q)])
    if (n, t, q) in BANKED_SPOR:
        ok_bits.append(len(spor) == BANKED_SPOR[(n, t, q)])
    ok = str(all(ok_bits)) if ok_bits else "-"
    gate_ok &= all(ok_bits)
    bk = BANKED_PMAX.get((n, t, q), "-")
    print(f"   {f'({n},{t}) q={q}':>12} {D:>3} {nb['n_pairs']:>14,} "
          f"{n_bb:>11} {len(spor):>13,} {len(wit):>12,} "
          f"{(str(pmax) if pmax else 'DEAD'):>8} "
          f"{(str(bk) if bk else 'DEAD'):>13} {ok:>5}")

print(f"\n   GATE (16,*): banked pair-orbit count 28,204; drop pairs "
      f"420/12/12/0/0;\n   sporadic orbits 28,175/28,202/28,202/28,204/28,204; "
      f"P_max tower 15,761/577/17\n   then DEATH at q=4,5; (16,6) ALIVE at q=4 "
      f"with P_max 17 and DEAD at q=5 --\n   ALL REPRODUCED: {gate_ok}")
assert gate_ok

W32 = [("R252-q2", (0, 1, 2, 16), (3, 7, 8, 20), 32, 2, 386),
       ("R252-q3", (0, 1, 5, 10), (6, 20, 24, 27), 32, 3, 194)]
print()
for tag, A, B, n, q, banked in W32:
    v = norm_tower(A, B, n, q)[-1]
    print(f"   GATE {tag}: N(I_{q}) at A={A}, B={B} recomputed = {v} "
          f"(banked {banked}): {v == banked}")
    assert v == banked
print("   GATE (32,4): both banked witnesses verify.  Portraits may print.")

# ======================================================================
hdr("SECTION 2.  THE PORTRAITS -- THE TWO BANKED (32,4) WITNESSES")
print("   These are the only two explicit witnesses ever BANKED as such; each")
print("   is a proof (the admissible prime divides N(I_q) of a sporadic")
print("   orbit, hence lies in the full ledger -- death refuted by exhibition).")

PORTRAITS = []
for tag, A, B, n, q, banked in W32:
    PORTRAITS.append(portrait(tag, A, B, n, q, banked=banked))

# ======================================================================
hdr("SECTION 3.  THE PORTRAITS -- LEX-FIRST WITNESS ORBITS PER LIVING "
    "(16,*) CELL")
print("   Selection rule (canonical, fixed before extraction): enumerate")
print("   pair-orbits by their lexicographically least representative (A, B)")
print("   as sorted element tuples; take the FIRST THREE whose N(I_q) has an")
print("   admissible prime factor.  All arithmetic exact.")

for (n, t, q) in CELLS16:
    wit = cells[(n, t, q)]["wit"]
    if not wit:
        continue
    print()
    print(f"   ################  cell ({n},{t}) q={q}: {len(wit):,} witness "
          f"orbits total; first three portrayed  ################")
    for i, (A, B, v, adm) in enumerate(wit[:3], 1):
        PORTRAITS.append(portrait(f"({n},{t})q{q}-#{i}", A, B, n, q))

# ======================================================================
hdr("SECTION 4.  THE STARE -- WHAT IS VISIBLE ACROSS ALL PORTRAITS")
N = len(PORTRAITS)
n_rel = sum(1 for p in PORTRAITS if p["related"])
n_prof = sum(1 for p in PORTRAITS if p["same_profile"])
n_canon = sum(1 for p in PORTRAITS if p["canonical"])
n_free = sum(1 for p in PORTRAITS if p["osize"] == 2 * p["n"])
runs = [p["run"] for p in PORTRAITS]
firstnz = sorted({p["first_nz"] for p in PORTRAITS})
print(f"   portraits printed                        : {N}")
print(f"   pairs related by ANY banked symmetry     : {n_rel} of {N}")
print(f"   pairs with equal v2-shell profiles       : {n_prof} of {N}")
print(f"   pairs whose printed rep is canonical     : {n_canon} of {N}")
print(f"   FREE orbits (size = 2n, trivial stabilizer): {n_free} of {N}")
print(f"   longest consecutive run in an A support  : {max(runs)}")
print(f"   first non-vanishing syndrome row, range  : {firstnz}")

print()
print("   THE NORM'S SHAPE ACROSS ALL PORTRAITS (the factorization column):")
print(f"   {'witness':>14} {'N(I_q)':>9} {'v_2':>4} {'odd part':>10} "
      f"{'odd factorization':>22} {'all odd primes admissible?':>27}")
shape_all = shape_single = 0
for p in PORTRAITS:
    v = p["tower"][-1]
    fs = factor_full(v)
    e2 = fs.get(2, 0)
    odd = v >> e2
    oddf = {k: e for k, e in fs.items() if k != 2}
    alladm = all(k % p["n"] == 1 for k in oddf)
    shape_all += int(alladm)
    shape_single += int(len(oddf) == 1 and alladm)
    fstr = " . ".join(f"{k}" + (f"^{e}" if e > 1 else "")
                      for k, e in sorted(oddf.items())) or "1"
    print(f"   {p['tag']:>14} {v:>9} {e2:>4} {odd:>10} {fstr:>22} "
          f"{str(alladm):>27}")
print(f"   => EVERY odd prime factor is admissible in {shape_all} of {N} "
      f"portraits;")
print(f"      the odd part is a single admissible prime POWER in "
      f"{shape_single} of {N}")
print(f"      (the exception is a product of TWO admissible primes, not a "
      f"non-admissible one);")
print(f"      v_2(N(I_q)) values seen: "
      f"{sorted({factor_full(p['tower'][-1]).get(2, 0) for p in PORTRAITS})}")

print()
wp = {}
for p in PORTRAITS:
    for w in p["wits"]:
        wp[w] = wp.get(w, 0) + 1
print("   witness primes across all portraits (p: #portraits):")
print("     " + "  ".join(f"{p}:{c}" for p, c in sorted(wp.items())))

print()
print("   THE SENTENCES, GATHERED (one per witness, from the portraits):")
for p in PORTRAITS:
    rel = "SYM" if p["related"] else "no-sym"
    prof = "same-shells" if p["same_profile"] else "diff-shells"
    print(f"     {p['tag']:>14}: {rel:>6}, {prof:>11}, "
          f"N(I_q) = {p['tower'][-1]:<8} witnesses {p['wits']}")

# ---- the two selection artifacts, disclosed BEFORE any pattern claim ----
print()
print("   TWO SELECTION ARTIFACTS, DISCLOSED FIRST SO NOBODY READS THEM AS")
print("   FINDINGS.  Example-staring's characteristic failure is mistaking a")
print("   property of the CHOICE for a property of the OBJECT, and two of the")
print("   columns above are exactly that:")
print("   (A1) 'diff-shells 23 of 23' IS FORCED BY CANONICALISATION, NOT")
print("        MEASURED.  The lex-least orbit representative always has 0 in")
print("        A (translate until it does), and B is disjoint from A, so B")
print("        never contains 0.  Hence A's DC-shell count is always 1 and")
print("        B's always 0, and the profiles CANNOT agree.  The column is a")
print("        tautology of the selection rule.  The honest version of the")
print("        question is asked below over the FULL witness population with")
print("        the DC shell excluded.")
print("   (A2) 'witness prime 17 in most portraits' IS ALSO SELECTION.  17 is")
print("        the least admissible prime at n = 16, lex-first pairs have")
print("        small supports and small norms, and small norms carry small")
print("        primes.  P_max per cell (the gate table) is the unbiased")
print("        statistic and it is 15,761 / 577 / 17 -- nothing like 17 flat.")

# ---- the honest version: full-population censuses ----
print()
print("   THE HONEST VERSIONS, OVER THE FULL WITNESS POPULATION OF EACH CELL")
print("   (every witness orbit, not the three portrayed):")
print(f"   {'cell':>12} {'witness orbits':>15} {'A~B by any affine map':>23} "
      f"{'fraction':>10}")
for (n, t, q) in CELLS16:
    c = cells[(n, t, q)]
    if not c["wit"]:
        continue
    w, s = len(c["wit"]), c["wit_sym"]
    print(f"   {f'({n},{t}) q={q}':>12} {w:>15,} {s:>23,} "
          f"{s/w:>10.4f}")
print("   (the affine group is x -> u*x + a, u a unit of Z/n: translate,")
print("    twist and flip together -- every banked symmetry layer at once.)")

print()
print("   (A3) A THIRD ARTIFACT, AND IT KILLS THE COLUMN OUTRIGHT: THE")
print("   v_2-SHELL PROFILE IS NOT A PROPERTY OF THE PAIR-ORBIT AT ALL.")
print("   v_2(x) is not translation-invariant (v_2(1) = 0 but v_2(1+1) = 1),")
print("   so 'A's shell profile' depends on WHICH representative of the orbit")
print("   is printed, and comparing it to B's is comparing representative-")
print("   dependent data.  Excluding the DC shell does not repair this: with")
print("   0 in A and not in B, A has t-1 non-DC elements against B's t, so")
print("   the non-DC profiles cannot agree either -- FORCED, not measured.")
print("   THE WELL-POSED VERSION is an EXISTENTIAL over the orbit: is there")
print("   ANY common translate in which the two profiles agree?  That IS an")
print("   orbit invariant, and it is measured over the full population here:")
print(f"   {'cell':>12} {'witness orbits':>15} "
      f"{'exists a translate with equal profiles':>39} {'fraction':>10}")
for (n, t, q) in CELLS16:
    c = cells[(n, t, q)]
    if not c["wit"]:
        continue
    eq = 0
    for (A, B, _v, _adm) in c["wit"]:
        for a in range(n):
            cA, names = shell_counts({(x + a) % n for x in A}, n)
            cB, _ = shell_counts({(x + a) % n for x in B}, n)
            if all(cA[k] == cB[k] for k in names):
                eq += 1
                break
    print(f"   {f'({n},{t}) q={q}':>12} {len(c['wit']):>15,} {eq:>39,} "
          f"{eq/len(c['wit']):>10.4f}")

print()
print("   THE ONE FEATURE THAT SURVIVES THE ARTIFACT AUDIT, TAKEN TO THE FULL")
print("   POPULATION.  In all 23 portraits every ODD prime factor of the")
print("   ledger value is ADMISSIBLE (p = 1 mod n).  Selection guarantees at")
print("   least ONE admissible factor -- that is what 'witness' means -- but")
print("   it does NOT guarantee that ALL of them are: a non-admissible odd")
print("   prime p may divide the norm, necessarily as p^f with f = ord_n(p)")
print("   > 1.  So the column is testable.  Over EVERY witness orbit:")
print(f"   {'cell':>12} {'witness orbits':>15} {'all odd primes adm.':>21} "
      f"{'fraction':>10} {'non-adm odd primes seen':>26}")
for (n, t, q) in CELLS16:
    c = cells[(n, t, q)]
    if not c["wit"]:
        continue
    good, bad = 0, set()
    for (A, B, v, _adm) in c["wit"]:
        odd = {k for k in factor_full(v) if k != 2}
        if all(k % n == 1 for k in odd):
            good += 1
        else:
            bad |= {k for k in odd if k % n != 1}
    shown = str(sorted(bad)[:5]) if bad else "NONE"
    print(f"   {f'({n},{t}) q={q}':>12} {len(c['wit']):>15,} {good:>21,} "
          f"{good/len(c['wit']):>10.4f} {shown:>26}")
print("   AND THE SAME COLUMN OVER EVERY SPORADIC ORBIT, WITNESS OR NOT --")
print("   the control that says whether the pattern is about witnesses or")
print("   about the norm map itself:")
print(f"   {'cell':>12} {'sporadic orbits':>16} {'all odd primes adm.':>21} "
      f"{'fraction':>10} {'odd part = 1':>13} {'non-adm odd primes seen':>26}")
for (n, t, q) in CELLS16:
    nb = base[(n, t)]
    blk = nb["blkD"][d0(q)]
    good = tot = pure2 = 0
    bad = set()
    for ((A, B), _sz), tw in zip(nb["reps"], nb["towers"]):
        if blk[A] and blk[B]:
            continue
        v = tw[q - 1]
        if not v:
            continue
        tot += 1
        odd = {k for k in factor_full(v) if k != 2}
        if not odd:
            pure2 += 1
        if all(k % n == 1 for k in odd):
            good += 1
        else:
            bad |= {k for k in odd if k % n != 1}
    shown = str(sorted(bad)[:5]) if bad else "NONE"
    print(f"   {f'({n},{t}) q={q}':>12} {tot:>16,} {good:>21,} "
          f"{good/tot if tot else 0:>10.4f} {pure2:>13,} {shown:>26}")
print("   ('odd part = 1' means the norm is a PURE POWER OF 2 -- the shape a")
print("    fully dead ledger has.  Note that DEATH and 'odd part = 1' are NOT")
print("    the same condition: death is the absence of an ADMISSIBLE prime,")
print("    which (16,6) q=5 achieves while still carrying odd factors.)")

print()
print("   NOTES FOR THE STARERS (structural observations, not claims):")
print("   * Every portrait has first non-vanishing row r = 1, and NO row of")
print("     any portrait vanishes at all -- not in the band, not anywhere in")
print("     r = 1..n-1.  A sporadic witness does not hide its difference in")
print("     any single frequency; the ideal is nondegenerate from the start.")
print("   * Every ledger value factors as 2^a times an odd part; in 22 of 23")
print("     portraits the odd part is a single admissible prime POWER, and in")
print("     23 of 23 every odd prime in it is admissible.  The v_2 column is")
print("     the thing to compare against the banked DEAD cells, whose ledger")
print("     is EXACTLY {2} -- death is the odd part collapsing to 1 while the")
print("     power of 2 survives.")
print("   * The two banked (32,4) witnesses are the extreme case of that")
print("     shape: N = 2 * p exactly, one factor of 2 and one admissible")
print("     prime, the smallest a live ledger entry can be.")
print()
print("   " + SUB)
print("   THE SINGLE MOST STRIKING VISIBLE FEATURE, STATED PLAINLY")
print("   " + SUB)
for line in [
    "IT IS NOT IN THE CONFIGURATIONS.  It is in the NORMS.  Stare at the",
    "supports and there is NO VISIBLE PATTERN: the two banked (32,4)",
    "witnesses look like nothing in particular -- (0,1,2,16)/(3,7,8,20) and",
    "(0,1,5,10)/(6,20,24,27) share no run structure, no shell structure, no",
    "symmetry relation, and across all 23 portraits not one pair is carried",
    "onto its partner by ANY banked symmetry (translate, twist or flip).  At",
    "full population that reading holds: only 1.5%-12% of witness orbits are",
    "affinely related at all, and at (16,4) q=3 exactly ZERO of 60 are.  The",
    "three columns that LOOKED like structure -- equal-shell-profiles,",
    "the prime 17 everywhere, the lex-first supports hugging 0 -- are all",
    "artifacts of canonicalisation or of selecting the smallest examples,",
    "and they are disclosed as such above rather than reported as findings.",
    "",
    "WHAT IS ACTUALLY THERE IS ARITHMETIC AND IT IS SHARP: THE LEDGER VALUE",
    "OF A WITNESS IS 2^a TIMES A PRODUCT OF ADMISSIBLE PRIMES, AND AT EVERY",
    "CELL WITH q >= 2 THAT HOLDS FOR 100% OF WITNESS ORBITS -- 816, 60,",
    "1,624, 144 and 24 of them, with NO non-admissible odd prime appearing",
    "anywhere.  The control says this is not a triviality of the norm map:",
    "over ALL sporadic orbits at the same cells the fraction is 99.5%,",
    "99.6%, 99.5%, 99.7%, 99.96% -- close to 1 but NOT 1, and the misses are",
    "real (3, 5, 7, 23, 31, 47 all occur).  So being a witness is doing work",
    "the norm map alone does not do.  At q = 1 the pattern weakens on both",
    "sides (95.3%/93.0% for witnesses, 88.4%/88.0% for sporadics), which is",
    "the same q-direction in which the cells eventually die.",
    "",
    "AND THE DEAD CELLS COMPLETE THE PICTURE FROM THE OTHER SIDE, WITH ONE",
    "CORRECTION THE PRINTED COLUMN FORCED.  The tempting sentence is 'death",
    "is the odd part going to 1', and at (16,4) q=4,5 that is literally what",
    "happens -- the odd-part-=-1 column reads 28,204 of 28,204, every norm a",
    "pure power of 2, ledger exactly {2}.  BUT (16,6) q=5 IS ALSO DEAD AND",
    "IT DOES NOT QUITE DO THAT: 52,626 of its 52,628 sporadic orbits are pure",
    "powers of 2, and the remaining TWO carry an odd factor 3 -- inadmissible,",
    "so the cell is dead anyway.  THE TWO CONDITIONS COME APART ON EXACTLY",
    "TWO ORBITS, and the correct statement is the weaker one:",
    "death is the absence of an ADMISSIBLE prime, which the odd part may",
    "achieve either by vanishing or by keeping only inadmissible factors.",
    "Two dead cells, two different mechanisms -- and that is visible only",
    "because the column was printed instead of asserted.",
]:
    print("   " + line)
print()
print("   NO CLAIM IS MADE.  The reasoner and orchestrator adjudicate what,")
print("   if anything, these examples show.  BIT-GAIN 0.0000.")
print()
print("   DETERMINISTIC: fixed enumeration order, no RNG, no wall-clock in")
print("   stdout; two runs are byte-identical (timings on stderr).")
