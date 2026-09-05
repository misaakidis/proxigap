"""seedlib — terse writers for a traversal batch.

Batch scripts are throwaway; this is the part that is not.  Import, call
f()/c()/step()/link()/attest(), then save().
"""
import subprocess
import corpuslib as C

_meta = {}


def P(sha):
    if sha not in _meta:
        o = subprocess.run(["git", "log", "-1", "--format=%h|%cs", sha],
                           cwd=C.ROOT, capture_output=True, check=True
                           ).stdout.decode().strip().split("|")
        fs = [x for x in subprocess.run(
            ["git", "show", "--stat", "--format=", "--name-only", sha],
            cwd=C.ROOT, capture_output=True, check=True).stdout.decode().split("\n")
            if x.strip() and x.endswith((".md", ".lean", ".py", ".tex"))]
        if not fs:
            raise SystemExit(f"seedlib: {sha} touches no citable file -- "
                             f"provenance needs a real blob, not an empty string")
        _meta[sha] = {"commit": o[0], "date": o[1], "file": fs[0]}
    return [dict(_meta[sha])]


# convenience aliases -> the real field names, so a batch script cannot store a
# `killed` key that the linter never looks at (this bit once).
_ALIAS = {"killed": "killed_by", "why": "why_closed", "sup": "superseded_by",
          "obj": "object", "ev": "evidence", "con": "concepts"}


def _kw(d):
    return {_ALIAS.get(k, k): v for k, v in d.items() if v}


N = {"role": "parameter", "range": "n = 2^k"}
J = {"role": "index", "range": "0 <= j <= m"}
RHO = {"role": "rate", "range": "0 < rho < 1"}
PRIME = {"role": "prime", "range": "p = 1 mod n"}


class Batch:
    def __init__(self):
        self.g = C.load()

    # registries -----------------------------------------------------------
    def concept(self, i, name, gloss):
        self.g["concepts"].setdefault(i, {"name": name, "gloss": gloss})

    def domain(self, i, name, gloss):
        self.g["domains"].setdefault(i, {"name": name, "gloss": gloss})

    def regime(self, i, name, params, parent=None, note=None):
        r = {"name": name, "params": params}
        if parent:
            r["parent"] = parent
        if note:
            r["note"] = note
        self.g["regimes"].setdefault(i, r)

    def obj(self, i, name, of, returns, sha, quality="WORKING", NOT=None,
            kin=None, sep=None):
        r = {"name": name, "signature": {"of": of, "returns": returns},
             "defined_at": P(sha)[0], "definition_quality": quality}
        if NOT:
            r["signature"]["NOT"] = NOT
        if kin:
            r["kin"] = kin
        if sep:
            r["separation"] = sep
        self.g["objects"].setdefault(i, r)

    # nodes ----------------------------------------------------------------
    def f(self, i, expr, kind, status, holds, syms, sha, vh, area="core",
          reg=("G.smooth",), standing="LIVE", **kw):
        self.g["formulas"][i] = dict(
            {"expr": expr, "kind": kind, "status": status, "standing": standing,
             "holds_when": holds, "holds_in": list(reg), "symbols": syms,
             "provenance": P(sha), "verified_how": vh, "read_depth": "COMMIT",
             "area": area}, **_kw(kw))

    def c(self, i, stmt, status, doms, sha, vh, reg=("G.smooth",),
          standing="LIVE", con=(), **kw):
        self.g["claims"][i] = dict(
            {"statement": stmt, "status": status, "standing": standing,
             "domains": list(doms), "concepts": list(con), "holds_in": list(reg),
             "provenance": P(sha), "verified_how": vh, "read_depth": "COMMIT"},
            **_kw(kw))

    def step(self, src, dst, via, sha, vh, **kw):
        self.g["steps"].append(dict(
            {"from": list(src), "to": dst, "via": list(via),
             "provenance": P(sha), "standing": "LIVE", "verified_how": vh},
            **_kw(kw)))

    def link(self, src, dst, kind, sha=None, **kw):
        e = dict({"to": dst, "kind": kind}, **_kw(kw))
        if kind in C.DEDUCTIVE_EDGES:
            e["provenance"] = P(sha)
            e["standing"] = "LIVE"
        for coll in ("claims", "formulas", "questions", "bridges", "objects",
                     "concepts"):
            if src in self.g[coll]:
                self.g[coll][src].setdefault("edges", []).append(e)
                return
        raise SystemExit(f"link: no such source {src}")

    def attest(self, i, sha):
        """The commonest write: another commit says the same thing."""
        for coll in ("claims", "formulas"):
            if i in self.g[coll]:
                self.g[coll][i].setdefault("provenance", []).extend(P(sha))
                return
        raise SystemExit(f"attest: no such node {i}")

    def lit(self, i, about, scope, verdict, summary, as_of, sha, **kw):
        self.g["literature"][i] = dict(
            {"about": about, "scope": scope, "verdict": verdict,
             "summary": summary, "as_of": as_of, "provenance": P(sha)},
            **_kw(kw))

    def quarantine(self, subject, why, question, sha=None):
        q = {"subject": subject, "why": why, "question": question}
        if sha:
            q["provenance"] = P(sha)
        self.g["quarantine"].append(q)

    def save(self):
        C.save(self.g)
