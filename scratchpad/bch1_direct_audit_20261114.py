"""Independent exact audit of selected witnesses from the C search.

Uses subset enumeration, not the C program's polynomial update recurrence.
Also audits the explicit example in smooth-channel section 19.
"""
from itertools import combinations
from pathlib import Path
import json

def coefficient(N,T,j):
    a=[0]*(N//2)
    assert len({t%(N//2) for t in T})==len(T)
    for S in combinations(T,j):
        e=sum(S)%N
        a[e%(N//2)]+=1 if e<N//2 else -1
    return a

def dense_coefficient(N,T,j):
    """Fresh full product, independent of the remove/reinsert update in C."""
    d=N//2
    assert len({t%d for t in T})==len(T)
    e=[[0]*d for _ in range(j+1)];e[0][0]=1
    for a in T:
        for k in range(j,0,-1):
            for i,c in enumerate(e[k-1]):
                b=(i+a)%N;e[k][b%d]+=c if b<d else -c
    return e[j]

def energy(a,parity):
    return sum(x*x for x in a[parity::2])

if __name__=='__main__':
    for name in ('lex','energy','carry'):
        p=Path(__file__).with_name(f'bch1_direct_search_20261114_{name}.jsonl')
        for line in p.read_text().splitlines():
            row=json.loads(line)
            if 'N' not in row:continue
            N=row['N']
            method=dense_coefficient if len(row['min_T'])>20 else coefficient
            a=method(N,row['min_T'],row['min_j'])
            assert sum(x*x for x in a)==row['minimum_energy']>0
            if name=='carry':assert all(c%2==0 for c in a)
            if row['rescue_T']:
                method=dense_coefficient if len(row['rescue_T'])>20 else coefficient
                b=method(N,row['rescue_T'],row['rescue_j'])
                EU,EV=energy(b,0),energy(b,1)
                assert (EU==0)!=(EV==0)
                assert EU+EV==row['rescue_energy']
                print(json.dumps(dict(mode=name,N=N,j=row['rescue_j'],
                                     U_energy=EU,V_energy=EV,
                                     coefficient=b)))

    # The section 19 witness does not cancel either block as printed.
    old=coefficient(32,[0,3,8,12,13,22,23,31],2)
    assert old==[-1,0,2,3,0,-2,-2,0,1,-2,-1,2,2,2,-1,-1]
    assert energy(old,0)>0 and energy(old,1)>0
    print(json.dumps(dict(test='section19_example',U_energy=energy(old,0),
                         V_energy=energy(old,1))))
    corrected=coefficient(16,[0,4,3,9],2)
    assert energy(corrected,0)==0 and energy(corrected,1)>0
    print(json.dumps(dict(test='replacement_example',N=16,T=[0,4,3,9],j=2,
                         coefficient=corrected)))
