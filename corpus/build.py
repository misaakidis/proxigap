#!/usr/bin/env python3
"""Generate the five corpus views from ledger.json.

Stdlib only, matching linter/stark_lint.py house style. Never edit views/ by hand —
they are overwritten on every run.

    python3 corpus/build.py            # regenerate views
    python3 corpus/build.py --lint     # invariants only, exit 1 on violation
"""

import json
import os
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "corpus", "ledger.json")
VIEWS = os.path.join(ROOT, "corpus", "views")

# status -> (mermaid class, glyph)
STATUS = {
    "THM": ("thm", "■"),
    "PROVED": ("thm", "■"),
    "MEASURED": ("meas", "▨"),
    "EMP": ("emp", "▨!"),
    "DERIV": ("deriv", "▧"),
    "OPEN": ("open", "□"),
    "REFUTED": ("ref", "✗"),
}

LINK_KIND = {
    "identity": "=",
    "definition": "≡",
    "equivalence": "≅",
    "analogy": "~",
    "implies": "⟹",
    "bounds": "≤",
    "measures": "·",
    "needs": "?",
}


def load():
    with open(LEDGER) as fh:
        return json.load(fh)


def md(text):
    """Escape a value for a markdown table cell. Statements here contain `|`
    (divisibility) often enough that unescaped output silently mangles rows."""
    return str(text).replace("|", "\\|").replace("\n", " ")


def dead_ids(claims):
    """Ids that some other claim supersedes."""
    return {s for c in claims.values() for s in c.get("supersedes", [])}


def heads(claims):
    """Chain heads only: a claim is superseded if some other claim supersedes it."""
    dead = set()
    for c in claims.values():
        for s in c.get("supersedes", []):
            dead.add(s)
    return {k: v for k, v in claims.items() if k not in dead}, dead


# ---------------------------------------------------------------- invariants

def lint(data):
    claims = data["claims"]
    problems = []
    _, dead = heads(claims)

    for cid, c in claims.items():
        st = c.get("status")
        if st not in STATUS:
            problems.append(f"{cid}: unknown status {st!r}")

        # (1) no analogy edge inside a proof tree
        for e in c.get("edges", []):
            if e.get("kind") == "analogy" and not c.get("fence"):
                problems.append(f"{cid}: analogy edge to {e['to']} with no fence")
            if e["to"] not in claims:
                problems.append(f"{cid}: edge to unknown claim {e['to']}")

        # (2) nothing cites a refuted claim as support
        for e in c.get("edges", []):
            tgt = claims.get(e["to"], {})
            if tgt.get("status") == "REFUTED" and e.get("kind") in (
                "implies", "bounds", "identity", "equivalence", "definition",
                "needs",
            ):
                problems.append(
                    f"{cid}: supports itself on REFUTED {e['to']}")

        # (2b) a live claim must not lean on a SUPERSEDED one. add_link refuses
        # to create such an edge, but supersede() can strand edges that already
        # exist — which is precisely the propagation failure this ledger exists
        # to catch. The superseding claim itself is exempt: its edge back to its
        # predecessor is how the replacement is recorded.
        if cid not in dead and c["status"] != "REFUTED":
            for e in c.get("edges", []):
                if (e["to"] in dead
                        and e["to"] not in c.get("supersedes", [])
                        and e.get("kind") in (
                            "implies", "bounds", "needs", "identity",
                            "definition", "equivalence")):
                    succ = next((o["id"] for o in claims.values()
                                 if e["to"] in o.get("supersedes", [])), "?")
                    problems.append(
                        f"{cid}: edge -> SUPERSEDED {e['to']}; retarget to {succ}")

        # (3) a THM resting on a MEASURED premise must be flagged EMP
        if st in ("THM", "PROVED"):
            for e in c.get("edges", []):
                if e.get("kind") == "needs":
                    prem = claims.get(e["to"], {})
                    if prem.get("status") == "MEASURED" and not c.get("emp_flag"):
                        problems.append(
                            f"{cid}: {st} rests on MEASURED {e['to']} "
                            f"without emp_flag")

        # (4) homes and code resolve — and the home actually contains the claim.
        # Path-existence alone is too weak: a home can point at a real file that
        # says nothing about the claim, which is how a row ends up sourced to the
        # wrong note and nobody notices.
        home = (c.get("home") or "").split("#")[0]
        if home and home != "-":
            if not os.path.exists(os.path.join(ROOT, home)):
                problems.append(f"{cid}: home not found: {home}")
            elif c.get("home_anchor"):
                try:
                    with open(os.path.join(ROOT, home), errors="replace") as fh:
                        body = fh.read()
                    if c["home_anchor"] not in body:
                        problems.append(
                            f"{cid}: home {home} does not contain anchor "
                            f"{c['home_anchor']!r}")
                except OSError as exc:
                    problems.append(f"{cid}: cannot read home {home}: {exc}")
        for path in c.get("code", []):
            if not os.path.exists(os.path.join(ROOT, path)):
                problems.append(f"{cid}: code not found: {path}")

        # (5) supersession chains resolve
        for s in c.get("supersedes", []):
            if s not in claims:
                problems.append(f"{cid}: supersedes unknown {s}")

    # (6) terminology collisions declared, not silent
    for name, uses in data.get("collisions", {}).items():
        if len(uses) < 2:
            problems.append(f"collision {name!r} declares fewer than 2 uses")

    return problems


# --------------------------------------------------------------- view: spine

def build_spine(data):
    claims = data["claims"]
    live, _ = heads(claims)
    spine = [c for c in live.values() if c.get("spine")]
    spine.sort(key=lambda c: c.get("rank", 99))

    # Claims that were once ON the spine and are no longer: refuted outright, or
    # superseded by a successor. Shown as dead-end branches rather than deleted —
    # a closed branch is the cheapest possible warning to the next person.
    # rank < 30 is the spine's own numbering range; NEG.*/BYPASS.* claims live at
    # 80+ and belong to the negative ledger, not here.
    closed = [c for c in claims.values()
              if (c["status"] == "REFUTED" or c["id"] in dead_ids(claims))
              and c.get("rank", 99) < 30]
    closed.sort(key=lambda c: c.get("rank", 99))

    out = ["# SPINE — the field to the conjecture", "",
           "*Generated by `corpus/build.py`. Do not edit.*", "",
           "Nodes are claims, not notes. A dashed edge is conditional: the "
           "implication holds only under the stated hypothesis, and that "
           "hypothesis is where the chain is actually load-bearing.", "",
           "Red hexagons are **closed branches** — refuted or superseded. They stay "
           "on the map on purpose: the point of drawing them is that nobody walks "
           "down them twice. They may be read, never cited forward.", "",
           "```mermaid", "flowchart TD"]

    shown = {c["id"] for c in spine} | {c["id"] for c in closed}

    for c in spine:
        cls, _ = STATUS[c["status"]]
        label = c["statement"].replace('"', "'")
        out.append(f'  {c["id"].replace(".", "_")}["{c["id"]}<br/>{label}"]:::{cls}')
    for c in closed:
        label = c["statement"].replace('"', "'")
        tag = "REFUTED" if c["status"] == "REFUTED" else "SUPERSEDED"
        out.append(f'  {c["id"].replace(".", "_")}{{{{"{tag}: {c["id"]}'
                   f'<br/>{label}"}}}}:::closed')

    out.append("")
    for c in spine + closed:
        src = c["id"].replace(".", "_")
        for e in c.get("edges", []):
            if e["to"] not in shown:
                continue
            dst = e["to"].replace(".", "_")
            arrow = "-.->" if e.get("under") else "-->"
            lbl = e.get("under") or LINK_KIND.get(e["kind"], e["kind"])
            out.append(f'  {src} {arrow}|"{lbl}"| {dst}')
    # attach each closed branch to its successor so the map shows what replaced it
    for c in claims.values():
        for old in c.get("supersedes", []):
            if old in shown and c["id"] in shown:
                out.append(f'  {old.replace(".", "_")} -.->|"replaced by"| '
                           f'{c["id"].replace(".", "_")}')

    out += ["",
            "  classDef thm fill:#1b5e20,stroke:#0b3d0f,color:#fff",
            "  classDef meas fill:#e65100,stroke:#7f2c00,color:#fff",
            "  classDef emp fill:#b71c1c,stroke:#5d0e0e,color:#fff",
            "  classDef deriv fill:#4a148c,stroke:#25084a,color:#fff",
            "  classDef open fill:#263238,stroke:#0d1417,color:#fff",
            "  classDef closed fill:#7f0000,stroke:#3d0000,color:#fff,"
            "stroke-dasharray: 4 3",
            "```", ""]

    out += ["## The chain as a table", "",
            "| # | id | claim | status | home |", "|---|---|---|---|---|"]
    for i, c in enumerate(spine, 1):
        _, glyph = STATUS[c["status"]]
        out.append(f'| {i} | `{c["id"]}` | {md(c["statement"])} | '
                   f'{glyph} {c["status"]} | `{c.get("home","-")}` |')
    out.append("")

    if closed:
        out += ["## Closed branches — do not walk these again", "",
                "Once part of this chain; now refuted or superseded. Listed so the "
                "effort is not repeated, and so a reader who meets the old claim in "
                "an unrevised note can find out what happened to it.", "",
                "| id | the claim as it stood | why it closed | cite instead |",
                "|---|---|---|---|"]
        succ = {}
        for c in claims.values():
            for old in c.get("supersedes", []):
                succ[old] = c["id"]
        for c in closed:
            repl = f'`{succ[c["id"]]}`' if c["id"] in succ else "— nothing"
            out.append(f'| `{c["id"]}` | {md(c["statement"])} | '
                       f'{md(c.get("why_closed", "superseded"))} | {repl} |')
        out.append("")
    return "\n".join(out)


# --------------------------------------------------------------- view: atlas

def build_atlas(data):
    claims = data["claims"]
    dead = dead_ids(claims)
    by_obj = defaultdict(list)
    for c in claims.values():
        by_obj[c.get("object", "(unassigned)")].append(c)

    out = ["# ATLAS — same object, different formula", "",
           "*Generated by `corpus/build.py`. Do not edit.*", "",
           "One section per object. Rows are formulations of **the same thing**. "
           "The link column is typed, and the type is enforced: `=` exact identity, "
           "`≡` reformulation by definition, `≅` proved equivalence under the stated "
           "hypothesis, `~` analogy — and an `~` may never appear in a proof tree.",
           "",
           "Three row markers, and they mean three different things:", "",
           "- `▨ terminal` — **true**, verified, and leads nowhere. Cite freely; do "
           "not build on it.",
           "- `✗ REFUTED` — **false**. Shown so the formulation is not tried again; "
           "never cite it forward as support.",
           "- `↦ superseded` — was right enough at the time, replaced by a sharper "
           "or corrected form. The successor is named.", "",
           "Everything stays on the map. The rule is *visible everywhere, citable "
           "nowhere* — deleting a dead formulation is how it gets rediscovered.", ""]

    for obj in sorted(by_obj):
        meta = data.get("objects", {}).get(obj, {})
        out.append(f"## `{obj}`" + (f" — {meta['gloss']}" if meta.get("gloss") else ""))
        out.append("")
        if meta.get("note"):
            out += [f"> {meta['note']}", ""]
        # count LENSes among LIVE rows only — a refuted lens is not double-counting
        lenses = sum(1 for c in by_obj[obj]
                     if c.get("form_kind") == "LENS"
                     and c["status"] != "REFUTED" and c["id"] not in dead)
        if lenses > 1:
            out += [f"> **{lenses} of the rows below are `LENS`es** — the same content "
                    f"in different vocabulary. Counting them as independent support "
                    f"is double-counting.", ""]

        succ = {}
        for c in claims.values():
            for old in c.get("supersedes", []):
                succ[old] = c["id"]

        out.append("| form | kind | statement | link | status | home | code |")
        out.append("|---|---|---|---|---|---|---|")
        for c in sorted(by_obj[obj], key=lambda x: x.get("rank", 99)):
            link = "; ".join(
                f'{LINK_KIND.get(e["kind"], e["kind"])} `{e["to"]}`'
                for e in c.get("edges", [])
                if e["kind"] in ("identity", "definition", "equivalence", "analogy")
            ) or "—"
            _, glyph = STATUS[c["status"]]
            if c["status"] == "REFUTED":
                mark = " ✗ **do not retry**"
            elif c["id"] in dead:
                mark = f' ↦ superseded by `{succ.get(c["id"], "?")}`'
            elif c.get("terminal"):
                mark = " ▨ terminal"
            else:
                mark = ""
            code = ", ".join(f"`{p}`" for p in c.get("code", [])) or "—"
            out.append(f'| **{md(c.get("form","—"))}** | {c.get("form_kind","—")} | '
                       f'{md(c["statement"])} | {link} | {glyph} {c["status"]}{mark} | '
                       f'`{c.get("home","-")}` | {code} |')
        out.append("")
    return "\n".join(out)


# ------------------------------------------------------------ view: clusters

def build_clusters(data):
    claims = data["claims"]
    live, _ = heads(claims)
    tree = defaultdict(lambda: defaultdict(list))
    for c in live.values():
        tree[c.get("track", "(untracked)")][c.get("cluster", "(unclustered)")].append(c)

    out = ["# CLUSTERS — the thematic mindmap", "",
           "*Generated by `corpus/build.py`. Do not edit.*", "",
           "```mermaid", "mindmap", "  root((Proxigap<br/>to SA))"]
    for track in sorted(tree):
        out.append(f"    {track}")
        for cluster in sorted(tree[track]):
            out.append(f"      {cluster}")
            for c in sorted(tree[track][cluster], key=lambda x: x["id"])[:6]:
                _, glyph = STATUS[c["status"]]
                out.append(f"        {glyph} {c['id']}")
    out += ["```", ""]

    out += ["## Cluster index with homes and code", ""]
    for track in sorted(tree):
        out.append(f"### {track}")
        out.append("")
        out.append("| cluster | claims | notes | code |")
        out.append("|---|---|---|---|")
        for cluster in sorted(tree[track]):
            cs = tree[track][cluster]
            ids = ", ".join(f"`{c['id']}`" for c in cs)
            notes = ", ".join(sorted({
                f"`{(c.get('home') or '-').split('#')[0]}`" for c in cs}))
            code = ", ".join(sorted({f"`{p}`" for c in cs for p in c.get("code", [])})) or "—"
            out.append(f"| {cluster} | {ids} | {notes} | {code} |")
        out.append("")
    return "\n".join(out)


# ------------------------------------------------------------ view: negative

def build_negative(data):
    claims = data["claims"]
    out = ["# NEGATIVE LEDGER — closed routes, keyed by technique", "",
           "*Generated by `corpus/build.py`. Do not edit.*", "",
           "Keyed by **technique name** rather than by date or note, because this "
           "table's job is to be hit by the next literature search before the work "
           "is repeated.", "",
           "Two kinds of entry, and they are not the same thing:", "",
           "- **REFUTED** — the claim was false. Never cite it as support.",
           "- **TERMINAL** — the finding is *true* and verified, and leads nowhere. "
           "Cite it freely; do not build on it.", "",
           "| technique | verdict | what happened | status | home |",
           "|---|---|---|---|---|"]

    rows = [c for c in claims.values()
            if c["status"] == "REFUTED" or c.get("terminal")]
    rows.sort(key=lambda c: (c.get("technique") or c["id"]).lower())
    for c in rows:
        verdict = "REFUTED" if c["status"] == "REFUTED" else "TERMINAL"
        out.append(f'| **{md(c.get("technique", c["id"]))}** | {verdict} | '
                   f'{md(c.get("why_closed", c["statement"]))} | {c["status"]} | '
                   f'`{c.get("home","-")}` |')
    out.append("")

    if data.get("collisions"):
        out += ["## Terminology collisions", "",
                "Names this corpus has used for two different objects. Reusing one "
                "is a lint error.", "",
                "| name | use A | use B |", "|---|---|---|"]
        for name, uses in sorted(data["collisions"].items()):
            pad = list(uses) + ["", ""]
            out.append(f"| **{name}** | {md(pad[0])} | {md(pad[1])} |")
        out.append("")
    return "\n".join(out)


# ------------------------------------------------------------ view: frontier

def build_frontier(data):
    claims = data["claims"]
    live, _ = heads(claims)
    open_c = [c for c in live.values() if c["status"] in ("OPEN", "EMP")]
    open_c.sort(key=lambda c: c.get("rank", 99))

    out = ["# FRONTIER — what is actually open", "",
           "*Generated by `corpus/build.py`. Do not edit.*", "",
           "Only `OPEN` obligations and `EMP` flags (measured results currently "
           "load-bearing as if proved). Everything else is elsewhere.", ""]

    out += ["## Open obligations", "", "| id | obligation | blocks | home |",
            "|---|---|---|---|"]
    for c in open_c:
        if c["status"] != "OPEN":
            continue
        blocks = ", ".join(f"`{e['to']}`" for e in c.get("edges", [])
                           if e["kind"] == "implies") or "—"
        out.append(f'| `{c["id"]}` | {md(c["statement"])} | {blocks} | `{c.get("home","-")}` |')
    out.append("")

    out += ["## EMP flags — measured, but load-bearing", "",
            "Each row is a place where a measurement is doing a theorem's job. "
            "These are the corpus's real exposure.", "",
            "| id | measured claim | scale measured | used by | home |",
            "|---|---|---|---|---|"]
    for c in open_c:
        if c["status"] != "EMP":
            continue
        used = ", ".join(f"`{u}`" for u in c.get("used_by", [])) or "—"
        out.append(f'| `{c["id"]}` | {md(c["statement"])} | {md(c.get("scale","—"))} | '
                   f'{used} | `{c.get("home","-")}` |')
    out.append("")
    return "\n".join(out)


def main():
    data = load()
    problems = lint(data)

    if "--lint" in sys.argv:
        for p in problems:
            print(f"LINT: {p}")
        print(f"\n{len(problems)} problem(s), {len(data['claims'])} claim(s).")
        return 1 if problems else 0

    os.makedirs(VIEWS, exist_ok=True)
    for name, fn in (("SPINE", build_spine), ("ATLAS", build_atlas),
                     ("CLUSTERS", build_clusters), ("NEGATIVE", build_negative),
                     ("FRONTIER", build_frontier)):
        path = os.path.join(VIEWS, f"{name}.md")
        with open(path, "w") as fh:
            fh.write(fn(data))
        print(f"wrote {os.path.relpath(path, ROOT)}")

    if problems:
        print(f"\n{len(problems)} lint problem(s) — run --lint for detail.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
