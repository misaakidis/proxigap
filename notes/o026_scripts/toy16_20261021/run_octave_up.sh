#!/bin/bash -e
# pull-backs x -> x^2 of the extremal mu_16 lines to mu_32, same delta (rung doubled); positions j -> 2j, zeta_16^e -> zeta_32^(2e)
./toy16_line_count 114689 32 4 2 2 0 14 0 1 16 0
./toy16_line_count 114689 32 6 2 2 0 16 0 2 6 0 12 0
./toy16_line_count 114689 32 8 2 2 0 14 0 2 6 0 10 16
echo done
