import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a2_second_moment as M
# gas-alive control (out of phase p=97): the second moment is nonzero and characterizable.
M.run(16,5,8,97,nsamp=2000,seed=3)
