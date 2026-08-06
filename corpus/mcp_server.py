#!/usr/bin/env python3
"""Proxigap corpus MCP server — the claim/link graph as tools, not as prose.

Rationale: an LLM re-deriving "what supersedes what" from 749 notes will drift and
contradict itself between sessions. This server makes the graph the single source of
truth: reads are queries, writes are validated at write time, and the five views in
corpus/views/ are regenerated from it. No model ever hand-edits a link.

Transport: JSON-RPC 2.0 over stdio (MCP). Stdlib only, matching linter/stark_lint.py.

Register in .mcp.json:

    {"mcpServers": {"proxigap-corpus": {
        "command": "python3",
        "args": ["corpus/mcp_server.py"]}}}

Quick check without a client:

    echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 corpus/mcp_server.py
"""

import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402  - the generator is also the validator

PROTOCOL = "2024-11-05"

# Edge kinds that carry logical weight. An `analogy` edge is deliberately absent:
# admitting one into a proof tree is the corpus's recurring failure mode, so the
# server refuses it structurally rather than relying on a reviewer noticing.
PROOF_KINDS = {"identity", "definition", "equivalence", "implies", "bounds", "needs"}
ALL_KINDS = PROOF_KINDS | {"analogy", "measures"}


def load():
    with open(build.LEDGER) as fh:
        return json.load(fh)


def save(data):
    with open(build.LEDGER, "w") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def regenerate(data):
    # The server holds `build` resident in sys.modules for the life of the
    # process, so a source edit landing after startup is invisible here and the
    # views get written by whatever generator was current when the server
    # booted. Curator sweeps 6, 7 and 8 each saw ATLAS lose its typed-link
    # column to this; deleting the stale .pyc does not help, because that only
    # affects the NEXT import and cannot evict a resident module. Reload before
    # generating so the views always come from the source on disk.
    importlib.reload(build)
    os.makedirs(build.VIEWS, exist_ok=True)
    for name, fn in (("SPINE", build.build_spine), ("ATLAS", build.build_atlas),
                     ("CLUSTERS", build.build_clusters),
                     ("NEGATIVE", build.build_negative),
                     ("FRONTIER", build.build_frontier)):
        with open(os.path.join(build.VIEWS, f"{name}.md"), "w") as fh:
            fh.write(fn(data))


def resolve_head(claims, cid):
    """Follow supersession forward: the id you asked for -> the id you should cite."""
    succ = {}
    for c in claims.values():
        for old in c.get("supersedes", []):
            succ[old] = c["id"]
        seen, cur = set(), cid
    seen, cur = set(), cid
    while cur in succ and cur not in seen:
        seen.add(cur)
        cur = succ[cur]
    return cur


# ------------------------------------------------------------------ tools

def t_search(args):
    data = load()
    claims = data["claims"]
    q = (args.get("query") or "").lower()
    out = []
    for c in claims.values():
        if args.get("status") and c["status"] != args["status"]:
            continue
        if args.get("object") and c.get("object") != args["object"]:
            continue
        if args.get("track") and c.get("track") != args["track"]:
            continue
        if args.get("terminal") is not None and bool(c.get("terminal")) != args["terminal"]:
            continue
        blob = " ".join(str(v) for v in c.values()).lower()
        if q and q not in blob:
            continue
        out.append({k: c.get(k) for k in
                    ("id", "statement", "status", "object", "form_kind",
                     "home", "terminal", "volatility")})
    return {"count": len(out), "claims": out}


def t_get(args):
    data = load()
    cid = args["id"]
    c = data["claims"].get(cid)
    if not c:
        return {"error": f"no such claim: {cid}"}
    head = resolve_head(data["claims"], cid)
    result = dict(c)
    if head != cid:
        result["_superseded_by"] = head
        result["_warning"] = (
            f"{cid} has been superseded. Cite {head} instead.")
    return result


def t_resolve(args):
    """The anti-drift primitive: given any id, return the one to cite today."""
    data = load()
    cid = args["id"]
    head = resolve_head(data["claims"], cid)
    return {"asked": cid, "cite": head, "changed": head != cid,
            "statement": data["claims"].get(head, {}).get("statement")}


def t_add_claim(args):
    data = load()
    cid = args["id"]
    if cid in data["claims"]:
        return {"error": f"{cid} already exists; use update_claim"}
    if args["status"] not in build.STATUS:
        return {"error": f"bad status {args['status']}; one of {sorted(build.STATUS)}"}
    data["claims"][cid] = {k: v for k, v in args.items() if v is not None}
    data["claims"][cid].setdefault("edges", [])
    problems = build.lint(data)
    new = [p for p in problems if p.startswith(cid)]
    if new:
        return {"error": "rejected, would violate invariants", "problems": new}
    save(data)
    regenerate(data)
    return {"ok": True, "id": cid, "lint_problems": len(problems)}


def t_add_link(args):
    """Add an edge. Refuses analogy edges without a fence — structurally, not by review."""
    data = load()
    src, dst, kind = args["from_id"], args["to_id"], args["kind"]
    claims = data["claims"]
    if src not in claims:
        return {"error": f"unknown source {src}"}
    if dst not in claims:
        return {"error": f"unknown target {dst}"}
    if kind not in ALL_KINDS:
        return {"error": f"unknown kind {kind}; one of {sorted(ALL_KINDS)}"}
    if kind == "analogy" and not (claims[src].get("fence") or args.get("fence")):
        return {"error": "an analogy edge requires a fence "
                         "(NO-BRIDGE / RHYME / ANALOGY / PUN-GUARD). "
                         "Analogies may not appear in a proof tree."}
    if kind in PROOF_KINDS and claims[dst]["status"] == "REFUTED":
        return {"error": f"{dst} is REFUTED; it may not support {src}. "
                         f"It survives only in the negative ledger."}
    head = resolve_head(claims, dst)
    if head != dst:
        return {"error": f"{dst} is superseded by {head}; link to {head} instead."}

    edge = {"to": dst, "kind": kind}
    if args.get("under"):
        edge["under"] = args["under"]
    claims[src].setdefault("edges", []).append(edge)
    if args.get("fence"):
        claims[src]["fence"] = args["fence"]
    save(data)
    regenerate(data)
    return {"ok": True, "edge": edge, "from": src}


def t_update_claim(args):
    """Patch fields on an existing claim. Rejected if the result fails lint."""
    data = load()
    cid = args.pop("id")
    claims = data["claims"]
    if cid not in claims:
        return {"error": f"unknown claim {cid}"}
    before = dict(claims[cid])
    claims[cid].update({k: v for k, v in args.items() if v is not None})
    problems = [p for p in build.lint(data) if p.startswith(cid)]
    if problems:
        claims[cid] = before
        return {"error": "rejected, would violate invariants", "problems": problems}
    save(data)
    regenerate(data)
    return {"ok": True, "id": cid, "changed": sorted(args)}


def t_remove_link(args):
    """Drop an edge — needed after a refutation orphans the claims that rested on it."""
    data = load()
    src, dst = args["from_id"], args["to_id"]
    claims = data["claims"]
    if src not in claims:
        return {"error": f"unknown source {src}"}
    before = claims[src].get("edges", [])
    kept = [e for e in before
            if not (e["to"] == dst
                    and (not args.get("kind") or e["kind"] == args["kind"]))]
    if len(kept) == len(before):
        return {"error": f"no edge {src} -> {dst} to remove"}
    claims[src]["edges"] = kept
    save(data)
    regenerate(data)
    return {"ok": True, "removed": len(before) - len(kept), "from": src, "to": dst}


SUPPORT_KINDS = {"implies", "bounds", "needs", "identity", "definition",
                 "equivalence"}


def _retarget(claims, old_id, new_id):
    """Move every support edge pointing at old_id onto new_id.

    Called automatically by supersede(). Without this, replacing a claim leaves
    its dependents silently pointing at a tombstone — which is the propagation
    failure the whole ledger exists to prevent, so it is the default rather than
    an option. The superseding claim keeps its own edge back to its predecessor:
    that edge is how the replacement is recorded.
    """
    moved = []
    for c in claims.values():
        if c["id"] == new_id:
            continue
        for e in c.get("edges", []):
            if e["to"] == old_id and e.get("kind") in SUPPORT_KINDS:
                e["to"] = new_id
                moved.append(f"{c['id']} --{e['kind']}--> {new_id}")
    return moved


def t_retarget(args):
    """Repair edges left pointing at a superseded claim."""
    data = load()
    claims = data["claims"]
    old_id = args["old_id"]
    if old_id not in claims:
        return {"error": f"unknown claim {old_id}"}
    new_id = args.get("new_id") or resolve_head(claims, old_id)
    if new_id == old_id:
        return {"error": f"{old_id} is not superseded and no new_id was given"}
    moved = _retarget(claims, old_id, new_id)
    save(data)
    regenerate(data)
    return {"ok": True, "from": old_id, "to": new_id,
            "edges_moved": len(moved), "detail": moved}


def t_supersede(args):
    """Record that new_id replaces old_id. This is how 'keep the latest' stays mechanical."""
    data = load()
    new_id, old_id = args["new_id"], args["old_id"]
    claims = data["claims"]
    if new_id not in claims or old_id not in claims:
        return {"error": "both claims must exist"}
    claims[new_id].setdefault("supersedes", [])
    if old_id not in claims[new_id]["supersedes"]:
        claims[new_id]["supersedes"].append(old_id)
    claims[old_id]["volatility"] = claims[old_id].get("volatility", 0) + 1
    claims[new_id]["volatility"] = claims[new_id].get("volatility", 0) + 1
    claims[old_id]["spine"] = False
    moved = _retarget(claims, old_id, new_id)
    save(data)
    regenerate(data)
    return {"ok": True, "cite_now": new_id, "tombstoned": old_id,
            "volatility": claims[new_id]["volatility"],
            "edges_retargeted": len(moved), "detail": moved}


def t_refute(args):
    """Mark a claim false. It leaves the atlas and the spine; it stays in the negative ledger."""
    data = load()
    cid = args["id"]
    claims = data["claims"]
    if cid not in claims:
        return {"error": f"unknown claim {cid}"}
    claims[cid]["status"] = "REFUTED"
    claims[cid]["spine"] = False
    claims[cid]["why_closed"] = args["why"]
    if args.get("technique"):
        claims[cid]["technique"] = args["technique"]
    claims[cid]["volatility"] = claims[cid].get("volatility", 0) + 1

    dependents = [c["id"] for c in claims.values()
                  for e in c.get("edges", [])
                  if e["to"] == cid and e["kind"] in PROOF_KINDS]
    save(data)
    regenerate(data)
    return {"ok": True, "id": cid,
            "now_broken": dependents,
            "note": "These claims cited the refuted one as support and must be "
                    "revisited." if dependents else "Nothing depended on it."}


def t_lint(args):
    data = load()
    problems = build.lint(data)
    return {"problems": problems, "count": len(problems),
            "claims": len(data["claims"])}


def t_frontier(args):
    data = load()
    live, _ = build.heads(data["claims"])
    rows = [c for c in live.values() if c["status"] in ("OPEN", "EMP")]
    rows.sort(key=lambda c: (-(c.get("volatility") or 0), c.get("rank", 99)))
    return {"count": len(rows), "claims": [
        {k: c.get(k) for k in ("id", "statement", "status", "scale",
                               "volatility", "null", "home")} for c in rows]}


def t_negative(args):
    """Has this technique already been tried? The lookup the next literature search needs."""
    data = load()
    q = (args.get("technique") or "").lower()
    rows = []
    for c in data["claims"].values():
        if c["status"] != "REFUTED" and not c.get("terminal"):
            continue
        key = (c.get("technique") or "") + " " + c["statement"]
        if q and q not in key.lower():
            continue
        rows.append({"id": c["id"], "technique": c.get("technique"),
                     "verdict": "REFUTED" if c["status"] == "REFUTED" else "TERMINAL",
                     "why_closed": c.get("why_closed"), "home": c.get("home")})
    return {"count": len(rows), "entries": rows}


def t_object(args):
    data = load()
    obj = args["object"]
    live, _ = build.heads(data["claims"])
    forms = [{"form": c.get("form"), "form_kind": c.get("form_kind"),
              "id": c["id"], "statement": c["statement"], "status": c["status"],
              "terminal": bool(c.get("terminal"))}
             for c in live.values()
             if c.get("object") == obj and c["status"] != "REFUTED"]
    lenses = [f for f in forms if f["form_kind"] == "LENS"]
    return {"object": obj, "meta": data.get("objects", {}).get(obj, {}),
            "forms": forms,
            "independence_warning": (
                f"{len(lenses)} of these are LENSES on the same content — counting "
                f"them as independent support is double-counting."
                if len(lenses) > 1 else None)}


TOOLS = [
    ("search_claims", "Search the claim ledger by free text and/or status, object, "
     "track, terminal flag.", {
         "type": "object", "properties": {
             "query": {"type": "string"}, "status": {"type": "string"},
             "object": {"type": "string"}, "track": {"type": "string"},
             "terminal": {"type": "boolean"}}}, t_search),
    ("get_claim", "Full record for one claim id, with a supersession warning if it is stale.",
     {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}, t_get),
    ("resolve_claim", "Given any claim id (possibly superseded), return the id to cite "
     "today. Use this instead of re-reading notes to work out what is current.",
     {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}, t_resolve),
    ("add_claim", "Add a claim. Rejected if it would violate a ledger invariant.", {
        "type": "object", "properties": {
            "id": {"type": "string"}, "statement": {"type": "string"},
            "status": {"type": "string"}, "object": {"type": "string"},
            "form": {"type": "string"}, "form_kind": {"type": "string"},
            "home": {"type": "string"}, "track": {"type": "string"},
            "cluster": {"type": "string"}, "scale": {"type": "string"},
            "null": {"type": "string"}, "terminal": {"type": "boolean"},
            "technique": {"type": "string"}, "payoff": {"type": "string"},
            "home_anchor": {"type": "string",
                            "description": "verbatim substring that must appear "
                                           "in the home file"},
            "why_closed": {"type": "string"}, "note": {"type": "string"},
            "code": {"type": "array", "items": {"type": "string"}},
            "spine": {"type": "boolean"}, "rank": {"type": "integer"},
            "volatility": {"type": "integer"}, "emp_flag": {"type": "boolean"},
            "fence": {"type": "string"},
            "used_by": {"type": "array", "items": {"type": "string"}}},
        "required": ["id", "statement", "status", "home"]}, t_add_claim),
    ("add_link", "Link two claims. Refuses analogy edges without a fence, edges onto "
     "refuted claims, and edges onto superseded ids.", {
         "type": "object", "properties": {
             "from_id": {"type": "string"}, "to_id": {"type": "string"},
             "kind": {"type": "string",
                      "enum": sorted(ALL_KINDS)},
             "under": {"type": "string",
                       "description": "hypothesis, for a conditional implication"},
             "fence": {"type": "string"}},
         "required": ["from_id", "to_id", "kind"]}, t_add_link),
    ("update_claim", "Patch fields on an existing claim; rejected if lint would fail.", {
        "type": "object", "properties": {
            "id": {"type": "string"}, "statement": {"type": "string"},
            "status": {"type": "string"}, "home": {"type": "string"},
            "home_anchor": {"type": "string",
                            "description": "verbatim substring that must appear in "
                                           "the home file — guards against a row "
                                           "sourced to the wrong note"},
            "why_closed": {"type": "string"}, "scale": {"type": "string"},
            "null": {"type": "string"}, "technique": {"type": "string"},
            "payoff": {"type": "string"}, "note": {"type": "string"},
            "volatility": {"type": "integer"},
            # The handler patches whatever it is given and reverts if lint fails, so the
            # settable set is a schema question only.  These were add_claim-only, which
            # forced wrong-shaped repairs twice (a row filed DERIV because emp_flag could
            # not be set after the fact; earlier, `code`).  Kept in step with add_claim:
            "object": {"type": "string"}, "form": {"type": "string"},
            "form_kind": {"type": "string"}, "track": {"type": "string"},
            "cluster": {"type": "string"}, "terminal": {"type": "boolean"},
            "code": {"type": "array", "items": {"type": "string"}},
            "spine": {"type": "boolean"}, "rank": {"type": "integer"},
            "emp_flag": {"type": "boolean"}, "fence": {"type": "string"},
            "used_by": {"type": "array", "items": {"type": "string"}}},
        "required": ["id"]}, t_update_claim),
    ("remove_link", "Drop an edge. Needed after a refutation orphans its dependents.", {
        "type": "object", "properties": {
            "from_id": {"type": "string"}, "to_id": {"type": "string"},
            "kind": {"type": "string"}},
        "required": ["from_id", "to_id"]}, t_remove_link),
    ("retarget", "Move support edges pointing at a superseded claim onto its "
     "successor. supersede does this automatically; use this to repair edges "
     "stranded before that was the default.", {
         "type": "object", "properties": {
             "old_id": {"type": "string"}, "new_id": {"type": "string"}},
         "required": ["old_id"]}, t_retarget),
    ("supersede", "Record that new_id replaces old_id, bumping both volatilities "
     "and retargeting every support edge from old to new.", {
        "type": "object", "properties": {
            "new_id": {"type": "string"}, "old_id": {"type": "string"}},
        "required": ["new_id", "old_id"]}, t_supersede),
    ("refute", "Mark a claim false and report everything that was resting on it.", {
        "type": "object", "properties": {
            "id": {"type": "string"}, "why": {"type": "string"},
            "technique": {"type": "string"}},
        "required": ["id", "why"]}, t_refute),
    ("lint_ledger", "Run all ledger invariants and return violations.",
     {"type": "object", "properties": {}}, t_lint),
    ("frontier", "Open obligations and EMP flags, ordered by volatility then rank.",
     {"type": "object", "properties": {}}, t_frontier),
    ("negative_ledger", "Has this technique been tried? Searches closed routes by "
     "technique name, distinguishing REFUTED (false) from TERMINAL (true, dead end).",
     {"type": "object", "properties": {"technique": {"type": "string"}}}, t_negative),
    ("object_forms", "All formulations of one object, flagging how many are mere "
     "LENSES on the same content.",
     {"type": "object", "properties": {"object": {"type": "string"}},
      "required": ["object"]}, t_object),
]

HANDLERS = {name: fn for name, _, _, fn in TOOLS}


def handle(req):
    method, rid = req.get("method"), req.get("id")

    if method == "initialize":
        return {"protocolVersion": PROTOCOL,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "proxigap-corpus", "version": "0.1.0"}}
    if method == "tools/list":
        return {"tools": [{"name": n, "description": d, "inputSchema": s}
                          for n, d, s, _ in TOOLS]}
    if method == "tools/call":
        params = req.get("params", {})
        fn = HANDLERS.get(params.get("name"))
        if not fn:
            return {"isError": True, "content": [
                {"type": "text", "text": f"unknown tool {params.get('name')}"}]}
        args = params.get("arguments") or {}
        # Reject unknown argument keys rather than ignoring them. A dropped
        # `query` turns a search into "return everything", which looks like a
        # working call returning identical results for every input — reported
        # from the other lane, and exactly the kind of silent failure this
        # ledger exists to make loud.
        schema = next((s for n, _, s, _ in TOOLS if n == params.get("name")), {})
        known = set(schema.get("properties", {}))
        unknown = set(args) - known
        if unknown:
            return {"isError": True, "content": [{"type": "text", "text": json.dumps({
                "error": f"unknown argument(s): {sorted(unknown)}",
                "valid_arguments": sorted(known)}, indent=2)}]}
        try:
            result = fn(args)
        except Exception as exc:  # surface, never crash the server
            return {"isError": True,
                    "content": [{"type": "text", "text": f"{type(exc).__name__}: {exc}"}]}
        return {"content": [{"type": "text",
                             "text": json.dumps(result, indent=2, ensure_ascii=False)}],
                "isError": bool(isinstance(result, dict) and result.get("error"))}
    return None


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        result = handle(req)
        if req.get("id") is None:   # notification
            continue
        resp = {"jsonrpc": "2.0", "id": req["id"]}
        if result is None:
            resp["error"] = {"code": -32601,
                             "message": f"method not found: {req.get('method')}"}
        else:
            resp["result"] = result
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
