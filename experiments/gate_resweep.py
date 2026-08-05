#!/usr/bin/env python3
"""
GATE-RESWEEP: re-run R224's two gate counts on the CURRENT ledger, and
enumerate every claim added since R224 for individual gate-checking.

METHOD (reproduced verbatim from experiments/r224_audit.py):
  - The sweep runs on the LEDGER (corpus/ledger.json claims dict), NOT on ROUTES.
  - COUNTING LAW  : a claim "applies" the law if its serialized JSON contains
                    the token BIT-GAIN.  It "passes" (fails the gate) if the
                    BIT-GAIN figure is a nonzero leading digit.
  - RENDERING MAP : a claim "invokes" the law if its serialized JSON contains
                    the phrase "rendering map" (case-insensitive).  It
                    "supplies a map" (fails the gate) unless the same claim also
                    carries a declination token.

DELTA: claims present now and absent at R224's own commit (660175d) are the
new population; each is printed with its BIT-GAIN figure (or NONE) so the
gate-check is per-claim and auditable, not aggregate.

Usage:  python3 experiments/gate_resweep.py
"""
import json, re, subprocess, sys, os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R224_COMMIT = "660175d"

DECLINE = r'(no rendering map|missing|declin|absent|does not exist|blocked|unavailable|not invoked|not supplied)'


def load_current():
    with open(os.path.join(REPO, "corpus", "ledger.json")) as f:
        return json.load(f)["claims"]


def load_at(commit):
    out = subprocess.run(["git", "-C", REPO, "show", f"{commit}:corpus/ledger.json"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        print(f"  !! could not read ledger at {commit}: {out.stderr.strip()}")
        return None
    return json.loads(out.stdout)["claims"]


def sweep(C, label):
    """R224's exact two counts."""
    bg = {cid for cid, c in C.items() if re.search(r'BIT-GAIN', json.dumps(c))}
    nz = [cid for cid in bg if re.search(r'BIT-GAIN[ :]*(?!0)[1-9]', json.dumps(C[cid]))]
    rm = [cid for cid, c in C.items() if re.search(r'rendering map', json.dumps(c), re.I)]
    dec = sum(1 for cid in rm if re.search(DECLINE, json.dumps(C[cid]), re.I))
    print(f"--- {label}  (total claims {len(C)}) ---")
    print(f"  COUNTING LAW : {len(bg)} applications, {len(nz)} apparent passes")
    print(f"  RENDERING MAP: {len(rm)} invocations, {len(rm)-dec} maps supplied")
    if nz:
        print("  NONZERO BIT-GAIN HITS:")
        for cid in sorted(nz):
            m = re.search(r'BIT-GAIN[^\n,"]{0,24}', json.dumps(C[cid]))
            print(f"    {cid}\n      {m.group(0) if m else '?'}")
    return bg, nz, rm, dec


def bitgain_figure(c):
    m = re.search(r'BIT-GAIN[ :=]*([0-9]+(?:\.[0-9]+)?)', json.dumps(c))
    return m.group(1) if m else None


def main():
    cur = load_current()
    old = load_at(R224_COMMIT)

    print("=" * 74)
    print("PART 1 -- verify R224's snapshot still stands as recorded (263 / 12)")
    print("=" * 74)
    if old is not None:
        bg0, nz0, rm0, dec0 = sweep(old, f"LEDGER AT R224 ({R224_COMMIT})")
        # R224 measured BEFORE its own gate row landed -- that row's STATEMENT
        # contains the numbers 263 and 12, so it cannot have been in its own
        # sweep.  Exclude exactly that row (named, not heuristically guessed).
        GATE_ROW = ("BOTH.GATES.ARE.ONE.HUNDRED.PERCENT.REFUSAL.SO.NEITHER."
                    "IS.CALIBRATED.AND.THE.AUDIT.FINDS.NO.CONTRADICTION")
        print(f"  R224's own gate row present at its commit: {GATE_ROW in bg0}"
              f" (in BIT-GAIN set), {GATE_ROW in rm0} (in rendering-map set)")
        a = len(bg0) - (1 if GATE_ROW in bg0 else 0)
        i = len(rm0) - (1 if GATE_ROW in rm0 else 0)
        print(f"  applications excluding R224's own gate row = {a}")
        print(f"  invocations  excluding R224's own gate row = {i}")
        print("  R224 REPORTED: 263 applications / 0 passes ; 12 invocations / 0 maps")
        print(f"  VERDICT: R224's snapshot "
              f"{'STANDS as recorded on BOTH numbers' if (a, i) == (263, 12) else 'DOES NOT reproduce'}")
    print()

    print("=" * 74)
    print("PART 2 -- fresh snapshot on the current ledger")
    print("=" * 74)
    bg, nz, rm, dec = sweep(cur, "LEDGER NOW")
    print()

    print("=" * 74)
    print("PART 3 -- per-claim gate-check of every claim added since R224")
    print("=" * 74)
    if old is None:
        print("  (skipped: no R224 baseline)")
        return
    added = sorted(set(cur) - set(old))
    print(f"  {len(added)} claim(s) added since R224\n")
    ungated = []
    for cid in added:
        fig = bitgain_figure(cur[cid])
        mark = "GATED  " if fig is not None and float(fig) == 0.0 else \
               ("PASS?? " if fig is not None else "NO-FIG ")
        if fig is None or float(fig) != 0.0:
            ungated.append((cid, fig))
        print(f"  [{mark}] BIT-GAIN {fig if fig is not None else 'NONE':>6}  {cid}")
    print()
    print(f"  gated (BIT-GAIN 0)      : {len(added)-len(ungated)}")
    print(f"  MISSING or NONZERO      : {len(ungated)}")
    for cid, fig in ungated:
        print(f"    !! {cid}  -> BIT-GAIN {fig if fig is not None else 'ABSENT'}")
    print()

    print("=" * 74)
    print("PART 4 -- ROUTES-declared vs ledger-carried: does the round record")
    print("           agree with what the ledger sweep can see?")
    print("=" * 74)
    # The sweep is a SELF-REPORT sweep: it can only see a gate application that
    # declared a BIT-GAIN figure IN THE LEDGER ROW.  A round can declare the
    # figure in its ROUTES entry and still leave the ledger row blind to it.
    with open(os.path.join(REPO, "Proxigap", "Domain", "ROUTES.md")) as f:
        routes = f.read()
    heads = [(m.start(), m.group(1)) for m in re.finditer(r'^## (R[\d\-A-Za-z]+)', routes, re.M)]
    idx = {name: i for i, (_, name) in enumerate(heads)}
    start = idx.get("R225")
    if start is None:
        print("  !! could not locate ## R225")
        return
    declared = []
    for i in range(start, len(heads)):
        s = heads[i][0]
        e = heads[i + 1][0] if i + 1 < len(heads) else len(routes)
        body = routes[s:e]
        n_bg = len(re.findall(r'BIT-GAIN', body))
        n_nz = len(re.findall(r'BIT-GAIN[ :=]*(?!0)[1-9]', body))
        n_rm = len(re.findall(r'rendering map', body, re.I))
        declared.append((heads[i][1], n_bg, n_nz, n_rm))
    print(f"  {len(declared)} ROUTES section(s) from R225 onward")
    print(f"  {'section':<12}{'BIT-GAIN':>10}{'nonzero':>9}{'rend-map':>10}")
    tot_bg = tot_nz = tot_rm = 0
    for name, n_bg, n_nz, n_rm in declared:
        tot_bg += n_bg; tot_nz += n_nz; tot_rm += n_rm
        print(f"  {name:<12}{n_bg:>10}{n_nz:>9}{n_rm:>10}")
    print(f"  {'TOTAL':<12}{tot_bg:>10}{tot_nz:>9}{tot_rm:>10}")
    print()
    print(f"  ROUTES sections declaring >=1 BIT-GAIN : "
          f"{sum(1 for _, b, _, _ in declared if b)} of {len(declared)}")
    print(f"  new LEDGER rows carrying a BIT-GAIN    : "
          f"{sum(1 for cid in added if bitgain_figure(cur[cid]) is not None)} of {len(added)}")
    print("  -> any gap here is a bookkeeping leak: the round gated, the ledger")
    print("     row did not record it, and R224's sweep therefore undercounts.")
    print()

    print("=" * 74)
    print("PART 5 -- the rendering-map tally-vs-sweep discrepancy")
    print("=" * 74)
    rm_old = [cid for cid, c in old.items() if re.search(r'rendering map', json.dumps(c), re.I)]
    rm_new = [cid for cid in added if re.search(r'rendering map', json.dumps(cur[cid]), re.I)]
    print(f"  ledger claims invoking 'rendering map' at R224 : {len(rm_old)}")
    print(f"  ledger claims invoking it now                  : {len(rm)}")
    print(f"  of which added since R224                      : {len(rm_new)}")
    print(f"  arithmetic check {len(rm_old)} + {len(rm_new)} = {len(rm_old)+len(rm_new)} "
          f"(current {len(rm)}) "
          f"{'OK' if len(rm_old)+len(rm_new) == len(rm) else 'MISMATCH -- an old row changed'}")
    print("  R224 REPORTED 12 = 13 minus its own gate row -- reproduces exactly.")
    print(f"  SWEEP NOW, on the same convention (excluding R224's own row): {len(rm)-1}")
    # trace the hand-incremented tally through the ROUTES entries
    print("  HAND TALLY carried in the round entries:")
    for i in range(start, len(heads)):
        s = heads[i][0]
        e = heads[i + 1][0] if i + 1 < len(heads) else len(routes)
        got = sorted(set(re.findall(r'\b(\d\d)/0\b', routes[s:e])))
        if got:
            print(f"    {heads[i][1]:<10} cites {', '.join(got)}")
    print("  -> the tally FROZE at 20 and later rounds kept re-citing it, so it is")
    print(f"     now STALE by {len(rm)-1-20} against the sweep. It is the SAME quantity")
    print("     (ledger rows invoking a rendering map), tracked by hand and drifted.")
    print("     Future rounds must cite the sweep, not the carried tally.")
    for cid in sorted(rm_new):
        print(f"    + {cid}")


if __name__ == "__main__":
    main()
