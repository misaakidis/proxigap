"""Gas excess-class ratio census (Target E / Layer 2 classification probe).

OBJECT COMPUTED.  For each excess symmetry class of R_3 (non-diagonal
multiset pairs with matching (p1,p2) on mu_n), split antipodal vs gas, and
for a canonical representative (A,B) form the signed sum

    alpha = sum_{a in A} zeta^a - sum_{b in B} zeta^b   (= 0 in F_p by excess)

in the ConverseBase / relative-norm splitting alpha = alpha0 + zeta*alpha1
(even/odd exponents, eta=zeta^2).  By the exact identity
(notes/targetE_relative_norm_exact.md), excess with alpha1 != 0 forces

    alpha0/alpha1 ≡ -zeta  in F_p.

The CLASSIFICATION question is whether the gas-class pairs (alpha0, alpha1)
(and the invariant e3(A)/e3(B)) lie in a thin structured set — units / mu_n,
monomials +-eta^k, short-word collapses beyond the defining support, proper
subgroups — or look like random elements of F_p / mu_n.

ANTIPODAL := B = -A as index multisets (equivalently e1=0 and p4-match).
GAS       := the rest (p4 fails; do not fold to R_3-excess at n/2).

CALIBRATION.  n=16,p=257 has exactly one antipodal class and zero gas
(known from notes/targetE_excess_classes.md).  The relative-norm identity
r = alpha0/alpha1 == -zeta is checked on every nonempty excess class.

VACUITY.  Rows with zero gas are tagged vacuous for the gas-structure claim
(stratum "gas"); antipodal-only cases still calibrate the identity.
Short-word "collapse" is reported conditioned on defining support size:
a weight-k defining support matching a weight-<k form is the only
non-vacuous collapse signal (weight-4 -> weight-3 is near-automatic at
n~sqrt(p) by pigeonhole — see the note).
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from itertools import combinations

sys.path.insert(0, "experiments")
from vacuity import Harness, require_prime


def setup(p: int, n: int):
    g = next(
        a
        for a in range(2, p)
        if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2})
    )
    H = [pow(g, j, p) for j in range(n)]
    return H, g


def excess_class_reps(p: int, n: int):
    """Canonical (lex-min under rotation+swap) excess multiset-pair classes."""
    H, g = setup(p, n)
    buckets: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for i in range(n):
        for j in range(i, n):
            for k in range(j, n):
                e1 = (H[i] + H[j] + H[k]) % p
                e2 = (H[i] * H[i] + H[j] * H[j] + H[k] * H[k]) % p
                buckets[(e1, e2)].append((i, j, k))
    orbs: dict[tuple, tuple] = {}
    for mem in buckets.values():
        if len(mem) < 2:
            continue
        for A in mem:
            for B in mem:
                if A == B:
                    continue
                best = None
                for sh in range(n):
                    sA = tuple(sorted((x + sh) % n for x in A))
                    sB = tuple(sorted((x + sh) % n for x in B))
                    for cand in ((sA, sB), (sB, sA)):
                        if best is None or cand < best:
                            best = cand
                orbs.setdefault(best, best)
    return H, g, list(orbs.values())


def is_antipodal(A, B, n: int) -> bool:
    return Counter((i + n // 2) % n for i in A) == Counter(B)


def split_supports(A, B):
    c0, c1 = Counter(), Counter()
    for i in A:
        if i % 2 == 0:
            c0[i // 2] += 1
        else:
            c1[(i - 1) // 2] += 1
    for i in B:
        if i % 2 == 0:
            c0[i // 2] -= 1
        else:
            c1[(i - 1) // 2] -= 1
    s0 = {k: v for k, v in c0.items() if v != 0}
    s1 = {k: v for k, v in c1.items() if v != 0}
    return s0, s1


def eval_supp(supp, eta, p):
    return sum(v * pow(eta, k, p) for k, v in supp.items()) % p


def order_of(x: int, p: int) -> int:
    if x % p == 0:
        return 0
    o, n_, fac, d = p - 1, p - 1, [], 2
    while d * d <= n_:
        if n_ % d == 0:
            fac.append(d)
            while n_ % d == 0:
                n_ //= d
        d += 1
    if n_ > 1:
        fac.append(n_)
    for q in fac:
        while o % q == 0 and pow(x, o // q, p) == 1:
            o //= q
    return o


def shorter_rep(x, eta, n, p, forbid_size: int):
    """Smallest k < forbid_size with x = sum_{i<k} +- eta^{a_i}, or None."""
    if x % p == 0 or forbid_size <= 1:
        return None
    h = n // 2
    for a in range(h):
        ea = pow(eta, a, p)
        if x == ea:
            return 1
        if x == (-ea) % p:
            return 1
    if forbid_size <= 2:
        return None
    for a, b in combinations(range(h), 2):
        ea, eb = pow(eta, a, p), pow(eta, b, p)
        for sa, sb in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            if (sa * ea + sb * eb) % p == x:
                return 2
    if forbid_size <= 3:
        return None
    for a, b, c in combinations(range(h), 3):
        ea, eb, ec = pow(eta, a, p), pow(eta, b, p), pow(eta, c, p)
        for sa in (1, -1):
            for sb in (1, -1):
                for sc in (1, -1):
                    if (sa * ea + sb * eb + sc * ec) % p == x:
                        return 3
    return None


def analyze_class(A, B, H, n, p, zeta, eta):
    s0, s1 = split_supports(A, B)
    a0, a1 = eval_supp(s0, eta, p), eval_supp(s1, eta, p)
    alpha = sum(H[i] for i in A) % p - sum(H[i] for i in B) % p
    alpha %= p
    if a1:
        ratio = (a0 * pow(a1, p - 2, p)) % p
        ratio_ok = ratio == (-zeta) % p
    else:
        ratio, ratio_ok = None, a0 == 0  # alpha=0 with a1=0 forces a0=0
    e3A = e3B = 1
    for i in A:
        e3A = e3A * H[i] % p
    for i in B:
        e3B = e3B * H[i] % p
    e3r = (e3A * pow(e3B, p - 2, p)) % p
    e3_dlog = next(j for j in range(n) if H[j] == e3r)
    p4A = sum(pow(H[i], 4, p) for i in A) % p
    p4B = sum(pow(H[i], 4, p) for i in B) % p
    # non-vacuous collapse: defining support size >= 3, equals a shorter word
    c0 = shorter_rep(a0, eta, n, p, len(s0)) if len(s0) >= 3 and a0 else None
    c1 = shorter_rep(a1, eta, n, p, len(s1)) if len(s1) >= 3 and a1 else None
    # monomial / mu_n
    def is_pm_eta(x):
        if not x:
            return False
        for k in range(n // 2):
            ek = pow(eta, k, p)
            if x == ek or x == (-ek) % p:
                return True
        return False

    return {
        "antipodal": is_antipodal(A, B, n),
        "A": A,
        "B": B,
        "e1": sum(H[i] for i in A) % p,
        "p4_match": p4A == p4B,
        "alpha": alpha,
        "a0": a0,
        "a1": a1,
        "ratio_ok": ratio_ok,
        "|s0|": len(s0),
        "|s1|": len(s1),
        "a0_in_mu_n": bool(a0) and pow(a0, n, p) == 1,
        "a1_in_mu_n": bool(a1) and pow(a1, n, p) == 1,
        "a0_pm_eta": is_pm_eta(a0),
        "a1_pm_eta": is_pm_eta(a1),
        "a0_ord": order_of(a0, p),
        "a1_ord": order_of(a1, p),
        "a0_collapse_to": c0,
        "a1_collapse_to": c1,
        "e3_dlog": e3_dlog,
        "e3_frac": e3_dlog / n,
    }


CASES = [
    (16, 257),
    (32, 1217),
    (32, 929),
    (64, 4481),
    (64, 4673),
    (128, 16001),
    (128, 15233),
    (256, 64513),
    (256, 67073),
]


def main():
    Hn = Harness(
        "gas excess-class ratio census",
        informative="at least one gas excess class at this (n,p)",
    )
    # calibrations
    Hn.expect("n=16,p=257", ok=True)  # 1 antipodal, 0 gas; identity holds on ant
    Hn.expect("n=32,p=929", ok=True)  # known empty excess (vacuous gas stratum)

    print(
        f"{'n':>4}{'p':>8}{'cls':>4}{'ant':>4}{'gas':>4}"
        f"{'r_ok':>5}{'mu0':>4}{'mu1':>4}{'pm0':>4}{'pm1':>4}"
        f"{'c0>=3':>6}{'c1>=3':>6}{'e3fracs':>28}"
    )

    gas_mu0 = gas_mu1 = gas_pm0 = gas_pm1 = 0
    gas_total = 0
    collapse0_nv = collapse0_hit = 0
    collapse1_nv = collapse1_hit = 0
    e3_fracs: list[float] = []
    identity_fail = 0

    for n, p in CASES:
        require_prime(p)
        if (p - 1) % n:
            Hn.drop(f"n={n},p={p}", "n does not divide p-1")
            continue
        H, g, reps = excess_class_reps(p, n)
        zeta = H[1]
        eta = zeta * zeta % p
        rows = [analyze_class(A, B, H, n, p, zeta, eta) for A, B in reps]
        ant = [r for r in rows if r["antipodal"]]
        gas = [r for r in rows if not r["antipodal"]]
        # identity on all classes
        for r in rows:
            if not r["ratio_ok"]:
                identity_fail += 1
        # gas aggregates
        for r in gas:
            gas_total += 1
            gas_mu0 += int(r["a0_in_mu_n"])
            gas_mu1 += int(r["a1_in_mu_n"])
            gas_pm0 += int(r["a0_pm_eta"])
            gas_pm1 += int(r["a1_pm_eta"])
            e3_fracs.append(r["e3_frac"])
            if r["|s0|"] >= 3:
                collapse0_nv += 1
                if r["a0_collapse_to"] is not None:
                    collapse0_hit += 1
            if r["|s1|"] >= 3:
                collapse1_nv += 1
                if r["a1_collapse_to"] is not None:
                    collapse1_hit += 1

        r_ok = all(r["ratio_ok"] for r in rows) if rows else True
        e3s = ",".join(f"{r['e3_frac']:.2f}" for r in gas) if gas else "-"
        print(
            f"{n:>4}{p:>8}{len(rows):>4}{len(ant):>4}{len(gas):>4}"
            f"{int(r_ok):>5}"
            f"{sum(r['a0_in_mu_n'] for r in gas):>4}"
            f"{sum(r['a1_in_mu_n'] for r in gas):>4}"
            f"{sum(r['a0_pm_eta'] for r in gas):>4}"
            f"{sum(r['a1_pm_eta'] for r in gas):>4}"
            f"{sum(1 for r in gas if r['|s0|']>=3 and r['a0_collapse_to'] is not None):>3}/"
            f"{sum(1 for r in gas if r['|s0|']>=3):<2}"
            f"{sum(1 for r in gas if r['|s1|']>=3 and r['a1_collapse_to'] is not None):>3}/"
            f"{sum(1 for r in gas if r['|s1|']>=3):<2}"
            f"{e3s:>28}"
        )

        # per-class detail for gas
        for r in gas:
            print(
                f"      GAS A={r['A']} B={r['B']} e1={r['e1']} p4={r['p4_match']} "
                f"|s|=({r['|s0|']},{r['|s1|']}) a0={r['a0']} a1={r['a1']} "
                f"ord0={r['a0_ord']} ord1={r['a1_ord']} "
                f"c0={r['a0_collapse_to']} c1={r['a1_collapse_to']} "
                f"e3dlog={r['e3_dlog']}"
            )
        for r in ant:
            print(
                f"      ANT A={r['A']} B={r['B']} e1={r['e1']} e3dlog={r['e3_dlog']} "
                f"a0_in_mu={r['a0_in_mu_n']} a0_pm_eta={r['a0_pm_eta']}"
            )

        label = f"n={n},p={p}"
        # ok=True always for the census itself (measurement); informative iff gas
        Hn.row(
            label,
            informative=(len(gas) > 0),
            ok=True,
            stratum="gas" if len(gas) > 0 else "no_gas",
            data={
                "classes": len(rows),
                "ant": len(ant),
                "gas": len(gas),
                "ratio_ok": r_ok,
            },
        )

    print("\n--- AGGREGATE (gas only) ---")
    print(f"  gas classes total          : {gas_total}")
    print(f"  a0 in mu_n                 : {gas_mu0}/{gas_total}")
    print(f"  a1 in mu_n                 : {gas_mu1}/{gas_total}")
    print(f"  a0 = +- eta^k              : {gas_pm0}/{gas_total}")
    print(f"  a1 = +- eta^k              : {gas_pm1}/{gas_total}")
    print(
        f"  a0 collapse (|s0|>=3)      : {collapse0_hit}/{collapse0_nv} "
        f"(mostly 4->3 pigeonhole; see note)"
    )
    print(f"  a1 collapse (|s1|>=3)      : {collapse1_hit}/{collapse1_nv}")
    print(f"  relative-norm identity fails: {identity_fail}")
    if e3_fracs:
        bins = Counter(min(3, int(f * 4)) for f in e3_fracs)
        print(f"  e3 dlog / n quartile bins  : {dict(sorted(bins.items()))} "
              f"(uniform ~{gas_total/4:.1f} each)")

    # allow vacuous no_gas stratum: empty excess / antipodal-only is a real outcome
    rc = Hn.report(verbose=True, allow_vacuous_strata=True)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
