#!/usr/bin/env python3
"""mcp_server.py — the corpus as MCP tools, with the invariants enforced at
write time.

Every mutating tool applies the change, re-runs `corpuslib.lint`, and reverts if
the change would introduce a problem.  The CLI (`build.py --lint`) and the server
run the same code, so there is one definition of well-formed.

Register in .mcp.json:
  {"mcpServers": {"proxigap-corpus": {"command": "python3",
                                      "args": ["corpus/mcp_server.py"]}}}
"""

import copy
import json
import sys

import corpuslib as C
import build

PROTOCOL = "2024-11-05"


# --------------------------------------------------------------------------
# write helper: apply, lint, revert on violation
# --------------------------------------------------------------------------

def guarded(mutate, deep=False):
    g = C.load()
    before = copy.deepcopy(g)
    result = mutate(g)
    if isinstance(result, dict) and result.get("refused"):
        return result
    problems = C.lint(g, deep=deep)
    new = [p for p in problems if p not in C.lint(before, deep=deep)]
    if new:
        return {"refused": True, "reason": "would violate ledger invariants",
                "problems": new}
    C.save(g)
    out = {"ok": True}
    if isinstance(result, dict):
        out.update(result)
    return out


# --------------------------------------------------------------------------
# read tools
# --------------------------------------------------------------------------

def t_ask(a):
    """The RAG entry point. Returns a position, not a list of hits: every item
    carries its standing, what it rests on, what contradicts it, what is closed
    nearby, and whether the literature was searched."""
    g = C.load()
    q = C.tokens(a.get("query", ""))
    ns = C.nodes(g)

    def score(rec):
        text = " ".join(str(rec.get(f, "")) for f in
                        ("statement", "expr", "name", "gloss", "scope",
                         "asks", "holds_when", "payoff"))
        return C.jaccard(q, C.tokens(text))

    WEIGHT = {"claim": 1.0, "formula": 1.0, "question": 0.9, "bridge": 0.7,
              "object": 0.5, "concept": 0.45, "domain": 0.4, "regime": 0.4,
              "literature": 0.5}
    ranked = sorted(((score(v) * WEIGHT.get(v["_type"], 0.5), k, v)
                     for k, v in ns.items()),
                    key=lambda x: -x[0])[:a.get("limit", 12)]
    hits = []
    for s, k, v in ranked:
        if s <= 0:
            continue
        h = {"id": k, "type": v["_type"], "score": round(s, 3),
             "text": v.get("statement") or v.get("expr") or v.get("name"),
             "status": v.get("status"), "standing": v.get("standing"),
             "holds_in": v.get("holds_in"), "holds_when": v.get("holds_when"),
             "provenance": v.get("provenance"),
             "read_depth": v.get("read_depth")}
        if v.get("read_depth") == "COMMIT" and v.get("status") in ("THM", "PROVED"):
            h["sourcing"] = ("mined from the commit message; the note was not read "
                             "in context")
        for t in (v.get("provenance") or [])[:1]:
            w = C.sampling_warning(g, t["commit"])
            if w:
                h["era_warning"] = w
        if v.get("standing") in C.NOT_CITABLE:
            h["warning"] = (f"standing is {v['standing']} — "
                            f"may not be used as support")
        if v["_type"] == "formula":
            paths = C.live_paths(g, k)
            if paths:
                ind, tot = C.independent(g, k)
                h["rests_on"] = [[f"{'+'.join(st['from'])}",
                                  ",".join(st.get("via") or [])]
                                 for st in paths[0]]
                h["independent_paths"] = f"{ind} of {tot}"
            dead = [p for p in C.derivation_paths(g, k)
                    if p and any(st.get("standing") != "LIVE" for st in p)]
            if dead:
                h["broken_derivations"] = len(dead)
        h["contradicted_by"] = [e["to"] for e in C.edges_of(v)
                                if e.get("kind") == "contradicts"] + \
                               [ok for ok, ov in ns.items()
                                if any(e.get("kind") == "contradicts"
                                       and e.get("to") == k
                                       for e in C.edges_of(ov))]
        hits.append(h)

    closed = [{"id": k, "standing": v["standing"],
               "text": v.get("statement") or v.get("expr"),
               "killed_by": v.get("killed_by"),
               "successor": v.get("superseded_by")}
              for k, v in ns.items()
              if v.get("standing") in ("REFUTED", "TERMINAL", "SUPERSEDED")
              and score(v) > 0.05]
    def _lit_score(v):
        return max([C.jaccard(q, C.tokens(v.get("scope", "") + " "
                                          + v.get("summary", "")))]
                   + [C.jaccard(q, C.tokens(a)) for a in v.get("about", [])])
    lit = sorted(({"id": k, "about": v.get("about"), "scope": v.get("scope"),
                   "verdict": v.get("verdict"), "as_of": v.get("as_of"),
                   "summary": v.get("summary"),
                   "score": round(_lit_score(v), 3)}
                  for k, v in g["literature"].items() if _lit_score(v) > 0.06),
                 key=lambda x: -x["score"])[:6]
    quar = [x for x in g["quarantine"]
            if C.jaccard(q, C.tokens(x.get("subject", ""))) > 0.05]
    cov = C.coverage(g, "month")
    return {"hits": hits, "closed_nearby": closed, "literature": lit,
            "open_in_quarantine": quar,
            "coverage": {b: f"{c['pct']}% of {c['commits']} commits cited"
                         for b, c in cov.items()},
            "note": ("`closed_nearby`, `open_in_quarantine` and `literature` "
                     "are the point: 'that was tried, here is where it died' "
                     "and 'nobody knows, as of this date'.")}


def t_search(a):
    g = C.load()
    ns = C.nodes(g)
    q = (a.get("query") or "").lower()
    out = []
    for k, v in ns.items():
        if a.get("type") and v["_type"] != a["type"]:
            continue
        if a.get("standing") and v.get("standing") != a["standing"]:
            continue
        if a.get("status") and v.get("status") != a["status"]:
            continue
        if a.get("object") and v.get("object") != a["object"]:
            continue
        if a.get("domain") and a["domain"] not in (v.get("domains") or []):
            continue
        if a.get("regime") and a["regime"] not in (v.get("holds_in") or []):
            continue
        blob = json.dumps(v, ensure_ascii=False).lower()
        if q and q not in blob:
            continue
        out.append({"id": k, "type": v["_type"], "status": v.get("status"),
                    "standing": v.get("standing"),
                    "text": (v.get("statement") or v.get("expr")
                             or v.get("name") or "")})
    return {"count": len(out), "results": out[:a.get("limit", 60)]}


def t_get(a):
    g = C.load()
    ns = C.nodes(g)
    rec = ns.get(a["id"])
    if not rec:
        return {"error": f"{a['id']} not found"}
    out = dict(rec)
    out["volatility"] = C.volatility(g, a["id"])
    if rec.get("standing") == "SUPERSEDED":
        out["cite_instead"] = C.chain_head(g, a["id"])
    if rec["_type"] == "formula":
        ind, tot = C.independent(g, a["id"])
        out["derivations"] = {"paths": tot, "independent": ind}
    return out


def t_provenance(a):
    g = C.load()
    rec = C.nodes(g).get(a["id"])
    if not rec:
        return {"error": "not found"}
    return {"id": a["id"], "attestations": rec.get("provenance", []),
            "derivation_steps": [s for s in g["steps"]
                                 if s.get("to") == a["id"]
                                 or a["id"] in s.get("from", [])],
            "note": "provenance = where it was STATED; steps = where it was DERIVED"}


def t_derivation(a):
    g = C.load()
    paths = C.derivation_paths(g, a["id"])
    ind, tot = C.independent(g, a["id"])
    return {"id": a["id"], "independent_paths": ind, "total_paths": tot,
            "paths": [[{"from": s["from"], "via": s.get("via"),
                        "standing": s.get("standing"),
                        "commit": (s.get("provenance") or [{}])[0].get("commit"),
                        "introduces_hypothesis": s.get("introduces_hypothesis")}
                       for s in p] for p in paths if p]}


def t_independence(a):
    g = C.load()
    ind, tot = C.independent(g, a["id"])
    return {"id": a["id"], "independent": ind, "live_paths": tot,
            "verdict": ("genuinely independent confirmation" if ind > 1 else
                        "ONE argument — restatements, not independent routes"
                        if tot > 1 else "single path")}


def t_downstream(a):
    g = C.load()
    ns, hit = C.nodes(g), set()
    frontier = {a["id"]}
    while frontier:
        cur = frontier.pop()
        for s in g["steps"]:
            if cur in s.get("from", []) and s["to"] not in hit:
                hit.add(s["to"])
                frontier.add(s["to"])
        for k, v in ns.items():
            if k in hit:
                continue
            if any(e.get("to") == cur and e.get("kind") in C.SUPPORT_EDGES
                   for e in C.edges_of(v)):
                hit.add(k)
                frontier.add(k)
    return {"id": a["id"], "count": len(hit),
            "would_be_affected": sorted(hit),
            "note": "re-check each of these if the named node changes"}


def t_object_forms(a):
    g = C.load()
    obj = a["object"]
    fs = [{"id": k, "expr": v.get("expr"), "kind": v.get("kind"),
           "status": v.get("status"), "standing": v.get("standing"),
           "canonical": bool(v.get("canonical"))}
          for k, v in g["formulas"].items()
          if obj in (v.get("symbols") or {}).values()]
    equiv = sum(1 for f in fs if not f["canonical"])
    return {"object": obj, "meta": g["objects"].get(obj), "formulas": fs,
            "claims": [k for k, v in g["claims"].items()
                       if v.get("object") == obj],
            "warning": (f"{equiv} of these are non-canonical forms — counting "
                        f"them as independent support is double-counting"
                        if equiv > 1 else None)}



def t_dossier(a):
    """Everything held about one object or mechanism, in one call.

    `ask` ranks across the whole graph; `dossier` is the opposite move -- fix the
    subject and return its complete file. The `unbanked` block is the half that
    keeps it honest: how much of the repository still discusses this that the
    corpus has never read. Absence from a dossier is UNSEARCHED, not absent.
    """
    g = C.load()
    d = C.dossier(g, a["id"], with_unbanked=a.get("unbanked", True))
    if d.get("error"):
        return d
    def brief(m):
        return {k: {"text": v.get("statement") or v.get("expr"),
                    "status": v.get("status"), "standing": v.get("standing"),
                    "read_depth": v.get("read_depth"),
                    "verified_how": v.get("verified_how"),
                    "provenance": v.get("provenance")}
                for k, v in m.items()}
    out = {"id": d["id"], "registry": d["registry"], "counts": d["counts"],
           "live": brief(d["live"]), "closed": brief(d["closed"]),
           "steps": d["steps"], "bridges": d["bridges"],
           "literature": d["literature"], "questions": d["questions"],
           "quarantine": d["quarantine"]}
    if d.get("unbanked"):
        u = d["unbanked"]
        out["unbanked"] = {
            "terms": u["terms"], "total_mentions": u["total"],
            "files_not_cited": u["n_files"], "top_files": u["files"],
            "_note": "these files mention the subject and nothing in the corpus "
                     "cites them. Read them with `python3 corpus/batch.py read "
                     "<sha>` before concluding anything is absent."}
    return out


def t_regime(a):
    g = C.load()
    r = a["regime"]

    def within(x):
        cur, seen = x, set()
        while cur and cur not in seen:
            if cur == r:
                return True
            seen.add(cur)
            cur = g["regimes"].get(cur, {}).get("parent")
        return False
    ns = C.nodes(g)
    holds = [k for k, v in ns.items()
             if any(within(x) for x in (v.get("holds_in") or []))]
    narrower = [k for k, v in ns.items()
                for x in (v.get("holds_in") or [])
                if x != r and within(x) is False and r != x
                and g["regimes"].get(r, {}).get("parent") == x]
    return {"regime": r, "meta": g["regimes"].get(r), "holds_here": holds,
            "proved_in_a_narrower_regime_than_used": sorted(set(narrower)),
            "note": "the second list is the scope error this program makes most"}


def t_literature(a):
    g = C.load()
    q = C.tokens(a.get("subject", ""))
    out = []
    for k, v in g["literature"].items():
        s = max([C.jaccard(q, C.tokens(v.get("scope", "")))]
                + [C.jaccard(q, C.tokens(x)) for x in v.get("about", [])] or [0])
        if s > 0.05 or not q:
            out.append({"id": k, "score": round(s, 3), "about": v.get("about"),
                        "scope": v.get("scope"), "verdict": v.get("verdict"),
                        "summary": v.get("summary"), "as_of": v.get("as_of"),
                        "provenance": v.get("provenance")})
    return {"results": sorted(out, key=lambda x: -x["score"]),
            "reminder": "a NOT-FOUND is perishable — check as_of"}


def t_contradictions(a):
    g = C.load()
    ns = C.nodes(g)
    out = []
    for k, v in ns.items():
        for e in C.edges_of(v):
            if e.get("kind") == "contradicts":
                out.append({"a": k, "b": e["to"],
                            "a_standing": v.get("standing"),
                            "b_standing": ns.get(e["to"], {}).get("standing"),
                            "unresolved": (v.get("standing") == "LIVE" and
                                           ns.get(e["to"], {}).get("standing")
                                           == "LIVE")})
    return {"contradictions": out}


def t_negative(a):
    g = C.load()
    ns = C.nodes(g)
    key = (a.get("technique") or "").lower()
    out = []
    for k, v in ns.items():
        if v.get("standing") not in ("REFUTED", "TERMINAL", "SUPERSEDED"):
            continue
        blob = json.dumps(v, ensure_ascii=False).lower()
        if key and key not in blob:
            continue
        out.append({"id": k, "standing": v["standing"],
                    "text": v.get("statement") or v.get("expr"),
                    "killed_by": v.get("killed_by"),
                    "why_closed": v.get("why_closed"),
                    "successor": v.get("superseded_by")})
    return {"results": out,
            "note": "REFUTED = false, never cite. TERMINAL = true but leads "
                    "nowhere, cite freely, never build on."}


def t_frontier(a):
    """What is open -- and, for each, what has already been ruled out on it.
    An open question without its closed routes attached invites re-running them."""
    g = C.load()
    ns = C.nodes(g)
    # A subject shared by most questions (O.family, O.delta_star) carries no
    # discriminating information: matching on it attaches the same generic
    # closures to everything. Keep only subjects that are actually specific.
    from collections import Counter
    freq = Counter(x for v in g["questions"].values()
                   for x in (set(v.get("about") or [])
                             | {e["to"] for e in C.edges_of(v)}))
    ubiquitous = {x for x, n in freq.items() if n > len(g["questions"]) / 2}
    qs = []
    for k, v in g["questions"].items():
        subj = (set(v.get("about") or [])
                | {e["to"] for e in C.edges_of(v)}) - ubiquitous
        tok = C.tokens(v.get("asks", "") + " " + v.get("settled_by", ""))
        closed = [{"id": ck, "standing": cv["standing"],
                   "text": cv.get("statement") or cv.get("expr"),
                   "why": cv.get("why_closed") or ""}
                  for ck, cv in ns.items()
                  if cv.get("standing") in ("REFUTED", "TERMINAL", "SUPERSEDED")
                  and (subj & (set(cv.get("about") or [])
                               | {e["to"] for e in C.edges_of(cv)}
                               | {cv.get("object")})
                       or C.jaccard(tok, C.tokens(cv.get("statement")
                                                  or cv.get("expr") or "")) > 0.14)]
        lit = [{"id": lk, "verdict": lv["verdict"], "as_of": lv["as_of"],
                "summary": lv.get("summary", "")}
               for lk, lv in g["literature"].items()
               if subj & set(lv.get("about") or [])]
        qs.append({"id": k, **v, "volatility": C.volatility(g, k),
                   "already_closed_on_this": closed[:6],
                   "literature_searched": lit})
    unver = [{"id": k, "text": v.get("statement") or v.get("expr"),
              "verified_how": v.get("verified_how")}
             for k, v in {**g["claims"], **g["formulas"]}.items()
             if v.get("standing") == "UNVERIFIED"]
    return {"questions": sorted(qs, key=lambda x: -x["volatility"]),
            "unverified": unver, "quarantine": g["quarantine"],
            "note": "`already_closed_on_this` and `literature_searched` are the "
                    "point: an open question shown without its closed routes "
                    "invites re-running them."}


def t_at_commit(a):
    g = C.load()
    sha = a["commit"]
    ns = C.nodes(g)
    out = [{"id": k, "type": v["_type"],
            "text": v.get("statement") or v.get("expr") or ""}
           for k, v in ns.items()
           if any(t.get("commit", "").startswith(sha)
                  for t in v.get("provenance", []))]
    steps = [s for s in g["steps"]
             if any(t.get("commit", "").startswith(sha)
                    for t in s.get("provenance", []))]
    return {"commit": sha, "asserts": out, "derivation_steps": steps}


def t_coverage(a):
    """How densely the corpus actually represents each stretch of history."""
    g = C.load()
    cov = C.coverage(g, a.get("bucket", "week"))
    thin = [b for b, c in cov.items() if c["pct"] < C.THIN]
    import collections
    dom = collections.Counter(x for v in g["claims"].values()
                              for x in v.get("domains", []))
    return {"by_period": cov, "sampled_not_swept": thin,
            "claims_per_domain": dict(dom.most_common()),
            "note": "The traversal READ every commit and BANKED from a fraction: "
                    "round-level commits were mined, the notes/WIP/experiments "
                    "mass was skimmed. Early eras work in many small commits and "
                    "are therefore SAMPLED. In a sampled stretch, absence of a "
                    "result means UNSEARCHED, not absent. Claims per domain are "
                    "included for the same reason: D.coding dominates, and the "
                    "satellite domains are lightly covered rather than balanced."}


def t_bridges(a):
    g = C.load()
    d = a.get("domain")
    out = [{"id": k, "type": v.get("type"), "domains": v.get("domains"),
            "what": v.get("what"), "fence": v.get("fence"),
            "deductive": v.get("type") in C.BRIDGE_DEDUCTIVE,
            "on_proof_path": bool(v.get("on_proof_path"))}
           for k, v in g["bridges"].items()
           if not d or d in (v.get("domains") or [])]
    return {"bridges": sorted(out, key=lambda x: (not x["deductive"], x["id"])),
            "note": "ISOMORPHISM and SPECIALIZATION may carry deduction. "
                    "SHARED-MECHANISM is intuition only. ANALOGY is decoration "
                    "and carries a fence saying why."}


def t_domain_map(a):
    g = C.load()
    d = a["domain"]
    ns = C.nodes(g)
    return {"domain": d, "meta": g["domains"].get(d),
            "claims": [{"id": k, "statement": v["statement"],
                        "status": v.get("status"), "standing": v.get("standing")}
                       for k, v in g["claims"].items()
                       if d in (v.get("domains") or [])],
            "bridges": [k for k, v in g["bridges"].items()
                        if d in (v.get("domains") or [])],
            "concepts": sorted({c for v in g["claims"].values()
                                if d in (v.get("domains") or [])
                                for c in (v.get("concepts") or [])})}


def t_concept(a):
    g = C.load()
    c = a["concept"]
    return {"concept": c, "meta": g["concepts"].get(c),
            "claims": [k for k, v in g["claims"].items()
                       if c in (v.get("concepts") or [])],
            "derivation_steps": [f"{'+'.join(s['from'])} -> {s['to']}"
                                 for s in g["steps"] if c in (s.get("via") or [])],
            "formulas_using_it": [k for k, v in g["formulas"].items()
                                  if any(e.get("to") == c
                                         for e in C.edges_of(v))],
            "note": "a concept appearing across several DOMAINS is where the "
                    "unification actually lives"}


def t_lint(a):
    g = C.load()
    p = C.lint(g, deep=a.get("deep", True), anchors=a.get("anchors", False))
    return {"problems": p, "count": len(p), "notices": C.notices(g),
            "stats": build.stats(g)}


def t_pin(a):
    """Resolve an anchor on demand.  Provenance is commit+file at write time;
    the anchor is the precision you buy when the claim matters."""
    def m(g):
        for coll in ("claims", "formulas"):
            if a["id"] in g[coll]:
                for t in g[coll][a["id"]].get("provenance", []):
                    if t.get("commit", "").startswith(a["commit"]):
                        if a.get("anchor"):
                            t["anchor"] = a["anchor"]
                        ok, detail = C.pin(t)
                        if a.get("anchor") and not ok:
                            return {"refused": True, "reason": detail,
                                    "tuple": t}
                        return {"pinned": a["id"], "detail": detail,
                                "tuple": t}
                return {"refused": True, "reason": "no such provenance tuple"}
        return {"refused": True, "reason": "not found"}
    return guarded(m, deep=True)


# --------------------------------------------------------------------------
# write tools
# --------------------------------------------------------------------------

CLAIM_FIELDS = ["statement", "precise", "status", "standing", "object",
                "domains", "concepts", "holds_in", "provenance", "evidence",
                "verified_how", "payoff", "edges", "states", "killed_by",
                "why_closed", "superseded_by", "read_depth"]
FORMULA_FIELDS = ["expr", "latex", "kind", "status", "standing", "holds_when",
                  "holds_in", "symbols", "provenance", "evidence",
                  "verified_how", "payoff", "canonical", "edges", "area",
                  "killed_by", "why_closed", "superseded_by", "read_depth"]


def t_add_claim(a):
    def m(g):
        if a["id"] in g["claims"]:
            return {"refused": True, "reason": "id already exists"}
        dups = C.near_duplicates(a.get("statement", ""), g["claims"])
        if dups and not a.get("force"):
            return {"refused": True,
                    "reason": "near-duplicate of an existing claim — add a "
                              "provenance tuple to it instead of minting a "
                              "second node (pass force:true only if genuinely "
                              "distinct)",
                    "candidates": dups[:5]}
        g["claims"][a["id"]] = {k: a[k] for k in CLAIM_FIELDS if k in a}
        g["claims"][a["id"]].setdefault("standing", "LIVE")
        return {"added": a["id"], "near_duplicates_checked": True}
    return guarded(m, deep=True)


def t_add_formula(a):
    def m(g):
        if a["id"] in g["formulas"]:
            return {"refused": True, "reason": "id already exists"}
        g["formulas"][a["id"]] = {k: a[k] for k in FORMULA_FIELDS if k in a}
        g["formulas"][a["id"]].setdefault("standing", "LIVE")
        return {"added": a["id"]}
    return guarded(m, deep=True)


def t_add_step(a):
    def m(g):
        g["steps"].append({k: a[k] for k in
                           ("from", "to", "via", "introduces_hypothesis",
                            "provenance", "standing", "verified_how")
                           if k in a})
        g["steps"][-1].setdefault("standing", "LIVE")
        return {"added": f"{'+'.join(a['from'])} -> {a['to']}"}
    return guarded(m, deep=True)


def t_attest(a):
    """The commonest write: another commit says the same thing. One node, many
    attestations — never a second node."""
    def m(g):
        for coll in ("claims", "formulas"):
            if a["id"] in g[coll]:
                g[coll][a["id"]].setdefault("provenance", []).append(
                    {k: a[k] for k in ("commit", "date", "file", "anchor")
                     if k in a})
                return {"attested": a["id"],
                        "attestations": len(g[coll][a["id"]]["provenance"])}
        return {"refused": True, "reason": "no such claim or formula"}
    return guarded(m, deep=True)


def t_register(a):
    """Register a domain, regime, object or concept.  The registries are OPEN:
    a topic the initial list did not anticipate is a reason to add a category,
    not to force the work into a wrong one.  The only guard is against
    re-minting something that already exists under another name."""
    coll = a["kind"] + "s"
    if coll not in ("domains", "regimes", "objects", "concepts"):
        return {"refused": True,
                "reason": "kind must be domain/regime/object/concept"}

    def m(g):
        if a["id"] in g[coll]:
            return {"refused": True, "reason": "already registered"}
        rec = a.get("record", {})
        sim = C.similar_ids(f"{a['id']} {rec.get('name', '')} "
                            f"{rec.get('gloss', '')}", g[coll])
        if sim and not a.get("force"):
            return {"refused": True,
                    "reason": "looks like an existing category under a new "
                              "name — use it, or pass force:true if genuinely "
                              "different",
                    "candidates": sim[:5]}
        g[coll][a["id"]] = rec
        out = {"registered": a["id"], "in": coll, "count": len(g[coll])}
        cap = C.BUDGETS.get(coll)
        if cap and len(g[coll]) > cap:
            out["notice"] = (f"{len(g[coll])} entries vs soft budget {cap}; the "
                             f"budget is advisory — it exists so the registry "
                             f"stays small enough to reload every batch. "
                             f"Consolidate, or raise it on purpose.")
        return out
    return guarded(m, deep=True)


def t_update(a):
    def m(g):
        for coll in ("claims", "formulas", "objects", "concepts", "domains",
                     "regimes", "bridges", "questions", "literature"):
            if a["id"] in g[coll]:
                g[coll][a["id"]].update(a.get("patch", {}))
                return {"updated": a["id"]}
        return {"refused": True, "reason": "not found"}
    return guarded(m, deep=True)


def t_add_link(a):
    def m(g):
        ns = C.nodes(g)
        if a["from_id"] not in ns or a["to_id"] not in ns:
            return {"refused": True, "reason": "both endpoints must exist"}
        if a["kind"] in C.DEDUCTIVE_EDGES and not a.get("provenance"):
            return {"refused": True,
                    "reason": f"{a['kind']} asserts a deduction and needs its "
                              f"own provenance"}
        e = {"to": a["to_id"], "kind": a["kind"]}
        for f in ("under", "fence", "provenance", "standing", "verified_how"):
            if a.get(f):
                e[f] = a[f]
        for coll in ("claims", "formulas", "objects", "concepts", "bridges",
                     "questions"):
            if a["from_id"] in g[coll]:
                g[coll][a["from_id"]].setdefault("edges", []).append(e)
                return {"linked": f"{a['from_id']} -{a['kind']}-> {a['to_id']}"}
        return {"refused": True, "reason": "source not linkable"}
    return guarded(m, deep=True)


def t_refute(a):
    def m(g):
        ns = C.nodes(g)
        if a["id"] not in ns:
            return {"refused": True, "reason": "not found"}
        for coll in ("claims", "formulas"):
            if a["id"] in g[coll]:
                g[coll][a["id"]].update({"standing": "REFUTED",
                                         "killed_by": a["killed_by"],
                                         "why_closed": a["why"]})
        resting = t_downstream({"id": a["id"]})["would_be_affected"]
        return {"refuted": a["id"], "was_resting_on_it": resting,
                "action_required": "re-check each — a refutation that does not "
                                   "propagate is how v1 failed"}
    return guarded(m, deep=True)


def t_supersede(a):
    def m(g):
        for coll in ("claims", "formulas"):
            if a["old_id"] in g[coll]:
                g[coll][a["old_id"]].update({"standing": "SUPERSEDED",
                                             "superseded_by": a["new_id"],
                                             "killed_by": a["killed_by"],
                                             "why_closed": a.get("why", "")})
                moved = []
                for c2 in ("claims", "formulas"):
                    for k, v in g[c2].items():
                        for e in C.edges_of(v):
                            if (e.get("to") == a["old_id"]
                                    and e.get("kind") in C.SUPPORT_EDGES
                                    and v.get("standing") == "LIVE"):
                                e["to"] = a["new_id"]
                                moved.append(f"{k} -{e['kind']}->")
                for s in g["steps"]:
                    if a["old_id"] in s.get("from", []) and s.get("standing") == "LIVE":
                        s["from"] = [a["new_id"] if x == a["old_id"] else x
                                     for x in s["from"]]
                        moved.append(f"step->{s['to']}")
                return {"superseded": a["old_id"], "by": a["new_id"],
                        "retargeted": moved}
        return {"refused": True, "reason": "not found"}
    return guarded(m, deep=True)


def t_quarantine(a):
    def m(g):
        g["quarantine"].append({k: a[k] for k in
                                ("subject", "why", "question", "provenance",
                                 "candidate")
                                if k in a})
        return {"quarantined": a.get("subject", ""),
                "total": len(g["quarantine"])}
    return guarded(m, deep=False)


def t_add_literature(a):
    def m(g):
        if a["id"] in g["literature"]:
            return {"refused": True, "reason": "id already exists"}
        g["literature"][a["id"]] = {k: a[k] for k in
                                    ("about", "scope", "verdict", "summary",
                                     "found", "as_of", "queries", "provenance")
                                    if k in a}
        return {"added": a["id"]}
    return guarded(m, deep=True)


def t_add_bridge(a):
    def m(g):
        if a["id"] in g["bridges"]:
            return {"refused": True, "reason": "id already exists"}
        g["bridges"][a["id"]] = {k: a[k] for k in
                                 ("type", "domains", "what", "fence",
                                  "on_proof_path", "provenance", "edges")
                                 if k in a}
        return {"added": a["id"]}
    return guarded(m, deep=True)


def t_add_question(a):
    def m(g):
        if a["id"] in g["questions"]:
            return {"refused": True, "reason": "id already exists"}
        g["questions"][a["id"]] = {k: a[k] for k in
                                   ("asks", "settled_by", "buys", "about",
                                    "provenance", "edges")
                                   if k in a}
        return {"added": a["id"]}
    return guarded(m, deep=True)


# --------------------------------------------------------------------------
# tool table
# --------------------------------------------------------------------------

S = {"type": "object", "properties": {}}


def _brief(ns, i):
    v = ns.get(i, {})
    return {"id": i, "type": v.get("_type"), "status": v.get("status"), "standing": v.get("standing"),
            "text": " ".join(str(v.get("expr") or v.get("statement") or v.get("asks") or v.get("scope") or "").split())}


def t_chains(a):
    """The chain atlas. Without `id`: every proof chain (date, target, root
    status) and the same_statement clusters. With `id` = X.<chain>: that chain's
    steps as a tree, each with its computed status beside the chain's own tag."""
    g = C.load()
    X, S = g.get("chains", {}), g.get("chain_steps", {})
    res = C.compile_chains(g)
    st = res["steps"]
    if not a.get("id"):
        return {"chains": [{"id": k, "date": v.get("date"), "file": v.get("file"), "target": v.get("target"),
                            "roots": {r: st[r]["status"] for r in C.chain_roots(g, k)}}
                           for k, v in sorted(X.items(), key=lambda kv: kv[1].get("date", ""), reverse=True)],
                "clusters": [[{"step": s, "chain": S[s]["chain"], "label": S[s]["label"], "status": st[s]["status"]}
                              for s in comp] for comp in C.chain_clusters(g)],
                "statuses": "PROVED / CONDITIONAL / ASSUMED / UNBANKED / OPEN / BROKEN, computed against the corpus now"}
    cid = a["id"]
    if cid not in X:
        return {"error": f"no chain {cid}", "chains": sorted(X)}

    def tree(sid, seen):
        v = S[sid]
        node = {"step": sid, "label": v["label"], "status": st[sid]["status"], "chain_tag": v.get("tag"),
                "statement": v["statement"]}
        if sid in seen:
            node["see_above"] = True
            return node
        seen.add(sid)
        node["routes"] = [{"name": r["name"], "status": res["routes"].get((sid, i), {}).get("status"),
                           "children": [tree(c, seen) for c in r.get("children") or []]}
                          for i, r in enumerate(v.get("routes") or [])]
        return node
    seen = set()
    return {"chain": cid, **X[cid], "roots": [tree(r, seen) for r in C.chain_roots(g, cid)]}


def t_chain_step(a):
    """One step of one chain, as a card: its statement and tag, every route
    (proved by / partial / gap / tried), the step's costumes and closed
    attempts, its links to steps of OTHER chains (with their status), and
    everything else the corpus links to it that the step does not list."""
    g = C.load()
    S = g.get("chain_steps", {})
    sid = a["id"]
    if sid not in S:
        return {"error": f"no chain step {sid}", "did_you_mean": [k for k in S if sid.split(".")[-1] in k][:10]}
    ns = C.nodes(g)
    res = C.compile_chains(g)
    v = S[sid]
    card = {"step": sid, "chain": v["chain"], "label": v["label"], "statement": v["statement"],
            "chain_tag": v.get("tag"), "status": res["steps"][sid]["status"], "source": v.get("source"),
            "open_as": _brief(ns, v["open_as"]) if v.get("open_as") else None,
            "routes": [], "tried": [_brief(ns, x) for x in v.get("tried") or []],
            "refuted_by": [_brief(ns, x) for x in v.get("refuted_by") or []],
            "costumes": [_brief(ns, x) for x in v.get("costumes") or []],
            "links": [{"rel": l["rel"], "to": l["to"], "to_chain": S[l["to"]]["chain"],
                       "to_label": S[l["to"]]["label"], "to_status": res["steps"][l["to"]]["status"],
                       "note": l.get("note")} for l in v.get("links") or []],
            "linked_from": [{"rel": l["rel"], "from": k, "from_chain": w["chain"], "from_label": w["label"],
                             "from_status": res["steps"][k]["status"]}
                            for k, w in S.items() for l in w.get("links") or [] if l.get("to") == sid]}
    for i, r in enumerate(v.get("routes") or []):
        card["routes"].append({"name": r["name"], "status": res["routes"].get((sid, i), {}).get("status"),
                               "children": r.get("children") or [],
                               "proved_by": [_brief(ns, x) for x in r.get("discharged_by") or []],
                               "partial": [_brief(ns, x) for x in r.get("partial") or []],
                               "open_as": _brief(ns, r["open_as"]) if r.get("open_as") else None,
                               "gap": r.get("gap"), "mechanisms": r.get("mechanisms") or [], "lean": r.get("lean") or [],
                               "tried": [_brief(ns, x) for x in r.get("tried") or []]})
    rel = C.chain_step_related(g, sid)
    card["also_linked_in_the_corpus"] = {"live": [_brief(ns, x) for x in rel["live"]],
                                         "closed": [_brief(ns, x) for x in rel["closed"]]}
    return card


def obj(**props):
    req = props.pop("_required", [])
    return {"type": "object",
            "properties": {k: ({"type": v} if isinstance(v, str) else v)
                           for k, v in props.items()},
            "required": req}


ANY = {"type": "object", "additionalProperties": True}
ARR = {"type": "array", "items": {"type": "string"}}
PROV = {"type": "array", "items": ANY,
        "description": "tuples {commit, date, file} — anchor OPTIONAL and "
                       "pinned lazily via pin_anchor when the claim is actually "
                       "reasoned about. An anchor, when given, must appear "
                       "verbatim in that file AT that commit."}

TOOLS = [
    ("chains", "THE CHAIN ATLAS: every proof chain in the repository, kept as written and compiled "
     "against the corpus. No id: the chains, their targets and root statuses, and the clusters of steps "
     "that state the same thing in different chains. id = X.<chain>: that chain's step tree.",
     obj(id="string"), t_chains),
    ("chain_step", "One step of one proof chain as a card: every route to it (proved by / partial / gap / "
     "tried), its closed attempts, its costumes, its links to the parallel steps of OTHER chains, and "
     "everything else in the corpus linked to it. Use it to compare routes and choose.",
     obj(id="string", _required=["id"]), t_chain_step),
    ("ask", "THE ENTRY POINT. Free text -> a position, not a list: hits with "
     "their standing, what they rest on, what contradicts them, what is closed "
     "nearby, and whether the literature was searched.",
     obj(query="string", limit="integer", _required=["query"]), t_ask),
    ("search", "Filter the graph by type, status, standing, object, domain, "
     "regime and free text.",
     obj(query="string", type="string", status="string", standing="string",
         object="string", domain="string", regime="string", limit="integer"),
     t_search),
    ("get", "Full record for one id, with computed volatility and, if "
     "superseded, the id to cite instead.",
     obj(id="string", _required=["id"]), t_get),
    ("provenance", "Where this was STATED (attestations) and where it was "
     "DERIVED (steps). Different commits; both matter.",
     obj(id="string", _required=["id"]), t_provenance),
    ("derivation", "The chain to a formula: every step's sources, concept, "
     "commit and standing.",
     obj(id="string", _required=["id"]), t_derivation),
    ("independence", "Are the live derivation paths genuinely independent, or "
     "one argument in several costumes? Two paths are independent iff they "
     "share no intermediate formula and no concept.",
     obj(id="string", _required=["id"]), t_independence),
    ("downstream", "What breaks if this node or step falls. Run this before "
     "refuting anything.", obj(id="string", _required=["id"]), t_downstream),
    ("dossier", "EVERYTHING held about one object or mechanism: live, closed "
     "and why, the steps that touch it, its bridges, whether the literature was "
     "searched -- plus how much of the repo still mentions it that the corpus "
     "has never read. Call this BEFORE deriving anything about a subject; it is "
     "what stops the same mechanism being re-derived under a second name.",
     obj(id="string", unbanked="boolean", _required=["id"]), t_dossier),
    ("object_forms", "Every formulation of one object, flagging non-canonical "
     "forms so restatement is not counted as confirmation.",
     obj(object="string", _required=["object"]), t_object_forms),
    ("regime", "What holds at a parameter setting, and what is being used "
     "outside the regime it was proved in.",
     obj(regime="string", _required=["regime"]), t_regime),
    ("literature", "Has this subject been searched, what was the verdict, and "
     "how old is it? Indexed by subject, never by sweep number.",
     obj(subject="string"), t_literature),
    ("contradictions", "Every contradicts edge, flagging unresolved ones.",
     S, t_contradictions),
    ("negative_ledger", "Closed routes by technique. REFUTED = false, never "
     "cite. TERMINAL = true but leads nowhere.",
     obj(technique="string"), t_negative),
    ("frontier", "Open questions by volatility, unverified nodes, quarantine.",
     S, t_frontier),
    ("at_commit", "What does the corpus record from this commit?",
     obj(commit="string", _required=["commit"]), t_at_commit),
    ("coverage", "How densely is each stretch of history actually represented, "
     "and how are claims distributed across domains? Read this before treating "
     "an absence as a negative result.",
     obj(bucket="string"), t_coverage),
    ("bridges", "What connects two domains, and is the connection proved or "
     "decoration? ISOMORPHISM/SPECIALIZATION may carry deduction; ANALOGY may "
     "never, and carries a fence saying why.",
     obj(domain="string"), t_bridges),
    ("domain_map", "What does the programme say about one scientific field: its "
     "claims, its bridges, its concepts.",
     obj(domain="string", _required=["domain"]), t_domain_map),
    ("concept", "Where does one mechanism appear -- across claims, derivation "
     "steps and formulas, and across domains.",
     obj(concept="string", _required=["concept"]), t_concept),
    ("lint_ledger", "Run every invariant. Pass anchors:true to also verify "
     "pinned anchors (slow).", obj(deep="boolean", anchors="boolean"), t_lint),
    ("pin_anchor", "Pin (or verify) a provenance anchor NOW — the one grep, "
     "paid when you are actually reasoning about this claim rather than at "
     "write time.",
     obj(id="string", commit="string", anchor="string",
         _required=["id", "commit"]), lambda a: t_pin(a)),

    ("add_claim", "Add a claim (<=3 sentences, <=400 chars, one assertion). "
     "REFUSES near-duplicates: attest to the existing node instead.",
     obj(id="string", statement="string", precise="string", status="string",
         standing="string", object="string", domains=ARR, concepts=ARR,
         holds_in=ARR, provenance=PROV, evidence={"type": "array", "items": ANY},
         verified_how="string", payoff="string", states="string",
         force="boolean",
         read_depth={"type": "string", "enum": C.READ_DEPTH,
                     "description": "COMMIT = mined from the commit message "
                                    "with the anchor grep-verified in the note; "
                                    "NOTE = the note was read in context"},
         _required=["id", "statement", "status", "object", "domains",
                    "provenance", "verified_how", "read_depth"]), t_add_claim),
    ("add_formula", "Add an identity/equation/relation. holds_when is "
     "mandatory; every symbol binds to an object or a {role, range}.",
     obj(id="string", expr="string", latex="string", kind="string",
         status="string", standing="string", holds_when="string",
         holds_in=ARR, symbols=ANY, provenance=PROV,
         evidence={"type": "array", "items": ANY}, verified_how="string",
         payoff="string", canonical="boolean", area="string",
         read_depth={"type": "string", "enum": C.READ_DEPTH},
         _required=["id", "expr", "kind", "status", "holds_when", "symbols",
                    "provenance", "verified_how", "read_depth"]), t_add_formula),
    ("add_step", "A derivation hop, with its OWN provenance and standing — a "
     "step can be wrong while both endpoints are fine.",
     obj(**{"from": ARR}, to="string", via=ARR,
         introduces_hypothesis="string", provenance=PROV, standing="string",
         verified_how="string",
         _required=["from", "to", "via", "provenance"]), t_add_step),
    ("attest", "Another commit says the same thing: add a provenance tuple. "
     "The commonest write, and the one that prevents double-counting.",
     obj(id="string", commit="string", date="string", file="string",
         anchor="string",
         _required=["id", "commit", "file", "anchor"]), t_attest),
    ("register", "Register a domain, regime, object or concept.",
     obj(kind="string", id="string", record=ANY,
         _required=["kind", "id", "record"]), t_register),
    ("update", "Patch fields on any node; reverted if lint would fail.",
     obj(id="string", patch=ANY, _required=["id", "patch"]), t_update),
    ("add_link", "Link two nodes. Deductive edges require their own provenance; "
     "support edges onto non-citable nodes are refused.",
     obj(from_id="string", to_id="string",
         kind={"type": "string", "enum": sorted(C.ALL_EDGES)},
         under="string", fence="string", provenance=PROV, standing="string",
         verified_how="string",
         _required=["from_id", "to_id", "kind"]), t_add_link),
    ("refute", "Mark false and report everything resting on it.",
     obj(id="string", why="string", killed_by="string",
         _required=["id", "why", "killed_by"]), t_refute),
    ("supersede", "Record that new replaces old, retargeting live support "
     "edges and steps automatically.",
     obj(old_id="string", new_id="string", killed_by="string", why="string",
         _required=["old_id", "new_id", "killed_by"]), t_supersede),
    ("quarantine", "Could not be adjudicated. Name the question that would "
     "settle it. When in doubt, this.",
     obj(subject="string", why="string", question="string", candidate=ANY,
         provenance=PROV, _required=["subject", "why", "question"]),
     t_quarantine),
    ("add_literature", "Bank a literature review by SUBJECT. as_of required — "
     "a negative is perishable.",
     obj(id="string", about=ARR, scope="string", verdict="string",
         summary="string", found="string", as_of="string", queries=ARR,
         provenance=PROV,
         _required=["id", "about", "scope", "verdict", "as_of", "provenance"]),
     t_add_literature),
    ("add_bridge", "A typed cross-domain link. ANALOGY needs a fence and may "
     "never sit on a proof path.",
     obj(id="string", type="string", domains=ARR, what="string", fence="string",
         on_proof_path="boolean", provenance=PROV,
         _required=["id", "type", "domains", "provenance"]), t_add_bridge),
    ("add_question", "An open obligation: what it asks, what would settle it, "
     "what it buys.",
     obj(id="string", asks="string", settled_by="string", buys="string",
         about=ARR, provenance=PROV, _required=["id", "asks"]), t_add_question),
]

HANDLERS = {n: f for n, _, _, f in TOOLS}


def handle(req):
    method, rid = req.get("method"), req.get("id")
    if method == "initialize":
        return {"protocolVersion": PROTOCOL, "capabilities": {"tools": {}},
                "serverInfo": {"name": "proxigap-corpus", "version": "2.0.0"}}
    if method == "tools/list":
        return {"tools": [{"name": n, "description": d, "inputSchema": s}
                          for n, d, s, _ in TOOLS]}
    if method == "tools/call":
        p = req.get("params", {})
        fn = HANDLERS.get(p.get("name"))
        if not fn:
            return {"error": {"code": -32601, "message": "unknown tool"}}
        try:
            out = fn(p.get("arguments") or {})
        except Exception as exc:                       # noqa: BLE001
            out = {"error": f"{type(exc).__name__}: {exc}"}
        return {"content": [{"type": "text",
                             "text": json.dumps(out, indent=1,
                                                ensure_ascii=False)}]}
    return {}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        if req.get("method", "").startswith("notifications/"):
            continue
        resp = {"jsonrpc": "2.0", "id": req.get("id"), "result": handle(req)}
        if "error" in resp["result"]:
            resp["error"] = resp["result"].pop("error")
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
