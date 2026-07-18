# Experimental: per-rung Curve certificate packet

*2026-07-18. **Not** rs-mca authority — proposed extension for maintainers
to promote into the v12 Hankel grammar (`towards-prize.md` §4 /
`scripts/aperiodic_eliminant_schema.json`). Status: [OPEN] experimental.*

## Purpose

A Descent Certificate assembly (roadmap §3) needs one machine-checkable
object per rung: the Curve / S-sector census at level \(n/2\), plus the
even/interleaved half-level pointer. This note proposes a JSON packet
that **extends** the aperiodic-Hankel schema without replacing it —
`removed_ledgers` may list a rung curve certificate the way it lists
tangent/quotient ledgers today.

## Proposed schema fragment

```text
schema_version = "descent-rung-curve-v0"   # experimental; not v12
```

Required fields:

| field | type | meaning |
|---|---|---|
| `rung_level` | int | parent \(n\) (power of two) |
| `half_level` | int | \(n/2\) |
| `word_class` | string | `even_fiber` / `even` / `two_word` / `arbitrary` |
| `threshold` | int | agreement \(a\) at parent level |
| `code_degree` | int | \(m\) (deg \(<m\)) |
| `field` | string | prime as decimal string |
| `v2_p_minus_1` | int | \(v_2(p-1)\) |
| `curve_census` | object | see below |
| `even_or_interleaved` | object | half-level census summary |
| `replay` | object | script path + content hash |
| `claim_strength` | enum | `exhaustive` / `subsampled` / `analytic` |
| `roadmap_ref` | string | e.g. `notes/descent_certificate_roadmap.md` |

`curve_census`:

```json
{
  "size": 0,
  "method": "5-subset-sign-enumerator",
  "exhaustive": true,
  "enumerator_scope": "m<=5 (deg q1 <= 1)",
  "annealed_proxy": 1.46e-3,
  "regime": "subcritical"
}
```

`even_or_interleaved`:

```json
{
  "half_threshold": 6,
  "half_dimension": 3,
  "size": 1,
  "method": "direct_subset_or_descent"
}
```

`replay`:

```json
{
  "script": "notes/verify_rung_curve.py",
  "sha256": "<hex of script bytes>",
  "argv": ["193", "12"],
  "wall_seconds": 260
}
```

**Relation to v12.** A future v12 packet may set
`removed_ledgers: [{ "name": "descent_rung_curve", "numerator": <size>,
"certificate_ref": "<this packet id>" }]` once maintainers accept the
schema. Until then, these packets live only under `notes/` and must not
be cited as Paper D certificates.

## Worked example: rung 64→32 at \(p=193\), \(a=12\)

Source: `verify_rung_curve.py` P2 [FACT-C] — \(\Lambda_{12}(64,5)=1+0=1\)
(even sector = level-32 census at \(a'=6\) gives 1; curve empty), ~260s.
Script hash below is of the tree file at commit time of this note.

```json
{
  "schema_version": "descent-rung-curve-v0",
  "rung_level": 64,
  "half_level": 32,
  "word_class": "even_fiber",
  "threshold": 12,
  "code_degree": 5,
  "field": "193",
  "v2_p_minus_1": 6,
  "curve_census": {
    "size": 0,
    "method": "5-subset-sign-enumerator",
    "exhaustive": true,
    "enumerator_scope": "m<=5 (deg q1 <= 1)",
    "configs_checked": 6417520,
    "annealed_proxy_note": "subcritical relative to C(64,12)/p^7",
    "regime": "subcritical"
  },
  "even_or_interleaved": {
    "half_threshold": 6,
    "half_dimension": 3,
    "size": 1,
    "method": "direct_subset_interpolation"
  },
  "identity": {
    "statement": "Lambda_12(64,5) = Lambda_6(32,3) + Curve_12(32)",
    "value": "1 = 1 + 0",
    "theorem_ref": "notes/rung_theorem.md Corollary 1"
  },
  "replay": {
    "script": "notes/verify_rung_curve.py",
    "sha256": "0d46575cbe57e9c8fbd40bf269aa5202e93e232abef06919cb1b0b8a164c3a02",
    "argv_mode": "rung 193 12",
    "wall_seconds": 260
  },
  "claim_strength": "exhaustive",
  "roadmap_ref": "notes/descent_certificate_roadmap.md §6",
  "authority": "experimental — not Paper D / not rs-mca v12"
}
```

## Second example pointer: 128→64

`verify_rung128.py` at \(p=257\), \(a=14\): \(\Lambda_{14}(128,5)=0+0=0\),
exhaustive Curve\(_{14}(64)\), wall ~33882s. Same schema; set
`claim_strength: exhaustive` and record the wall-clock honestly (T3
scaling lesson: cost is not flat).

## Maintainer ask

1. Decide whether `descent_rung_curve` belongs in `removed_ledgers` or as
   a sibling packet type.
2. Require `claim_strength` and refuse to merge subsampled packets into
   safe-side \(U(a_0+1)\) without an explicit analytic cover.
3. Keep list / CA / line ledgers separate when attaching rung packets
   (`merge_lemma_CA_line.md`).
