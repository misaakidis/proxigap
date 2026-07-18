"""Death-law candidates for a(p) (s_census_pricing §31).

Round 1: a>0 ⟺ bq(11). FAIL at 1697.
Round 2: xor(bq11,bq15) FAIL at 1217; and(bq11,bq35) FAIL at 3617.
Round 3 PREDICTIONS (before 1409):
  R1: a(p)=4 ⟺ odd_part(p-1) ∈ {5,7,11} for p≥353; else 0.
      ⇒ a(1409)=4.
  R2: a(p)=0 for all p>641 ⇒ a(1409)=0.
  P2: a(p)∈{0,4} continues.

Claim: [FACT-C] per prime; surviving law [CONJ].
"""
from __future__ import annotations

import sys

sys.path.insert(0, "notes")
from verify_live_pair_Alive2 import census_A  # noqa: E402


def bq(a: int, p: int) -> bool:
    return pow(a, (p - 1) // 4, p) == 1


def odd_part(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def pred_odd5711(p: int) -> int:
    return 4 if odd_part(p - 1) in (5, 7, 11) else 0


def pred_gt641_zero(p: int) -> int:
    return 0 if p > 641 else (4 if p in (353, 449, 641) else -1)


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [1409]
    rows = []
    for p in primes:
        assert (p - 1) % 32 == 0, p
        po = pred_odd5711(p)
        pz = pred_gt641_zero(p)
        print(
            f"PREDICT p={p}: odd_part={odd_part(p-1)} "
            f"| R1=>{po} R2_gt641=>{pz} "
            f"bq11={bq(11,p)} bq15={bq(15,p)} bq35={bq(35,p)}",
            flush=True,
        )
        out = census_A(p, nproc=8)
        a = out["a"]
        print(
            f"CHECK p={p}: a={a} mid={out['mid']} "
            f"R1_ok={a==po} R2_ok={pz<0 or a==pz}",
            flush=True,
        )
        if p >= 353:
            assert a in (0, 4), (p, a)
        rows.append({"p": p, "a": a, "R1": po, "R1_ok": a == po, "odd": odd_part(p - 1)})
    print("SUMMARY", rows)
    print("DONE")
