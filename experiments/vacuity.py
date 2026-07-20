"""A harness that makes this project's recurring measurement failures impossible.

MOTIVATION.  Across 2026-07-19/20 the same failure recurred at least six times,
on both tracks:

  * `w >= 4` converse rows -- both sides empty, printed nothing, read as PASS
  * `s = 24` rows -- vanishing test only *sufficient* off 2-powers, so the
    comparison was against a stronger statement than intended
  * P1 stabiliser census -- the dangerous stratum was unpopulated at those
    parameters, so "no counterexample" carried no information
  * `i = 1` rows silently dropped by a `p % i == 0` guard -- the CALIBRATION
    case vanished and the run reported a prediction had failed, untested
  * `p = 64753` composite in a prime list, past a `(p-1) % 4` filter
  * `delta_N = -1` points -- no off-diagonal solution admits ANY completion, so
    `delta_N <= 0` holds vacuously
  * (`fold_moment_recursion.md` section 20.1 independently records "a fourth
    tautology class")

Every one is the same shape: **a check that could not have failed**.  Writing
"remember to check informativeness" in a note did not work -- it was violated
within hours, repeatedly.  So it is mechanised here.

WHAT THIS ENFORCES

  1. You MUST declare at least one calibration case with a known answer.
     No calibration -> INVALID.  A calibration that is *absent from the output*
     (e.g. filtered away by a buggy guard) -> INVALID, loudly.
  2. Every row is tagged informative or vacuous by a predicate YOU supply.
     Zero informative rows -> verdict VACUOUS, which is NOT pass.
  2b. Rows may declare a STRATUM.  Any stratum with zero informative rows is
     fatal by default -- the original converse bug passed globally (15 rows
     informative) while the `w = 4` and `w = 5` slices were empty, which is
     precisely the slice the claim needed.  Opt out with
     `allow_vacuous_strata=True` only when you mean it.
  3. Configurations dropped for cost are logged, never silently skipped.
  4. `report()` returns a nonzero exit status on INVALID/VACUOUS, so a shell
     `python3 run.py && git commit ...` cannot commit a vacuous result.

USAGE

    from vacuity import Harness, require_prime

    H = Harness("converse of (a)", informative="both sides nonempty")
    H.expect("s=16,w=2,j=4", tol=0)          # declare the calibration up front
    for (s, w, j) in CASES:
        a, b = measure(s, w, j)
        H.row(f"s={s},w={w},j={j}", informative=(a or b),
              got=a, expected=b, data={"|A|": a, "|B|": b})
    raise SystemExit(H.report())
"""
from __future__ import annotations
import math, sys
from dataclasses import dataclass, field


# ---------------------------------------------------------------- validators

def require_prime(n: int, what: str = "modulus") -> int:
    """Reject composites. `p = 64753 = 13*17*293` once passed a `(p-1)%4` filter."""
    if n < 2 or (n > 2 and n % 2 == 0):
        raise ValueError(f"{what} {n} is not prime")
    for q in range(3, int(math.isqrt(n)) + 1, 2):
        if n % q == 0:
            raise ValueError(f"{what} {n} is not prime ({q} divides it)")
    return n


def require_divides(d: int, n: int, what: str = "") -> None:
    if n % d:
        raise ValueError(f"{what}: {d} does not divide {n}")


# ---------------------------------------------------------------- the harness

@dataclass
class _Row:
    label: str
    informative: bool
    ok: bool | None
    data: dict
    stratum: str | None = None


@dataclass
class Harness:
    name: str
    informative: str                       # prose: what makes a row informative
    _rows: list[_Row] = field(default_factory=list)
    _expected: dict[str, float] = field(default_factory=dict)
    _cal_seen: set[str] = field(default_factory=set)
    _cal_fail: list[str] = field(default_factory=list)
    _dropped: list[tuple[str, str]] = field(default_factory=list)

    # -- calibration ------------------------------------------------------
    def expect(self, label: str, value: float | None = None, tol: float = 1e-9,
               ok: bool | None = None):
        """Declare a calibration case with a known answer.

        `ok=False` declares a KNOWN-NEGATIVE control -- a row that is supposed to
        fail.  That is the strongest calibration available, because it verifies
        the check can still DETECT failure, not merely that it agrees when
        nothing is wrong.  Prefer it where a known counterexample exists.

        The calibration's ABSENCE from the output is itself a failure -- that is
        the bug that silently dropped every `i = 1` row, control included.
        """
        self._expected[label] = (value, tol, ok)

    # -- rows -------------------------------------------------------------
    def row(self, label: str, informative: bool, ok: bool | None = None,
            got: float | None = None, data: dict | None = None,
            stratum: str | None = None):
        if label in self._expected:
            self._cal_seen.add(label)
            want, tol, want_ok = self._expected[label]
            if want is not None:
                if got is None or abs(got - want) > tol:
                    self._cal_fail.append(f"{label}: got {got!r}, expected {want!r} +-{tol}")
            if want_ok is not None:
                if ok is not want_ok:
                    self._cal_fail.append(
                        f"{label}: KNOWN-{'POSITIVE' if want_ok else 'NEGATIVE'} control "
                        f"reported ok={ok!r}, expected {want_ok!r}"
                        + ("  -- the check has stopped detecting a known failure"
                           if want_ok is False else ""))
            elif want is None and ok is False:
                self._cal_fail.append(f"{label}: calibration row reported ok=False")
        self._rows.append(_Row(label, bool(informative), ok, data or {}, stratum))

    def drop(self, label: str, reason: str):
        """Record a configuration not run.  Never skip silently."""
        self._dropped.append((label, reason))

    def feasible(self, label: str, cost: float, limit: float) -> bool:
        if cost > limit:
            self.drop(label, f"cost {cost:.3g} > limit {limit:.3g}")
            return False
        return True

    # -- verdict ----------------------------------------------------------
    def vacuous_strata(self) -> list[str]:
        strata: dict[str, int] = {}
        for r in self._rows:
            if r.stratum is None: continue
            strata.setdefault(r.stratum, 0)
            strata[r.stratum] += r.informative
        return sorted(k for k, v in strata.items() if v == 0)

    def report(self, verbose: bool = True, allow_vacuous_strata: bool = False) -> int:
        n_inf = sum(r.informative for r in self._rows)
        missing = sorted(set(self._expected) - self._cal_seen)
        # A row declared via `expect(ok=False)` is a KNOWN-NEGATIVE control: it is
        # SUPPOSED to report ok=False, and `_cal_fail` already flags it if it ever
        # stops doing so.  Counting it here too made every run carrying such a
        # control verdict FAIL, i.e. made the strongest calibration unusable.
        known_negative = {lbl for lbl, (_, _, want_ok) in self._expected.items()
                          if want_ok is False}
        fails = [r for r in self._rows
                 if r.ok is False and r.label not in known_negative]

        if verbose:
            print(f"\n=== {self.name} ===")
            print(f"informative := {self.informative}")
            w = max([len(r.label) for r in self._rows], default=10)
            for r in self._rows:
                tag = "INFORMATIVE" if r.informative else "vacuous    "
                cal = "  [CAL]" if r.label in self._expected else ""
                extra = "  " + "  ".join(f"{k}={v}" for k, v in r.data.items()) if r.data else ""
                mark = "" if r.ok is None else ("  ok" if r.ok else "  ** FAIL **")
                print(f"  {r.label:<{w}}  {tag}{mark}{cal}{extra}")
            for label, reason in self._dropped:
                print(f"  {label:<{w}}  DROPPED     {reason}")
            print(f"\n  rows={len(self._rows)}  informative={n_inf}  "
                  f"vacuous={len(self._rows)-n_inf}  dropped={len(self._dropped)}")

        if not self._expected:
            print("  VERDICT: INVALID -- no calibration declared. "
                  "Declare a case with a known answer via H.expect().")
            return 2
        if missing:
            print(f"  VERDICT: INVALID -- calibration case(s) ABSENT from output: {missing}. "
                  "A filter probably removed them; a run without its control is not a run.")
            return 2
        if self._cal_fail:
            for m in self._cal_fail:
                print(f"  calibration mismatch: {m}")
            print("  VERDICT: INVALID -- calibration did not reproduce its known answer.")
            return 2
        if n_inf == 0:
            print("  VERDICT: VACUOUS -- zero informative rows. The check could not "
                  "have failed, so passing carries no information.")
            return 3
        if fails:
            print(f"  VERDICT: FAIL -- {len(fails)} informative row(s) failed.")
            return 1
        vs = self.vacuous_strata()
        if vs and not allow_vacuous_strata:
            print(f"  VERDICT: VACUOUS STRATA -- {vs} have zero informative rows. "
                  "The run passes globally while these slices test nothing; if the "
                  "claim lives in one of them, this is the original bug.")
            return 4
        if vs:
            print(f"  (allowed vacuous strata: {vs})")
        print(f"  VERDICT: PASS on {n_inf} informative row(s)"
              + (f", {len(vs)} stratum/strata vacuous but allowed." if vs else "."))
        return 0
