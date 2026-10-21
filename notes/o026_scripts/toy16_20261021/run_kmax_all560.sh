#!/bin/bash -e
# triple bound at p = 114689 on all 560 triples, no symmetry reduction (cross-check of the orbit computation)
python3 -c "
import itertools
for t in itertools.combinations(range(16),3): print(*t)" | while read a b c; do ./toy16_triple_bound 114689 75390 $a $b $c; done > kmax_114689_all560.txt
echo done >> kmax_114689_all560.txt
