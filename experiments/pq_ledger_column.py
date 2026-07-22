#!/usr/bin/env python3
"""pq_ledger_column.py -- post-quantum column for the Goldilocks covered-strip ledger.

Extends experiments/field_design_map.py's ledger with a PQ accounting, per the
layer split of notes/pq_security_lens.md:

  IOP core (query soundness, Lambda_max, the proved strip)  = against UNBOUNDED provers
     -> quantum-immune BY TYPE.  query COUNT is UNCHANGED post-quantum.
  Compilation shell (Merkle + Fiat-Shamir + grinding)       = the quantum surface.
     -> grinding Grover-halved (zeta -> zeta/2, restore by doubling to 2*zeta);
        Merkle digest sized for quantum (Grover preimage 2^(n/2) -> 2*lambda;
        BHT collision 2^(n/3), qRAM-caveated -> 3*lambda conservative).

Consequence measured here: the covered-strip QUERY savings are preserved exactly
post-quantum (base-governed, no discount), and their VALUE in proof size grows,
because each saved FRI query saves a Merkle authentication path whose digests are
larger post-quantum. The PQ migration cost lands entirely on the shell (grinding,
digest), never on the arithmetic core.

Model (ledger, rho=1/2, lambda=100): B(d)=log2(1/(1-d)); Johnson d_J=1-sqrt(rho);
proved radius d* = 1-rho-gamma*, gamma*=(1+log2 n)/(2 log2 p); Lambda0=C(n/d0,m/d0).
"""

from math import log2, comb

P_GOLD = 2**64 - 2**32 + 1
RHO = 0.5
LAM = 100.0            # target security bits (classical AND quantum, same target)
ZETA = 20             # grinding bits (ethSTARK default, verified at source 2021/582)


def gamma_star(log2n, log2p):
    return (1 + log2n) / (2 * log2p)


def cell(log2n):
    lp = log2(P_GOLD)
    n = 2 ** log2n
    gJ = RHO ** 0.5 - RHO
    gs = gamma_star(log2n, lp)
    if gs >= gJ:
        return None
    dJ = 1 - RHO ** 0.5
    dstar = 1 - RHO - gs
    BJ = log2(1 / (1 - dJ))
    Bstar = log2(1 / (1 - dstar))
    # condensate list
    w = gs * n
    d0 = 1
    while d0 <= w:
        d0 *= 2
    B = n // d0
    m = int((1 - dstar) * n)
    r = min(m // d0, B)
    L0 = max(comb(B, min(r, B - r)) if B > 0 else 1, 1)
    log2L0 = log2(L0)
    # query counts (IOP layer): quantum-immune, UNCHANGED between classical and PQ
    tJ = LAM / BJ
    tstar = (LAM + log2L0) / Bstar
    saved = tJ - tstar
    return dict(log2n=log2n, gs=gs, dstar=dstar, Bstar=Bstar, log2L0=log2L0,
                tJ=tJ, tstar=tstar, saved=saved, path=log2n)


def main():
    print("=" * 92)
    print("PQ LEDGER COLUMN -- Goldilocks covered strip, rho=1/2, lambda=100")
    print("  IOP query counts: quantum-IMMUNE (unbounded-prover soundness) -> UNCHANGED.")
    print("  Shell: grinding zeta->2*zeta (Grover), digest lambda-> 2*lambda (Grover")
    print("         preimage) .. 3*lambda (BHT collision, qRAM-caveated).")
    print("=" * 92)
    # per-query proof cost = Merkle path depth * digest bits (one authentication path)
    dig_classical = 2 * LAM      # classical Merkle needs 2*lambda for collision resistance
    dig_pq_grover = 2 * LAM      # Grover preimage: 2*lambda suffices (BHT impractical)
    dig_pq_bht = 3 * LAM         # conservative: BHT collision 2^(n/3) -> 3*lambda
    hdr = (f"{'n':>6}{'d*':>7}{'tJ':>6}{'t*':>6}{'qSaved':>8}"
           f"{'clBytes/q':>11}{'pqBytes/q(G)':>13}{'pqBytes/q(BHT)':>15}"
           f"{'clSaved(B)':>11}{'pqSaved(B,G)':>13}{'grind cl->pq':>13}")
    print(hdr)
    for log2n in (12, 14, 16, 18, 20, 22, 24):
        c = cell(log2n)
        if c is None:
            print(f"{2**log2n:>6}  gamma* >= gamma_J -> EMPTY (no coverage)")
            continue
        path = c["path"]
        clq = path * dig_classical / 8            # bytes per query (classical)
        pqq_g = path * dig_pq_grover / 8
        pqq_b = path * dig_pq_bht / 8
        cl_saved_bytes = c["saved"] * clq
        pq_saved_bytes = c["saved"] * pqq_g
        print(f"{2**log2n:>6}{c['dstar']:>7.3f}{c['tJ']:>6.0f}{c['tstar']:>6.0f}"
              f"{c['saved']:>8.0f}{clq:>11.0f}{pqq_g:>13.0f}{pqq_b:>15.0f}"
              f"{cl_saved_bytes:>11.0f}{pq_saved_bytes:>13.0f}"
              f"{ZETA:>7}->{2*ZETA:<4}")
    print()
    print("  qSaved: FRI queries saved by deploying at the proved radius d* vs Johnson.")
    print("          IDENTICAL classical and quantum (base-governed arithmetic core).")
    print("  Bytes/q: one Merkle authentication path = (path depth) x (digest bits)/8.")
    print("  clSaved(B)/pqSaved(B,G): proof bytes saved by the covered strip; PQ(Grover)")
    print("          equals classical here (both use 2*lambda digests); PQ(BHT) = 1.5x.")
    print("  grind: grinding budget doubles (Grover halves PoW) to hold lambda quantum bits.")
    print()
    print("  Reading: the covered-strip advantage is FULLY PRESERVED post-quantum (same")
    print("  queries saved). Its proof-size value is unchanged under the practical (Grover-")
    print("  only) hash model and grows 1.5x under the conservative (BHT) model. The entire")
    print("  PQ migration cost -- 2x grinding, 2-3x digest -- is on the SHELL, never the core.")


if __name__ == "__main__":
    main()
