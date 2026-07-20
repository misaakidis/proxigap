"""Self-test: each historical failure mode must be CAUGHT by the harness.

Every case below is a real bug from 2026-07-19/20, reduced.  The suite asserts
not just that the verdicts are right, but that every distinct failure path was
exercised -- otherwise the self-test would itself be vacuous, which would be a
fitting way to fail.
"""
import io, contextlib, sys
sys.path.insert(0, "experiments")
from vacuity import Harness, require_prime

def verdict(build):
    H = Harness("t", informative="test")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        build(H); code = H.report(verbose=False)
    return code, buf.getvalue()

exercised = set()

# 1. no calibration at all
def t1(H): H.row("a", informative=True, ok=True)
c, _ = verdict(t1); assert c == 2, c; exercised.add("no-calibration")

# 2. calibration declared but FILTERED AWAY  (the `p % i == 0` bug: every i=1
#    row, including the control, vanished and the run reported a failed prediction)
def t2(H):
    H.expect("i=1,k=2", value=5.0, tol=0.5)
    H.row("i=2,k=3", informative=True, got=4.9)      # control never emitted
c, out = verdict(t2); assert c == 2 and "ABSENT" in out, (c, out); exercised.add("calibration-absent")

# 3. calibration present but WRONG  (the composite p = 64753 = 13*17*293)
def t3(H):
    H.expect("p=64753", value=5.0, tol=0.5)
    H.row("p=64753", informative=True, got=1.07)
c, out = verdict(t3); assert c == 2 and "did not reproduce" in out, (c, out); exercised.add("calibration-wrong")

# 4. everything vacuous  (w>=4 converse rows: both sides empty; s=24 void rows;
#    P1 census where the dangerous stratum was unpopulated; delta_N = -1 points)
def t4(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=True, got=1.0, ok=True)
    for w in (4, 5, 6, 7):
        H.row(f"w={w}", informative=False, ok=True)   # "OK" but empty
c, out = verdict(t4)
assert c == 0, c                                       # cal row IS informative -> passes
def t4b(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=False, got=1.0, ok=True)  # even the control was empty
    for w in (4, 5, 6, 7): H.row(f"w={w}", informative=False, ok=True)
c, out = verdict(t4b); assert c == 3 and "VACUOUS" in out, (c, out); exercised.add("all-vacuous")

# 5. a genuine failure on an informative row
def t5(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=True, got=1.0, ok=True)
    H.row("real", informative=True, ok=False)
c, out = verdict(t5); assert c == 1 and "FAIL" in out, (c, out); exercised.add("genuine-fail")

# 6. a clean pass
def t6(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=True, got=1.0, ok=True)
    H.row("real", informative=True, ok=True)
c, out = verdict(t6); assert c == 0 and "PASS" in out, (c, out); exercised.add("clean-pass")

# 7. cost gate logs, never silently skips  (C(64,8)=4.4e9, C(32,16)=6e8)
def t7(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=True, got=1.0, ok=True)
    assert not H.feasible("s=64,j=8", cost=4.4e9, limit=2e7)
    H.row("real", informative=True, ok=True)
c, out = verdict(t7); assert c == 0, c
H = Harness("t", informative="x"); H.feasible("x", 1e9, 1e6)
assert H._dropped and "cost" in H._dropped[0][1]; exercised.add("cost-gate-logged")

# 8. composite rejected at the door
try:
    require_prime(64753); raise SystemExit("require_prime accepted 64753")
except ValueError as e:
    assert "13" in str(e), e; exercised.add("composite-rejected")
require_prime(65537)

# 9. a whole STRATUM vacuous while the run passes globally -- the original
#    converse bug exactly: 15 rows informative overall, w=4 and w=5 slices empty
def t9(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.row("cal", informative=True, got=1.0, ok=True, stratum="w=1")
    H.row("w1b", informative=True, ok=True, stratum="w=1")
    for j in (4, 5, 6):
        H.row(f"w4,j={j}", informative=False, ok=True, stratum="w=4")
c, out = verdict(t9); assert c == 4 and "VACUOUS STRATA" in out, (c, out)
exercised.add("vacuous-stratum")
# and the opt-out must work, but only when asked for
H = Harness("t", informative="x"); H.expect("cal", 1.0, 0.1)
H.row("cal", informative=True, got=1.0, ok=True, stratum="a")
H.row("z", informative=False, ok=True, stratum="b")
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    assert H.report(verbose=False, allow_vacuous_strata=True) == 0
assert "allowed vacuous strata" in buf.getvalue()
exercised.add("vacuous-stratum-optout")

# 11. a KNOWN-NEGATIVE control must not by itself sink the verdict to FAIL --
#     otherwise `expect(ok=False)`, documented as the strongest calibration, is
#     unusable: every run carrying one reported FAIL regardless of its real rows.
def t11(H):
    H.expect("cal", value=1.0, tol=0.1)
    H.expect("known-neg", ok=False)
    H.row("cal", informative=True, got=1.0, ok=True)
    H.row("known-neg", informative=True, ok=False)   # supposed to fail
    H.row("real", informative=True, ok=True)
c, out = verdict(t11); assert c == 0 and "PASS" in out, (c, out)
exercised.add("known-negative-does-not-sink")

# 12. ...but if the known-negative control STOPS failing, that is still caught.
def t12(H):
    H.expect("known-neg", ok=False)
    H.row("known-neg", informative=True, ok=True)    # no longer detects the bug
c, out = verdict(t12); assert c == 2 and "KNOWN-NEGATIVE" in out, (c, out)
exercised.add("known-negative-stopped-detecting")

EXPECTED = {"no-calibration","calibration-absent","calibration-wrong","all-vacuous",
            "genuine-fail","clean-pass","cost-gate-logged","composite-rejected",
            "vacuous-stratum","vacuous-stratum-optout",
            "known-negative-does-not-sink","known-negative-stopped-detecting"}
missing = EXPECTED - exercised
assert not missing, f"self-test did not exercise: {missing}"
print(f"vacuity self-test: {len(exercised)}/{len(EXPECTED)} failure paths exercised and caught")
for e in sorted(exercised): print(f"  caught: {e}")
