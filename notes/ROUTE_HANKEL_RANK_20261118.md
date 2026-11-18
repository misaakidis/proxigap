# The Hankel rank does not add under the fold

*2026-11-18. Harness `experiments/o026zzt_hankel_rank.py` (PASS, under a second).*

For sequences of length `N = 2^n`, `N ≥ 2`, the key-equation Hankel has `N/2` rows and `N/2 + 1` columns, with entry `(i, j)` equal to `s_{i+j}`. The corner is the last symbol. A syndrome pair `(a, b)` stacks the two Hankel matrices into `H_N(a, b)`. The sector syndromes are the even and the odd subsequences, and `H_{N/2}` is the same stack on each pair. Length 1 is the `1 × 1` matrix.

`[X]` The identity `rank H_N = rank H_{N/2}(even) + rank H_{N/2}(odd)` is false at `N = 2`. For `a = (0, 0)` and `b = (1, 1)`,

```
H_2 = | 0  0 |    rank 1,
      | 1  1 |

H_1(even) = | 0 |    rank 1,
            | 1 |

H_1(odd)  = | 0 |    rank 1.
            | 1 |
```

`1 ≠ 1 + 1`. This is the lexicographically first counterexample with entries in `{0, 1}`. The same constant syndrome has ranks `1, 1, 1` at `N = 4, 8, 16`. The upstairs matrix has two columns and rank 1. Each sector matrix has one column and rank 1. A rank defect upstairs is not a rank defect of either sector Hankel matrix, so the corank does not add under the fold and the induction does not land on section 42. The structured claim does not follow. The prize is not proved.
