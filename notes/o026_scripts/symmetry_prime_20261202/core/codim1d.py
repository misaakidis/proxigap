exec(open("codim1.py").read().split("rng=random.Random(2)")[0])
rng=random.Random(4)
found=0; tries=0
while found<3 and tries<400:
    tries+=1
    ch=rng.sample(pats,7); s0,s1,_=forced_line(ch,rng)
    bad=[]
    for E,f in pats:
        a0,a1=row(f,s0,0),row(f,s0,1); b0,b1=row(f,s1,0),row(f,s1,1)
        if (b0 or b1) and (a0*b1-a1*b0)%p==0: bad.append(E)
    if len(bad)>7:
        found+=1; forced={E for E,_ in ch}
        extra=[E for E in bad if E not in forced]
        print(f"try {tries}: {len(bad)} bad")
        print("  forced:",sorted(forced))
        for E in extra:
            ov=max(len(set(E)&set(F)) for F in forced)
            print("  extra",E,"max overlap with a forced pattern:",ov, " union with that one:",
                  sorted(set(E)|set(max(forced,key=lambda F:len(set(E)&set(F))))))
print("rate of extras:",found,"/",tries)
