"""corpuslib — schema, store and invariants for the Proxigap corpus.

The schema is defined here, in code, and corpus/SCHEMA.md is GENERATED from it
(`python3 corpus/build.py --schema`).  There is therefore one definition of
well-formed rather than a document and a linter that drift apart.

See corpus/PLAN.md for the rationale behind every rule below.
"""

import json
import os
import re
import subprocess
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAPH = os.path.join(ROOT, "corpus", "graph")

# --------------------------------------------------------------------------
# enums
# --------------------------------------------------------------------------

STATUS = ["DEFINITION", "THM", "PROVED", "MEASURED", "DERIV", "CONJ", "OPEN"]
STANDING = ["LIVE", "SUPERSEDED", "REFUTED", "TERMINAL", "UNVERIFIED"]

# standings that may never be cited as support (PLAN Part IV inv. 5, 15)
NOT_CITABLE = {"SUPERSEDED", "REFUTED", "TERMINAL", "UNVERIFIED"}

FORMULA_KIND = ["DEFINITION", "IDENTITY", "EQUATION", "INEQUALITY",
                "RECURRENCE", "ASYMPTOTIC", "GENERATING-FUNCTION"]

DEFINITION_QUALITY = ["FORMAL", "WORKING", "INFERRED"]

BRIDGE_TYPE = ["ISOMORPHISM", "SPECIALIZATION", "SHARED-MECHANISM", "ANALOGY"]
BRIDGE_DEDUCTIVE = {"ISOMORPHISM", "SPECIALIZATION"}

LIT_VERDICT = ["FOUND", "NOT-FOUND", "PARTIAL", "MIXED"]

# edges that assert a deduction: these carry their own provenance + standing
DEDUCTIVE_EDGES = {"derives-from", "implies", "bounds", "equivalent-to",
                   "contradicts", "specializes", "generalizes",
                   "substitutes-into", "limit-of", "refines", "supersedes"}
# edges that are filing, not reasoning
ORGANISATIONAL_EDGES = {"about", "lives-in", "states", "uses", "kin"}
ALL_EDGES = DEDUCTIVE_EDGES | ORGANISATIONAL_EDGES

# support edges: an edge of this kind onto a non-citable node is an error
SUPPORT_EDGES = {"derives-from", "implies", "bounds", "equivalent-to",
                 "substitutes-into", "specializes", "refines", "states"}

STATEMENT_MAX_CHARS = 400
STATEMENT_MAX_SENTENCES = 3
DUPLICATE_THRESHOLD = 0.72          # Jaccard over normalised tokens

# how carefully the source was read (PLAN Gate 0).  COMMIT = mined from the
# commit message with the anchor grep-verified in the note; NOTE = the note was
# read in context.  Recorded so a claim never read in context is never mistaken
# for one that was.
READ_DEPTH = ["COMMIT", "NOTE"]

# Budgets exist for one reason (PLAN Part V.1): a registry must be small enough
# to RELOAD IN FULL at the start of every batch, because that reload is what
# stops a fresh context inventing a second name for something already banked.
# That constraint binds on the single-file registries -- domains, regimes,
# objects, concepts -- and not on `formulas`, which is sharded by area and is
# never reloaded whole; a formula is found through its object's dossier or
# through `identities_for`, not by reading the shard.
#
# Raised at gap-backfill batch 28, deliberately and with the reasoning here
# rather than in a commit message: the O and S lanes are formula-dense by
# nature (the programme's own meta-law is "identities survive, mechanisms die")
# and the mathematics is the deliverable this corpus is being built for.
# `concepts` is raised more cautiously: it IS reloaded in full, so a raise is
# preceded by a consolidation pass rather than granted.
#
# 130 -> 160 at gap-backfill batch 39, WITH that pass run and recorded in
# LOG.md: pairwise token overlap across all 133 entries found no pair above
# 0.27 (the two nearest -- the radical law against vanishing sums, and the
# condensate against the REM -- are genuinely distinct mechanisms), and the
# eight zero-use entries were attached rather than merged. Nothing to
# consolidate, so the raise is earned rather than assumed.
BUDGETS = {"domains": 12, "regimes": 15, "objects": 80,
           "concepts": 175, "formulas": 1300}
# 560 -> 1300 at gap backfill 6 (2026-10-20), deliberately. The October notes
# (the radix-2 framework, places, Kummer, fold clock) are identity-dense: about
# 470 formulas over 977 commits, after several hundred restatements were banked
# as ATTESTATIONS rather than nodes (places 103-135 added no node at all). The
# budget's purpose -- forcing consolidation of two names for one mechanism --
# was served at merge time by the near-duplicate refusal, the id-collision
# refusal and the cross-lane kin pass, not by a cap; formulas are sharded by
# area and never reloaded whole, so the reload argument does not bind here.
# Raised again when the gap backfill closed (522 of 520 used): the same
# reasoning applies to the chain lane, whose architecture -- the slack law,
# the step theorem, the staircase, the transport isometry -- was entirely
# unbanked and is not consolidatable into the engine lane it assembles.
# Originally raised in gap-backfill batch 43, deliberately and for one reason: the external
# literature lane is a SECOND population of closed forms.  A budget exists to
# force consolidation of the programme's own formulas -- two names for one
# mechanism is this corpus's signature failure -- but a published ceiling
# ([CS25] Cor 1, [DG25] eq. 3, [ABF26] Table 9) is not a duplicate of the
# programme's own deficit; it is the thing that deficit will be READ AGAINST,
# and consolidating the two would destroy exactly the comparison the paper
# needs.  Concepts went up for the same reason: the literature names mechanisms
# (list decoding, the transform layer, local properties) that the programme's
# own vocabulary had no word for.

# required-at-write-time core (PLAN Part IIIc section 7)
REQUIRED = {
    # `object` is NOT required: a claim may anchor to an OBJECT or to a
    # CONCEPT.  Requiring an object forced method-level claims ("a claim about a
    # digit must be proved digitally") to invent a signature-less container
    # object, which is a junk drawer with a lint-shaped lock on it -- v1 had
    # exactly that node and it accumulated 46 claims.  `anchor` (below) enforces
    # that one of the two is present.
    "claim":   ["statement", "status", "standing", "domains",
                "provenance", "verified_how", "read_depth"],
    "formula": ["expr", "kind", "status", "standing", "holds_when", "symbols",
                "provenance", "verified_how", "read_depth"],
    "step":    ["from", "to", "via", "provenance", "standing"],
    "object":  ["signature", "defined_at", "definition_quality"],
    "domain":  ["name"],
    "regime":  ["name", "params"],
    "concept": ["name"],
    "bridge":  ["type", "domains", "provenance"],
    "question": ["asks"],
    "topic": ["name", "gloss"],
    "chain": ["title", "file", "date", "target", "source"],
    "chain_step": ["chain", "label", "statement", "kind", "source"],
    "literature": ["about", "scope", "verdict", "as_of", "provenance"],
}

# --------------------------------------------------------------------------
# store
# --------------------------------------------------------------------------

SINGLE = ["domains", "regimes", "objects", "concepts", "steps", "bridges",
          "questions", "literature", "quarantine", "topics", "chains",
          "chain_steps"]
SHARDED = ["formulas", "claims"]


def _read(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False, sort_keys=True)
        fh.write("\n")


def load():
    """Load the whole graph.  Sharded collections are merged into one dict,
    each record remembering its shard so save() can put it back."""
    g = {}
    for name in SINGLE:
        default = [] if name in ("steps", "quarantine") else {}
        g[name] = _read(os.path.join(GRAPH, name + ".json"), default)
    for name in SHARDED:
        merged = {}
        d = os.path.join(GRAPH, name)
        if os.path.isdir(d):
            for fn in sorted(os.listdir(d)):
                if not fn.endswith(".json"):
                    continue
                shard = fn[:-5]
                for k, v in _read(os.path.join(d, fn), {}).items():
                    v["_shard"] = shard
                    merged[k] = v
        g[name] = merged
    return g


def save(g):
    for name in SINGLE:
        _write(os.path.join(GRAPH, name + ".json"), g[name])
    for name in SHARDED:
        shards = defaultdict(dict)
        for k, v in g[name].items():
            v = dict(v)
            shard = v.pop("_shard", None) or default_shard(name, v)
            shards[shard][k] = v
        d = os.path.join(GRAPH, name)
        os.makedirs(d, exist_ok=True)
        for fn in os.listdir(d):
            if fn.endswith(".json") and fn[:-5] not in shards:
                os.remove(os.path.join(d, fn))
        for shard, recs in shards.items():
            _write(os.path.join(d, shard + ".json"), recs)


def default_shard(name, rec):
    if name == "claims":
        doms = rec.get("domains") or ["misc"]
        return doms[0].split(".", 1)[-1]
    return (rec.get("area") or "core")


def nodes(g):
    """id -> record, across every node collection, with a `_type` stamped on."""
    out = {}
    for coll, typ in (("claims", "claim"), ("formulas", "formula"),
                      ("objects", "object"), ("concepts", "concept"),
                      ("domains", "domain"), ("regimes", "regime"),
                      ("bridges", "bridge"), ("questions", "question"),
                      ("literature", "literature"), ("topics", "topic"),
                      ("chains", "chain"), ("chain_steps", "chain_step")):
        for k, v in g.get(coll, {}).items():
            r = dict(v)
            r["_type"] = typ
            r["id"] = k
            out[k] = r
    return out


# --------------------------------------------------------------------------
# git-backed provenance verification
# --------------------------------------------------------------------------

_blob_cache = {}


def blob(commit, path):
    key = (commit, path)
    if key not in _blob_cache:
        try:
            _blob_cache[key] = subprocess.run(
                ["git", "show", f"{commit}:{path}"], cwd=ROOT,
                capture_output=True, check=True).stdout.decode("utf-8", "replace")
        except subprocess.CalledProcessError:
            _blob_cache[key] = None
    return _blob_cache[key]


# --------------------------------------------------------------------------
# Gate 0, enforced: the corpus may not be its own source
# --------------------------------------------------------------------------
# Written in P3 after the repair sweep found thirteen nodes provenanced to
# `corpus/views/ATLAS.md`, a file whose own second line reads "Generated by
# corpus/build.py.  Do not edit."  Those nodes cite the PREVIOUS corpus's
# rendering of the previous corpus's graph -- so the chain to an external
# source is not weak, it is absent, and the graph they were mined from is the
# one this rebuild exists because it failed.  A commit message is a bad source;
# a generated view of a superseded graph is not a source at all.
#
# The rule is the whole `corpus/` subtree, not just `views/`, and deliberately:
# the store, the plan, the log and the views are all this system talking to
# itself.  A genuine exception -- a hand-written document that happens to live
# under corpus/ -- should be moved out of the tree rather than exempted here,
# because an exemption list is how this defect comes back.
SELF_CITE_PREFIXES = ("corpus/",)


def is_self_citation(path):
    """True if `path` is inside the corpus's own tree, hence not a source."""
    return bool(path) and path.replace("\\", "/").startswith(SELF_CITE_PREFIXES)


def check_provenance(tuples, where, problems, anchors=False):
    """A provenance tuple must name a real commit and a file present at that
    commit.  The `anchor` -- a verbatim substring of that blob -- is OPTIONAL and
    resolved lazily: pinning it costs a grep, and that grep is only worth paying
    when we actually reason about the claim (`pin_anchor`, or
    `build.py --anchors`).  Commit+file is already immutable and verifiable;
    the anchor is extra precision, bought when needed.  PLAN Part II.1."""
    if not tuples:
        problems.append(f"{where}: no provenance")
        return
    for t in tuples:
        c, f, a = t.get("commit"), t.get("file"), t.get("anchor")
        if not (c and f):
            problems.append(f"{where}: provenance needs at least commit and file")
            continue
        if is_self_citation(f):
            problems.append(f"{where}: provenance cites {f} — the corpus may "
                            f"not be its own source (Gate 0). Find the primary "
                            f"note, Lean module or experiment it was derived "
                            f"from and cite that.")
        text = blob(c, f)
        if text is None:
            problems.append(f"{where}: {f} does not exist at {c}")
        elif a and anchors and a not in text:
            problems.append(f"{where}: anchor not found in {c}:{f} — {a[:60]!r}")


def pin(tup):
    """Resolve one provenance tuple's anchor now.  Returns (ok, detail)."""
    text = blob(tup.get("commit"), tup.get("file"))
    if text is None:
        return False, f"{tup.get('file')} absent at {tup.get('commit')}"
    a = tup.get("anchor")
    if not a:
        return False, "no anchor recorded yet"
    return (a in text), ("anchor verified" if a in text else "ANCHOR NOT FOUND")


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def n_sentences(s):
    return len([p for p in re.split(r"[.!?](?:\s|$)", s.strip()) if p.strip()])


_word = re.compile(r"[a-z0-9_]+")


def tokens(s):
    return {w for w in _word.findall(s.lower()) if len(w) > 2}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def near_duplicates(statement, claims, threshold=DUPLICATE_THRESHOLD):
    t = tokens(statement)
    hits = []
    for k, v in claims.items():
        j = jaccard(t, tokens(v.get("statement", "")))
        if j >= threshold:
            hits.append((round(j, 3), k, v.get("statement", "")))
    return sorted(hits, reverse=True)


def edges_of(rec):
    return rec.get("edges", []) or []


def chain_head(g, node_id, seen=None):
    """Follow `supersedes` forward to the id that should be cited today."""
    seen = seen or set()
    ns = nodes(g)
    cur = node_id
    while True:
        if cur in seen:
            return cur
        seen.add(cur)
        rec = ns.get(cur)
        if not rec or rec.get("standing") != "SUPERSEDED":
            return cur
        nxt = rec.get("superseded_by")
        if not nxt or nxt not in ns:
            return cur
        cur = nxt


def volatility(g, node_id):
    """Computed, never stored: how many times this has moved (PLAN IIIc.5)."""
    ns = nodes(g)
    depth, cur, seen = 0, node_id, set()
    changed = True
    while changed:
        changed = False
        for k, v in ns.items():
            if v.get("superseded_by") == cur and k not in seen:
                seen.add(k)
                depth += 1
                cur = k
                changed = True
                break
    return depth


def derivation_paths(g, target, _seen=None):
    """Every path of derivation steps reaching `target`, newest hop last."""
    _seen = _seen or set()
    if target in _seen:
        return []
    _seen = _seen | {target}
    incoming = [s for s in g["steps"] if s.get("to") == target]
    if not incoming:
        return [[]]
    paths = []
    for step in incoming:
        tails = [[]]
        for src in step.get("from", []):
            sub = derivation_paths(g, src, _seen)
            tails = [t + s for t in tails for s in (sub or [[]])]
        for t in tails:
            paths.append(t + [step])
    return paths


def live_paths(g, target):
    return [p for p in derivation_paths(g, target)
            if p and all(s.get("standing") == "LIVE" for s in p)]


def independent(g, target):
    """Two derivation paths are independent iff they share no intermediate
    formula and no concept, and every step in each is LIVE.  PLAN IIIb."""
    paths = live_paths(g, target)
    groups = []
    for p in paths:
        mids = {n for s in p for n in s.get("from", [])} | {
            s["to"] for s in p if s["to"] != target}
        cons = {c for s in p for c in (s.get("via") or [])}
        if all(not (mids & m) and not (cons & c) for m, c in groups):
            groups.append((mids, cons))
    return len(groups), len(paths)


# --------------------------------------------------------------------------
# invariants
# --------------------------------------------------------------------------

# -- the presentation layer may not truncate ------------------------------
#
# Not a property of the store but of the code that renders it, and it belongs in
# the linter because it is invisible in the data.  v1's views cut `statement` at
# 90 and 110 characters and `ask` cut it at 160, mid-word, so every surface a
# human or a fresh session actually read was an abbreviation of the corpus --
# the store was whole and nothing that consulted it was.  The cap that keeps a
# claim readable is STATEMENT_MAX_CHARS, enforced at write time; a reader-side
# slice is a second, silent cap on top of it.
TEXT_FIELDS = ("statement", "expr", "latex", "verified_how", "holds_when",
               "payoff", "why_closed", "summary", "scope", "what", "asks",
               "buys", "question", "subject", "why", "gloss", "name", "fence",
               "separation", "returns", "NOT", "verdict", "measures", "null",
               "scale", "anchor", "introduces_hypothesis")
_TRUNC = re.compile(
    r'(?:get\(\s*["\'](' + "|".join(TEXT_FIELDS) + r')["\'][^)]*\)'
    r'|\[["\'](' + "|".join(TEXT_FIELDS) + r')["\']\])'
    r'\s*(?:or\s+[^\[]*?)?\[:\s*\d+\s*\]')


def presentation_truncation():
    """Text-field slices in the code that renders the corpus.  Returns a list of
    'file:line: source' strings; empty means every surface shows the whole
    field."""
    hits = []
    for name in ("build.py", "mcp_server.py", "corpuslib.py", "batch.py"):
        path = os.path.join(ROOT, "corpus", name)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for i, line in enumerate(fh, 1):
                if _TRUNC.search(line):
                    hits.append(f"{name}:{i}: {line.strip()}")
    return hits


def lint(g, deep=True, anchors=False):
    """Return a list of problems.  `deep=False` skips git blob verification,
    which is the slow part."""
    p = []
    ns = nodes(g)

    # -- required fields, enums ------------------------------------------
    for coll, typ in (("claims", "claim"), ("formulas", "formula"),
                      ("objects", "object"), ("domains", "domain"),
                      ("regimes", "regime"), ("concepts", "concept"),
                      ("bridges", "bridge"), ("questions", "question"),
                      ("literature", "literature")):
        for k, v in g.get(coll, {}).items():
            for f in REQUIRED[typ]:
                if not v.get(f):
                    p.append(f"{k}: missing required field `{f}`")
            if v.get("status") and v["status"] not in STATUS:
                p.append(f"{k}: bad status {v['status']}")
            if v.get("standing") and v["standing"] not in STANDING:
                p.append(f"{k}: bad standing {v['standing']}")
            if v.get("read_depth") and v["read_depth"] not in READ_DEPTH:
                p.append(f"{k}: read_depth must be one of {READ_DEPTH}")
            if deep and v.get("provenance"):
                check_provenance(v["provenance"], k, p, anchors)

    # -- claims -----------------------------------------------------------
    for k, v in g["claims"].items():
        s = v.get("statement", "")
        if len(s) > STATEMENT_MAX_CHARS:
            p.append(f"{k}: statement {len(s)} chars > {STATEMENT_MAX_CHARS}")
        if n_sentences(s) > STATEMENT_MAX_SENTENCES:
            p.append(f"{k}: statement {n_sentences(s)} sentences > "
                     f"{STATEMENT_MAX_SENTENCES}")
        if not v.get("object") and not v.get("concepts"):
            p.append(f"{k}: must anchor to a registered OBJECT or CONCEPT")
        if v.get("object") and v["object"] not in g["objects"]:
            p.append(f"{k}: object {v['object']} not registered")
        if v.get("object") and not (g["objects"][v["object"]]
                                    .get("signature", {}).get("of") is not None):
            p.append(f"{k}: object {v['object']} has no signature")
        for d in v.get("domains", []):
            if d not in g["domains"]:
                p.append(f"{k}: domain {d} not registered")
        for c in v.get("concepts", []) or []:
            if c not in g["concepts"]:
                p.append(f"{k}: concept {c} not registered")
        for r in v.get("holds_in", []) or []:
            if r not in g["regimes"]:
                p.append(f"{k}: regime {r} not registered")
        if v.get("status") == "MEASURED":
            ev = v.get("evidence") or []
            if not any(e.get("null") and e.get("scale") and e.get("verdict")
                       for e in ev):
                p.append(f"{k}: MEASURED needs evidence with null, scale, verdict")

    # -- formulas ---------------------------------------------------------
    for k, v in g["formulas"].items():
        if not (v.get("holds_when") or "").strip():
            p.append(f"{k}: holds_when is empty")
        if v.get("kind") and v["kind"] not in FORMULA_KIND:
            p.append(f"{k}: bad kind {v['kind']}")
        for sym, binding in (v.get("symbols") or {}).items():
            if isinstance(binding, str):
                if binding not in g["objects"]:
                    p.append(f"{k}: symbol {sym} bound to unregistered "
                             f"object {binding}")
            elif not isinstance(binding, dict) or "role" not in binding:
                p.append(f"{k}: symbol {sym} needs an object id or "
                         f"{{role, range}}")
        for r in v.get("holds_in", []) or []:
            if r not in g["regimes"]:
                p.append(f"{k}: regime {r} not registered")

    # -- objects ----------------------------------------------------------
    for k, v in g["objects"].items():
        if v.get("definition_quality") not in DEFINITION_QUALITY:
            p.append(f"{k}: definition_quality must be one of "
                     f"{DEFINITION_QUALITY}")
        if deep and v.get("defined_at"):
            check_provenance([v["defined_at"]], k, p, anchors)
        for kin in v.get("kin", []) or []:
            if kin not in g["objects"]:
                p.append(f"{k}: kin {kin} not registered")

    # -- regimes ----------------------------------------------------------
    for k, v in g["regimes"].items():
        par = v.get("parent")
        if par and par not in g["regimes"]:
            p.append(f"{k}: parent regime {par} not registered")

    # -- bridges ----------------------------------------------------------
    for k, v in g["bridges"].items():
        if v.get("type") not in BRIDGE_TYPE:
            p.append(f"{k}: bridge type must be one of {BRIDGE_TYPE}")
        if len(v.get("domains", [])) != 2:
            p.append(f"{k}: a bridge joins exactly two domains")
        for d in v.get("domains", []):
            if d not in g["domains"]:
                p.append(f"{k}: domain {d} not registered")
        if v.get("type") == "ANALOGY" and not v.get("fence"):
            p.append(f"{k}: ANALOGY bridge needs a fence")
        if v.get("type") not in BRIDGE_DEDUCTIVE and v.get("on_proof_path"):
            p.append(f"{k}: {v['type']} bridge may not sit on a proof path")

    # -- literature -------------------------------------------------------
    for k, v in g["literature"].items():
        if v.get("verdict") not in LIT_VERDICT:
            p.append(f"{k}: verdict must be one of {LIT_VERDICT}")
        for a in v.get("about", []):
            if a not in ns:
                p.append(f"{k}: about {a} is not a node")

    # -- edges ------------------------------------------------------------
    for k, v in ns.items():
        for e in edges_of(v):
            kind, to = e.get("kind"), e.get("to")
            if kind not in ALL_EDGES:
                p.append(f"{k}: unknown edge kind {kind}")
            if to not in ns:
                p.append(f"{k}: edge -> {to} does not exist")
                continue
            if kind in DEDUCTIVE_EDGES:
                if not e.get("provenance"):
                    p.append(f"{k} -{kind}-> {to}: deductive edge needs "
                             f"provenance")
                elif deep:
                    check_provenance(e["provenance"], f"{k}-{kind}->{to}", p, anchors)
                if e.get("standing", "LIVE") not in STANDING:
                    p.append(f"{k} -{kind}-> {to}: bad standing")
            if (kind in SUPPORT_EDGES and v.get("standing") == "LIVE"
                    and ns[to].get("standing") in NOT_CITABLE):
                p.append(f"{k} (LIVE) -{kind}-> {to} "
                         f"({ns[to]['standing']}): may not be cited as support")

    # -- contradictions ---------------------------------------------------
    for k, v in ns.items():
        for e in edges_of(v):
            if e.get("kind") == "contradicts" and e.get("to") in ns:
                if (v.get("standing") == "LIVE"
                        and ns[e["to"]].get("standing") == "LIVE"):
                    p.append(f"{k} and {e['to']} are both LIVE and contradict "
                             f"each other — close one or quarantine both")

    # -- supersession -----------------------------------------------------
    for k, v in ns.items():
        if v.get("standing") == "SUPERSEDED":
            nxt = v.get("superseded_by")
            if not nxt:
                p.append(f"{k}: SUPERSEDED without superseded_by")
            elif nxt not in ns:
                p.append(f"{k}: superseded_by {nxt} does not exist")
            if not v.get("killed_by"):
                p.append(f"{k}: SUPERSEDED without killed_by commit")
        if v.get("standing") == "REFUTED" and not v.get("killed_by"):
            p.append(f"{k}: REFUTED without killed_by commit")
    for k in ns:
        seen, cur = set(), k
        while cur and ns.get(cur, {}).get("standing") == "SUPERSEDED":
            if cur in seen:
                p.append(f"{k}: supersession chain is cyclic")
                break
            seen.add(cur)
            cur = ns[cur].get("superseded_by")

    # -- steps ------------------------------------------------------------
    for i, s in enumerate(g["steps"]):
        where = f"step[{i}] {'+'.join(s.get('from', []))} -> {s.get('to')}"
        for f in REQUIRED["step"]:
            if not s.get(f):
                p.append(f"{where}: missing `{f}`")
        for src in s.get("from", []):
            if src not in ns:
                p.append(f"{where}: source {src} does not exist")
        if s.get("to") and s["to"] not in ns:
            p.append(f"{where}: target does not exist")
        for c in s.get("via", []) or []:
            if c not in g["concepts"]:
                p.append(f"{where}: concept {c} not registered")
        if s.get("standing") == "LIVE":
            for src in s.get("from", []):
                if ns.get(src, {}).get("standing") in NOT_CITABLE:
                    p.append(f"{where}: LIVE step derives from {src} "
                             f"({ns[src]['standing']})")
        if deep and s.get("provenance"):
            check_provenance(s["provenance"], where, p, anchors)

    # -- propagation: a conclusion is only as good as its live paths ------
    for k, v in g["formulas"].items():
        if v.get("status") not in ("PROVED", "THM"):
            continue
        allp = derivation_paths(g, k)
        if allp == [[]]:
            continue                      # stated, not derived here
        if not live_paths(g, k):
            p.append(f"{k}: status {v['status']} but every derivation path "
                     f"contains a non-LIVE step — downgrade to CONJ")

    # -- equivalence clusters: exactly one canonical ----------------------
    clusters, seen = [], set()
    for k, v in g["formulas"].items():
        if k in seen:
            continue
        cluster, stack = set(), [k]
        while stack:
            cur = stack.pop()
            if cur in cluster or cur not in g["formulas"]:
                continue
            cluster.add(cur)
            for e in edges_of(g["formulas"][cur]):
                if e.get("kind") == "equivalent-to":
                    stack.append(e["to"])
            for other, ov in g["formulas"].items():
                if any(e.get("kind") == "equivalent-to" and e.get("to") == cur
                       for e in edges_of(ov)):
                    stack.append(other)
        seen |= cluster
        if len(cluster) > 1:
            clusters.append(cluster)
    for c in clusters:
        n = sum(1 for k in c if g["formulas"][k].get("canonical"))
        if n != 1:
            p.append(f"equivalence cluster {sorted(c)} has {n} canonical "
                     f"members, needs exactly 1")

    # -- orphans ----------------------------------------------------------
    for k, v in g["claims"].items():
        if not v.get("domains"):
            continue
        if not edges_of(v) and not v.get("states"):
            inbound = any(e.get("to") == k for o in ns.values()
                          for e in edges_of(o))
            if not inbound and not any(s.get("to") == k or k in s.get("from", [])
                                       for s in g["steps"]):
                p.append(f"{k}: orphan — no edges in or out")

    for h in presentation_truncation():
        p.append(f"presentation truncates a text field — {h}")

    p.extend(lint_chains(g, deep=deep, anchors=anchors))
    return p


def notices(g):
    """Advisory, never blocking.  The registries are OPEN — a topic the initial
    list did not anticipate is a reason to register a new category, not to force
    the work into a wrong one.  Budgets exist only to keep the registries small
    enough to reload in full at the start of every batch (PLAN Part V.1), so
    exceeding one is a prompt to consolidate or to raise it deliberately."""
    out = []
    for name, cap in BUDGETS.items():
        n = len(g.get(name, {}))
        if n > cap:
            out.append(f"{name}: {n} entries vs soft budget {cap} — consolidate, "
                       f"or raise the budget in corpuslib.BUDGETS on purpose")
    inferred = [k for k, v in g["objects"].items()
                if v.get("definition_quality") == "INFERRED"]
    if inferred:
        out.append(f"{len(inferred)} INFERRED object(s) — every claim about "
                   f"these is suspect: {', '.join(sorted(inferred)[:6])}")
    shallow = [k for k, v in {**g["claims"], **g["formulas"]}.items()
               if v.get("read_depth") == "COMMIT"
               and v.get("status") in ("THM", "PROVED")]
    if shallow:
        out.append(f"{len(shallow)} PROVED/THM node(s) mined from commit "
                   f"messages only — consider upgrading read_depth to NOTE for "
                   f"anything load-bearing")
    unpinned = sum(1 for v in {**g["claims"], **g["formulas"]}.values()
                   for t in v.get("provenance", []) if not t.get("anchor"))
    if unpinned:
        out.append(f"{unpinned} provenance tuple(s) with no anchor pinned yet — "
                   f"pin lazily, when the claim is actually reasoned about")
    # A node whose verified_how describes a MEASUREMENT but which is not filed
    # MEASURED has no null and no scale recorded -- and nearly every measurement
    # failure in this programme traced to the null, not the data.
    meas = re.compile(r"\b(measured|verified at|checked at|n\s*=\s*\d|\d+\s*/\s*\d+"
                      r"|exhaustive|primes)\b", re.I)
    mislabelled = [k for k, v in {**g["claims"], **g["formulas"]}.items()
                   if v.get("status") not in ("MEASURED",)
                   and meas.search(v.get("verified_how", ""))
                   and not v.get("evidence")]
    if mislabelled:
        out.append(f"{len(mislabelled)} node(s) describe a measurement in "
                   f"verified_how but are not filed MEASURED and carry no evidence "
                   f"record -- so no null and no scale: "
                   f"{', '.join(sorted(mislabelled)[:4])} ...")
    nopay = [k for k, v in g["formulas"].items()
             if v.get("standing") == "LIVE" and not v.get("payoff")]
    if nopay:
        out.append(f"{len(nopay)} LIVE formula(s) with no `payoff` -- nothing "
                   f"indexes them by what they buy")
    cov = coverage(g, "month")
    thin = [b for b, c in cov.items() if c["pct"] < THIN and c["commits"] > 100]
    if thin:
        out.append("SAMPLED (not swept) stretches: "
                   + ", ".join(f"{b} {cov[b]['pct']}% of {cov[b]['commits']}"
                               for b in thin)
                   + " — absence of a result from these is UNSEARCHED, not absent")
    conn = connectivity(g)
    hard = {t: n for t, (_, n) in conn.items()
            if n and t not in ("literature", "bridge")}
    if hard:
        out.append("isolated nodes (no edge or field reference): "
                   + ", ".join(f"{n} {t}" for t, n in sorted(hard.items()))
                   + " — v1's headline failure was 32% of claims")
    if g["quarantine"]:
        out.append(f"{len(g['quarantine'])} item(s) in quarantine awaiting "
                   f"adjudication")
    return out


def connectivity(g):
    """Isolation by node type -- v1's headline failure was 304 of 938 claims
    (32%) with no edge in or out.  Counted honestly: a node is connected if
    anything points at it by EDGE or by FIELD (`object`, `concepts`, `domains`,
    `holds_in`, `kin`, `states`, `superseded_by`, a symbol binding, a step, or a
    literature record's `about`).

    `literature` and `bridge` rows are expected to be leaves: they are retrieved
    by their own tools (`literature`, `bridges`, `domain_map`), not by being
    pointed at, so they are reported separately rather than counted as orphans."""
    from collections import Counter, defaultdict
    ns = nodes(g)
    ref = Counter()
    for k, v in ns.items():
        for e in edges_of(v):
            ref[e["to"]] += 1
        for f in ("concepts", "domains", "holds_in", "kin"):
            for x in (v.get(f) or []):
                ref[x] += 1
        for f in ("object", "states", "superseded_by"):
            if v.get(f):
                ref[v[f]] += 1
        for sym in (v.get("symbols") or {}).values():
            if isinstance(sym, str):
                ref[sym] += 1
    for s in g["steps"]:
        ref[s["to"]] += 1
        for f in s["from"]:
            ref[f] += 1
        for c in (s.get("via") or []):
            ref[c] += 1
    for v in g["literature"].values():
        for a in v.get("about", []):
            ref[a] += 1
    # A bridge names the CONCEPT it carries and a question names what it is
    # about; both are references, and counting them is the difference between
    # "nothing points at this concept" and "the metric does not look there".
    for v in g["bridges"].values():
        for f in ("via", "concepts", "objects", "domains"):
            for x in (v.get(f) or []):
                ref[x] += 1
    for v in g["questions"].values():
        for f in ("about", "objects"):
            for x in (v.get(f) or []):
                ref[x] += 1
        for e in edges_of(v):
            ref[e["to"]] += 1
    for q in g["quarantine"]:
        for f in ("about", "objects"):
            for x in (q.get(f) or []):
                ref[x] += 1
    out = defaultdict(lambda: [0, 0])
    for k, v in ns.items():
        deg = len(edges_of(v)) + sum(1 for s in g["steps"]
                                     if k in s["from"] or s["to"] == k)
        out[v["_type"]][0] += 1
        if deg == 0 and ref[k] == 0:
            out[v["_type"]][1] += 1
    return dict(out)


_cov_cache = {}


def coverage(g, bucket="week"):
    """How densely each stretch of history is actually represented.

    The backfill traversed every commit; it did NOT bank from every commit.
    Round-level commits were mined and the `notes:` / `WIP` / `experiments:`
    mass was skimmed, so early eras -- which work in many small commits -- are
    SAMPLED rather than swept.  That is a defensible choice and a silent one
    unless it is measured, so it is measured here and surfaced by `ask`.

    Returns {bucket: {commits, cited, pct}}, newest first."""
    key = bucket
    if key in _cov_cache:
        return _cov_cache[key]
    from collections import Counter
    cited = Counter()
    for v in nodes(g).values():
        for t in v.get("provenance", []):
            cited[t["commit"][:7]] += 1
        if v.get("defined_at"):
            cited[v["defined_at"]["commit"][:7]] += 1
        for e in edges_of(v):
            for t in e.get("provenance", []) or []:
                cited[t["commit"][:7]] += 1
    for st in g["steps"]:
        for t in st.get("provenance", []):
            cited[t["commit"][:7]] += 1
    out = subprocess.run(["git", "log", "--format=%h|%cs"], cwd=ROOT,
                         capture_output=True, check=True).stdout.decode()
    tot, hit = Counter(), Counter()
    for line in out.strip().split("\n"):
        h, d = line.split("|")
        b = d[:7] if bucket == "month" else _week(d)
        tot[b] += 1
        if h[:7] in cited:
            hit[b] += 1
    res = {b: {"commits": tot[b], "cited": hit[b],
               "pct": round(100 * hit[b] / tot[b], 1)}
           for b in sorted(tot, reverse=True)}
    _cov_cache[key] = res
    return res


def _week(d):
    import datetime
    dt = datetime.date.fromisoformat(d)
    return (dt - datetime.timedelta(days=dt.weekday())).isoformat()


THIN = 4.0        # below this %, an era is SAMPLED and answers should say so


def sampling_warning(g, commit):
    """If this commit sits in a thinly-sampled stretch, say so."""
    try:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", commit],
                           cwd=ROOT, capture_output=True,
                           check=True).stdout.decode().strip()
    except subprocess.CalledProcessError:
        return None
    c = coverage(g).get(_week(d))
    if c and c["pct"] < THIN:
        return (f"SAMPLED ERA: the week of {_week(d)} has {c['commits']} commits "
                f"and only {c['pct']}% are cited here. Treat absence of a result "
                f"from this stretch as UNSEARCHED, not as absence.")
    return None


def similar_ids(name, registry, threshold=0.55):
    """Guard against a fresh context re-minting an existing category under a new
    name — the drift failure v1 died of (delta_star / 'delta star', fold /
    'the fold').  This is a check, never a memory."""
    t = tokens(name)
    hits = []
    for k, v in registry.items():
        for cand in (k, v.get("name", ""), v.get("gloss", "")):
            j = jaccard(t, tokens(str(cand)))
            if j >= threshold:
                hits.append((round(j, 3), k, v.get("name", "")))
                break
    return sorted(hits, reverse=True)


# =====================================================================
# DOSSIER — everything the corpus holds about one object or concept,
# and an honest count of what it has not read.
# =====================================================================
#
# The registries answer "is this thing registered?"; the views answer "what does
# the graph look like?". Neither answers the question the corpus exists for:
# *show me everything about this object.* Without it the material about one
# object is scattered across nine claim shards, eight formula shards, steps.json,
# bridges.json, literature.json and quarantine.json, and a fresh session has to
# reassemble it from grep -- which is how the same mechanism gets re-derived
# under a second name. `O020` in this repo's own history says it plainly:
# "Seventh duplication of the session, caught only when 'chirality' was first
# grepped."
#
# The `unbanked` half is the part that keeps the dossier honest. A dossier that
# lists nine banked claims looks complete; the same dossier saying "and 340
# mentions across 96 files that the corpus has never read" is the truth. Absence
# from the corpus is UNSEARCHED, not absent -- the same rule coverage() applies
# to time, applied to subject.

def aliases_of(rec, node_id):
    """Grep terms for a node: its declared aliases, its `name` with the leading
    article stripped, and the id's own tail."""
    terms = list(rec.get("aliases") or [])
    name = (rec.get("name") or "").strip()
    for art in ("the ", "a ", "an "):
        if name.lower().startswith(art):
            name = name[len(art):]
            break
    if name:
        terms.append(name)
    tail = node_id.split(".", 1)[1] if "." in node_id else node_id
    terms.append(tail.replace("_", " "))
    terms.append(tail)
    seen, out = set(), []
    for t in terms:
        t = t.strip()
        if len(t) >= 3 and t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out


def unbanked_mentions(g, node_id, terms=None, limit=12):
    """Where this node is talked about in the repo but not (yet) cited by it.

    Counts occurrences of the node's alias terms across the HEAD tree's prose,
    then subtracts the files the node's own provenance already cites. What comes
    back is the reading list: the places that discuss this object which nothing
    in the corpus rests on.
    """
    rec = registry_entry(g, node_id)
    if rec is None:
        return {"terms": [], "files": [], "total": 0, "cited": []}
    terms = terms or aliases_of(rec, node_id)
    cited = set()
    for k, v in _nodes_referencing(g, node_id).items():
        for t in (v.get("provenance") or []):
            if t.get("file"):
                cited.add(t["file"])
    da = rec.get("defined_at") or {}
    if da.get("file"):
        cited.add(da["file"])
    counts = {}
    for term in terms:
        try:
            out = subprocess.run(
                ["git", "grep", "-cFiw", "--", term, "HEAD", "--",
                 "*.md", "*.txt", "notes/", ":(exclude)corpus/"],
                cwd=ROOT, capture_output=True, timeout=90).stdout.decode(
                    "utf-8", "replace")
        except Exception:
            continue
        for line in out.split("\n"):
            if ":" not in line:
                continue
            _, _, rest = line.partition(":")
            path, _, n = rest.rpartition(":")
            if not path or not n.isdigit():
                continue
            counts[path] = counts.get(path, 0) + int(n)
    files = sorted(((n, f) for f, n in counts.items() if f not in cited),
                   reverse=True)
    return {"terms": terms, "total": sum(n for n, _ in files),
            "n_files": len(files), "files": files[:limit],
            "cited": sorted(cited)}


def registry_entry(g, node_id):
    for coll in ("objects", "concepts", "domains", "regimes"):
        if node_id in g.get(coll, {}):
            return g[coll][node_id]
    return None


def _nodes_referencing(g, node_id):
    """Every claim/formula that names this node in any structural field."""
    out = {}
    for k, v in g["claims"].items():
        if (v.get("object") == node_id
                or node_id in (v.get("concepts") or [])
                or node_id in (v.get("domains") or [])
                or node_id in (v.get("holds_in") or [])
                or any(e.get("to") == node_id for e in edges_of(v))):
            out[k] = v
    for k, v in g["formulas"].items():
        if (node_id in (v.get("symbols") or {}).values()
                or node_id in (v.get("holds_in") or [])
                or any(e.get("to") == node_id for e in edges_of(v))):
            out[k] = v
    return out


def dossier(g, node_id, with_unbanked=True):
    """Everything about one object or concept, split live / closed / unresolved.

    The three sections are not cosmetic. PLAN Part VIII says an answer that omits
    what is closed nearby is worse than grep, because the reader re-walks a route
    that already died; and an answer that does not separate LIVE from SUPERSEDED
    is how a retracted constant travels downstream.
    """
    rec = registry_entry(g, node_id)
    if rec is None:
        return {"id": node_id, "error": "not registered",
                "did_you_mean": [i for i, _ in
                                 similar_ids(node_id, {**g["objects"],
                                                       **g["concepts"]})]}
    refs = _nodes_referencing(g, node_id)
    live, closed = {}, {}
    for k, v in refs.items():
        (closed if v.get("standing") in ("REFUTED", "SUPERSEDED", "TERMINAL")
         else live)[k] = v

    steps = [s for s in g["steps"]
             if node_id in (s.get("via") or [])
             or s.get("to") in refs or any(f in refs for f in s.get("from", []))]
    bridges = {k: v for k, v in g["bridges"].items()
               if node_id in (v.get("via") or [])
               or node_id in (v.get("concepts") or [])
               or node_id in (v.get("objects") or [])
               or node_id in (v.get("domains") or [])}
    lit = {k: v for k, v in g["literature"].items()
           if node_id in (v.get("about") or [])}
    qs = {k: v for k, v in g["questions"].items()
          if node_id in (v.get("about") or [])
          or node_id in (v.get("objects") or [])
          or node_id in json.dumps(v)}
    quar = [q for q in g["quarantine"] if node_id in json.dumps(q)]

    kin = rec.get("kin") or []
    d = {"id": node_id, "registry": rec, "kin": kin,
         "live": {k: refs[k] for k in sorted(live)},
         "closed": {k: refs[k] for k in sorted(closed)},
         "steps": steps, "bridges": bridges, "literature": lit,
         "questions": qs, "quarantine": quar,
         "counts": {"live": len(live), "closed": len(closed),
                    "steps": len(steps), "bridges": len(bridges),
                    "literature": len(lit), "questions": len(qs),
                    "quarantine": len(quar)}}
    if with_unbanked:
        d["unbanked"] = unbanked_mentions(g, node_id)
    return d


def mint(g, collection, node_id, record, allow_overwrite=False):
    """Add a node, REFUSING to overwrite an existing id.

    Written after gap-backfill batch 42, where a refuted `weight floor` from one
    lane was banked under an id already held, LIVE and PROVED, by a different
    statement from another lane -- silently replacing a node that had a proved
    successor and a live claim resting on it. The linter caught it on the next
    run, because invariant 15 refuses a LIVE support edge onto a REFUTED node;
    but it would not have caught the same overwrite between two nodes of equal
    standing, and nothing would have.

    A collision here is almost never a mistake in the id -- it is two objects
    sharing a name, which is this programme's signature error. So the refusal
    carries the incumbent's `expr` and `standing`, which is the information
    needed to decide whether to rename, attest, supersede, or separate with a
    `NOT:` line.
    """
    existing = g.get(collection, {}).get(node_id)
    if existing is not None and not allow_overwrite:
        raise ValueError(
            f"{collection}/{node_id} already exists -- refusing to overwrite.\n"
            f"  incumbent: {existing.get('expr') or existing.get('statement')!r}\n"
            f"  standing:  {existing.get('standing')} / {existing.get('status')}\n"
            f"  candidate: {record.get('expr') or record.get('statement')!r}\n"
            f"Two objects sharing a name is the likely reading. Decide: rename the "
            f"candidate, add a provenance tuple to the incumbent (attestation), "
            f"supersede it, or bank both with a NOT: line in each holds_when. "
            f"Pass allow_overwrite=True only to edit the incumbent deliberately.")
    g.setdefault(collection, {})[node_id] = record
    return record


# --------------------------------------------------------------------------
# the chain atlas: proof chains (X.*), their own steps, and cross-chain links
# --------------------------------------------------------------------------
#
# The repository holds many "proof chains" -- documents that each assemble the
# prize from steps.  They are ingested AS WRITTEN: no step is normalised to a
# canonical form (that choice is deferred; it is made later from the clusters).
#
#   CHAIN       X.<chain>: title, file, date, target (the statement the chain
#               argues, in its own words, as of its date), source (provenance
#               of the target sentence), holds_in, absorbs [X.*] (earlier chains
#               it says it collects), note.
#   CHAIN STEP  X.<chain>.<step>: chain, label (the chain's own name),
#               statement (its own words, abridged), kind (THEOREM | LEMMA |
#               ASSUMPTION), tag (the chain's own status tag, e.g. [P] / [C] /
#               [T] / [D] / "proved" / "missing"), source (anchored provenance),
#               routes, links, open_as, costumes, note.
#   ROUTE       inside a step's `routes` (ANY suffices): name, idea, children
#               [steps of the SAME chain, ALL needed], discharged_by (corpus
#               nodes that prove it), partial (proved sub-cases), tried (closed
#               attempts), open_as (Q.*), gap, mechanisms [C.*].
#   LINK        inside a step's `links`: {rel, to, source?, note}; rel in
#               same_statement | same_role (plays the same part in its chain,
#               not the same statement) | same_method | stronger_than |
#               weaker_than | splits_into -- the ONLY way steps of different
#               chains meet.
#
# Status is COMPUTED against the corpus as it stands, never copied from the
# chain: PROVED (a route discharged by LIVE PROVED/THM nodes, or all its
# children proved), CONDITIONAL (proved given ASSUMPTION steps), ASSUMED,
# UNBANKED (the chain proves it but the corpus holds no node to check it
# against -- a route marked `unbanked`), BROKEN (a route's discharge now rests on a REFUTED / SUPERSEDED / TERMINAL /
# UNVERIFIED node -- the link the chain relied on has died since), OPEN.
# The chain's own `tag` is kept beside it, so "the chain said proved, the
# corpus now says broken" is visible.  Clusters of steps joined by
# same_statement are computed; they are the candidates for a canonical step.

CHAIN_KINDS = ["THEOREM", "LEMMA", "ASSUMPTION"]
CHAIN_RELS = ["same_statement", "same_role", "same_method", "stronger_than",
              "weaker_than", "splits_into"]
CHAIN_SEVERITY = {"PROVED": 0, "LEAN": 1, "CONDITIONAL": 2, "ASSUMED": 2, "UNBANKED": 3,
                  "OPEN": 4, "BROKEN": 5}
DISCHARGING_STATUS = {"PROVED", "THM"}


def compile_chains(g):
    """{'steps': sid -> verdict, 'routes': (sid, i) -> verdict}; a verdict is
    {status, assumptions, open, broken, unbanked} (sets of step/route ids).

    A route is PROVED when discharged by LIVE PROVED/THM corpus nodes; else
    from its children (ALL: the worst child decides); else UNBANKED when it is
    marked `unbanked` (the chain proves it, the corpus holds no node for it);
    else BROKEN when its discharge rests on a dead node; else OPEN.  A step
    takes its best route (ANY), and is BROKEN outright when a LIVE corpus node
    in its `refuted_by` shows the statement as written is false.  A route
    naming Lean declarations (`lean`: ["path::name"], checked by the lint to
    exist with no `sorry` in the file) and no corpus discharge is LEAN:
    machine-checked, not banked."""
    S = g.get("chain_steps", {})
    ns = nodes(g)
    steps, routes = {}, {}
    empty = lambda: {"assumptions": set(), "open": set(), "broken": set(), "unbanked": set()}

    def disch(ids):
        if not ids:
            return None
        bad = [i for i in ids if i not in ns or ns[i].get("standing") != "LIVE"
               or ns[i].get("status") not in DISCHARGING_STATUS]
        if not bad:
            return "PROVED"
        return "BROKEN" if any(i in ns and ns[i].get("standing") in NOT_CITABLE
                               for i in bad) else None

    def merge(subs):
        v = empty()
        for x in subs:
            for k in v:
                v[k] |= x[k]
        return v

    def route(sid, i, r, stack):
        d = disch(r.get("discharged_by"))
        if d == "PROVED":
            return dict(empty(), status="PROVED")
        tag = f"{sid}#{i}"
        if r.get("children"):
            subs = [step(c, stack) for c in r["children"]]
            worst = max(subs, key=lambda x: CHAIN_SEVERITY[x["status"]])["status"]
            v = dict(merge(subs), status="CONDITIONAL" if worst == "ASSUMED" else worst)
            # a stated gap means the children are steps toward the goal, not a proof of it
            if r.get("gap") and not r.get("unbanked") and CHAIN_SEVERITY[v["status"]] < CHAIN_SEVERITY["OPEN"]:
                v["status"] = "OPEN"
                v["open"] = v["open"] | {tag}
            return v
        if r.get("lean") and not r.get("gap"):
            # a Lean route with a stated gap covers only part of the statement
            return dict(empty(), status="LEAN")
        if r.get("unbanked"):
            return dict(empty(), status="UNBANKED", unbanked={tag})
        if d == "BROKEN":
            return dict(empty(), status="BROKEN", broken={tag})
        return dict(empty(), status="OPEN", open={tag})

    def step(sid, stack=()):
        if sid in steps:
            return steps[sid]
        if sid in stack or sid not in S:
            return dict(empty(), status="OPEN", open={sid})
        rec = S[sid]
        if rec.get("kind") == "ASSUMPTION":
            v = dict(empty(), status="ASSUMED", assumptions={sid})
        else:
            rs = [route(sid, i, r, stack + (sid,)) for i, r in enumerate(rec.get("routes") or [])]
            for i, x in enumerate(rs):
                routes[(sid, i)] = x
            if not rs:
                v = dict(empty(), status="OPEN", open={sid})
            else:
                best = min(rs, key=lambda x: (CHAIN_SEVERITY[x["status"]], len(x["assumptions"])))
                v = dict(best)
                if v["status"] in ("OPEN", "BROKEN"):
                    for x in rs:
                        v["open"] = v["open"] | x["open"]
                        v["broken"] = v["broken"] | x["broken"]
        # the statement itself is refuted by a standing corpus node, whatever its routes say
        if any(i in ns and ns[i].get("standing") == "LIVE" for i in rec.get("refuted_by") or []):
            v = dict(v, status="BROKEN", broken=v["broken"] | {sid})
        steps[sid] = v
        return v

    for sid in S:
        step(sid)
    return {"steps": steps, "routes": routes}


def chain_roots(g, chain):
    S = g.get("chain_steps", {})
    mine = {k for k, v in S.items() if v.get("chain") == chain}
    child = {c for k in mine for r in (S[k].get("routes") or []) for c in (r.get("children") or [])}
    return sorted(mine - child)


def chain_clusters(g):
    """Connected components of chain steps under same_statement links."""
    S = g.get("chain_steps", {})
    parent = {k: k for k in S}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for k, v in S.items():
        for l in v.get("links") or []:
            if l.get("rel") == "same_statement" and l.get("to") in S:
                parent[find(k)] = find(l["to"])
    comp = defaultdict(list)
    for k in S:
        comp[find(k)].append(k)
    return sorted((sorted(c) for c in comp.values() if len(c) > 1), key=len, reverse=True)


def lean_ref_problems(ref):
    """'path/to/File.lean::decl' -> problems: missing file, undeclared name, or a sorry in the file."""
    import re
    if "::" not in ref:
        return [f"lean ref {ref!r} is not 'path::name'"]
    path, name = ref.split("::", 1)
    f = os.path.join(ROOT, path)
    if not os.path.isfile(f):
        return [f"lean file {path} does not exist"]
    src = open(f, encoding="utf-8").read()
    out = []
    short = name.split(".")[-1]
    if not re.search(r"(theorem|lemma|def|abbrev|instance)\s+(\S+\.)?" + re.escape(short) + r"\b", src):
        out.append(f"lean name {name} is not declared in {path}")
    code = re.sub(r"/-.*?-/", "", src, flags=re.S)
    code = re.sub(r"--[^\n]*", "", code)
    if re.search(r"\bsorry\b", code):
        out.append(f"lean file {path} contains sorry")
    return out


def lint_chains(g, deep=True, anchors=False):
    p = []
    X, S, T = g.get("chains", {}), g.get("chain_steps", {}), g.get("topics", {})
    ns = nodes(g)

    def exist(where, f, lst):
        for i in lst or []:
            if i not in ns:
                p.append(f"{where}: {f} {i} does not exist")

    for k, v in T.items():
        if not k.startswith("T."):
            p.append(f"{k}: topic ids start with T.")
        exist(k, "member", v.get("members"))
    for k, v in X.items():
        if not k.startswith("X.") or k.count(".") != 1:
            p.append(f"{k}: chain ids are X.<name>")
        for a in v.get("absorbs") or []:
            if a not in X:
                p.append(f"{k}: absorbs {a} is not a chain")
        for r in v.get("holds_in") or []:
            if r not in g["regimes"]:
                p.append(f"{k}: regime {r} not registered")
        if deep and v.get("source"):
            check_provenance(v["source"], k, p, anchors)
    for k, v in S.items():
        c = v.get("chain")
        if c not in X:
            p.append(f"{k}: chain {c} is not registered")
        elif not k.startswith(c + "."):
            p.append(f"{k}: a step id starts with its chain id {c}.")
        if v.get("kind") not in CHAIN_KINDS:
            p.append(f"{k}: kind must be one of {CHAIN_KINDS}")
        for f in ("open_as",):
            if v.get(f) and v[f] not in g["questions"]:
                p.append(f"{k}: {f} {v[f]} is not a registered question")
        exist(k, "costume", v.get("costumes"))
        exist(k, "refuted_by", v.get("refuted_by"))
        for i, r in enumerate(v.get("routes") or []):
            w = f"{k}#{i} ({r.get('name', '?')})"
            if not r.get("name"):
                p.append(f"{w}: a route needs a name")
            for ch in r.get("children") or []:
                if ch not in S:
                    p.append(f"{w}: child {ch} is not a chain step")
                elif S[ch].get("chain") != c:
                    p.append(f"{w}: child {ch} belongs to another chain -- link it instead")
            for f in ("discharged_by", "partial", "tried"):
                exist(w, f, r.get(f))
            if r.get("open_as") and r["open_as"] not in g["questions"]:
                p.append(f"{w}: open_as {r['open_as']} is not a registered question")
            for ref in r.get("lean") or []:
                p.extend(f"{w}: {x}" for x in lean_ref_problems(ref))
            for m in r.get("mechanisms") or []:
                if m not in g["concepts"]:
                    p.append(f"{w}: mechanism {m} is not a registered concept")
        for l in v.get("links") or []:
            if l.get("rel") not in CHAIN_RELS:
                p.append(f"{k}: link rel must be one of {CHAIN_RELS}")
            if l.get("to") not in S:
                p.append(f"{k}: link to {l.get('to')} is not a chain step")
            elif S[l["to"]].get("chain") == c:
                p.append(f"{k}: a link joins steps of DIFFERENT chains (same chain: use routes)")
            if deep and l.get("source"):
                check_provenance(l["source"], f"{k}->{l.get('to')}", p, anchors)
        if deep and v.get("source"):
            check_provenance(v["source"], k, p, anchors)
    state = {}

    def visit(k):
        if state.get(k) == 1:
            p.append(f"{k}: a chain's step graph has a cycle")
            return
        if state.get(k) == 2:
            return
        state[k] = 1
        for r in (S.get(k) or {}).get("routes") or []:
            for ch in r.get("children") or []:
                if ch in S:
                    visit(ch)
        state[k] = 2
    for k in S:
        visit(k)
    return p


def chain_step_related(g, sid):
    """Everything the corpus links to a chain step that the step does not list
    itself: nodes edge-linked to its questions, costumes, discharges and
    partials.  This is how the atlas reaches all the work done on a step, not
    only what was curated into its routes."""
    S, ns = g.get("chain_steps", {}), nodes(g)
    rec = S.get(sid) or {}
    listed = set(rec.get("costumes") or []) | set(rec.get("tried") or [])
    if rec.get("open_as"):
        listed.add(rec["open_as"])
    for r in rec.get("routes") or []:
        for f in ("discharged_by", "partial", "tried"):
            listed |= set(r.get(f) or [])
        if r.get("open_as"):
            listed.add(r["open_as"])
    seeds = {x for x in listed if x in ns}
    rel = set()
    for k, v in ns.items():
        if v["_type"] not in ("formula", "claim", "question", "literature"):
            continue
        for e in edges_of(v):
            if e.get("to") in seeds:
                rel.add(k)
            if k in seeds and e.get("to") in ns and ns[e["to"]]["_type"] in (
                    "formula", "claim", "question", "literature"):
                rel.add(e["to"])
    rel -= listed
    live = sorted(x for x in rel if ns[x].get("standing") in (None, "LIVE"))
    closed = sorted(x for x in rel if ns[x].get("standing") not in (None, "LIVE"))
    return {"live": live, "closed": closed}
