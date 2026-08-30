import itertools, sys
sys.path.insert(0, "experiments")
from s003_verify import triples_data, foldv, span_has, load32, censusN

def family(S, h):
    mv = [0]*(h//2)
    for s in S: mv[s % (h//2)] += 1
    n1 = sum(1 for v in mv if v == 1)
    return "spine" if n1 == 0 else ("Atype" if n1 == 2 else f"C({n1})")

from collections import defaultdict
for h, mems in ((32, load32()),):
    kap = h.bit_length()-1
    tab = defaultdict(int)
    for S in mems:
        cols, Q, gamma, c, K = triples_data(list(S), h)
        fg = foldv(gamma, h); ftop = foldv(K[kap-1], h)
        fam = family(S, h)
        if fg == ftop:
            tab[(fam, "= K_top")] += 1
        else:
            d = fg ^ ftop
            # is the difference fold K^{(kappa-2)}? or in span of lower K's?
            if d == foldv(K[kap-2], h):
                tab[(fam, "+K_{top-1}")] += 1
            elif span_has([foldv(K[j], h) for j in range(1, kap-1)], d):
                tab[(fam, "in lower span")] += 1
            else:
                tab[(fam, "other")] += 1
    print(dict(tab))
