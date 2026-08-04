# Corpus tooling patch — `update_claim` now accepts every `add_claim` field

**For the reasoner: these fields are now settable on an existing claim.** Small builder
ticket, no research content. No `corpus/ledger.json` or ROUTES/DEEP edits — only the MCP
server's tool schema changed.

## The problem

`mcp__proxigap-corpus__update_claim`'s JSON schema listed a strict subset of the fields
`add_claim` accepts, so fields omitted at creation could never be set afterwards. That forced
a wrong-shaped repair twice: once for `code` (`reasoner_ideas.md` §5.2), and again in R179,
where a row had to be filed DERIV because lint rule 3 requires `emp_flag` on a THM with a
MEASURED premise and no tool could set `emp_flag` on an existing claim.

The handler was never the obstacle. `t_update_claim` patches whatever keys it is handed,
runs `build.lint`, and reverts the claim if any problem appears against that id. The
restriction was **schema-side only**.

## The patch

`corpus/mcp_server.py`, `update_claim` properties. Previously settable: `statement`,
`status`, `home`, `home_anchor`, `why_closed`, `scale`, `null`, `technique`, `payoff`,
`note`, `volatility`. **Added (the full `add_claim` remainder, 12 fields):**

`emp_flag`, `code`, `object`, `form`, `form_kind`, `track`, `cluster`, `terminal`, `spine`,
`rank`, `fence`, `used_by`

I patched all of them rather than just the two named in the ticket, because the change is
literally the same shape for each — the handler is field-agnostic and the lint gate is
unchanged, so the settable set is a schema question and nothing else. The two schemas are now
in step: the add-only difference is empty.

Types match `add_claim` exactly (`emp_flag`/`spine`/`terminal` boolean, `rank` integer,
`code`/`used_by` arrays of string, the rest string). `id` remains the only required field,
and the lint gate is untouched: an update that would violate an invariant is still rejected
and rolled back.

## Verification

* `python3 corpus/build.py --lint` → **0 problems, 608 claims**, before and after.
* Schema parity check: the set of `add_claim`-only properties is now **empty**.
* **Non-destructive round trip**, done by loading the server module directly: set
  `emp_flag=True` and `code=[...]` on an existing claim (`A.LOCAL.AUTOMATON.…P5.CLOSES.ON.
  ONE.VALUATION`), confirmed both landed in the ledger, then restored the prior values —
  `code` back to its original list and `emp_flag` deleted, since it was absent before — and
  verified the claim dict compares **equal to its pre-test state**.
* **No test mutation left**: `corpus/ledger.json` is byte-identical to a backup taken before
  the test, and `git status` shows `corpus/mcp_server.py` as the only modified file.

The syndrome-probe audit remains queued behind this.
