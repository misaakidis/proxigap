# SCHEMA — generated from `corpus/corpuslib.py`

*Do not edit. `python3 corpus/build.py --schema` regenerates this from the code the linter actually runs, so the document cannot drift from the rules. Rationale lives in `corpus/PLAN.md`.*

## Enumerations

- **status** — `DEFINITION` · `THM` · `PROVED` · `MEASURED` · `DERIV` · `CONJ` · `OPEN`
- **standing** — `LIVE` · `SUPERSEDED` · `REFUTED` · `TERMINAL` · `UNVERIFIED`
- **formula kind** — `DEFINITION` · `IDENTITY` · `EQUATION` · `INEQUALITY` · `RECURRENCE` · `ASYMPTOTIC` · `GENERATING-FUNCTION`
- **definition quality** — `FORMAL` · `WORKING` · `INFERRED`
- **bridge type** — `ISOMORPHISM` · `SPECIALIZATION` · `SHARED-MECHANISM` · `ANALOGY`
- **literature verdict** — `FOUND` · `NOT-FOUND` · `PARTIAL` · `MIXED`

## Required at write time

- **bridge** — `type`, `domains`, `provenance`
- **chain** — `title`, `file`, `date`, `target`, `source`
- **chain_step** — `chain`, `label`, `statement`, `kind`, `source`
- **claim** — `statement`, `status`, `standing`, `domains`, `provenance`, `verified_how`, `read_depth`
- **concept** — `name`
- **domain** — `name`
- **formula** — `expr`, `kind`, `status`, `standing`, `holds_when`, `symbols`, `provenance`, `verified_how`, `read_depth`
- **literature** — `about`, `scope`, `verdict`, `as_of`, `provenance`
- **object** — `signature`, `defined_at`, `definition_quality`
- **question** — `asks`
- **regime** — `name`, `params`
- **step** — `from`, `to`, `via`, `provenance`, `standing`
- **topic** — `name`, `gloss`

Everything else is enrichment, added in the sweeps.

## Edges

- **deductive** (carry their own provenance and standing) — `bounds` · `contradicts` · `derives-from` · `equivalent-to` · `generalizes` · `implies` · `limit-of` · `refines` · `specializes` · `substitutes-into` · `supersedes`
- **organisational** (filing, not reasoning) — `about` · `kin` · `lives-in` · `states` · `uses`

A support edge onto a node whose standing is `REFUTED` / `SUPERSEDED` / `TERMINAL` / `UNVERIFIED` is refused.

## Limits

- statement ≤ 400 chars, ≤ 3 sentences
- near-duplicate threshold 0.72 (Jaccard)
- registry budgets — concepts 175, domains 12, formulas 1300, objects 80, regimes 15
