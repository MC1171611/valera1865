from base import *
MT=rob('MT')
SKIP={1510,3956,1520,1417,3762,243,3650,1427,2400,302,3588}
NAMES={2424,2491,4074,1138,1056,2264,2474,3137,2414}
pos=collections.defaultdict(collections.Counter)
for v in MT.values():
    for a,b,p in v: pos[b][p.split('-')[0]]+=1
C=collections.Counter(n for r in R for n in r[3])
SEL=[]
for n,k in C.most_common():
    P=pos[n].most_common(1)[0][0] if pos[n] else '?'
    if n in SKIP or n in NAMES: continue
    if P in('N','V','A','HEB') or n in(2036,4483): SEL.append(n)
    if len(SEL)==100: break
if __name__=='__main__':
    print(len(SEL),SEL[-8:])
    SW=set('a al de del el la los las lo le les y e se me te os nos mi mis su sus tu tus un una que por en con para como cuando él ellos no oh'.split())
    RV=collections.Counter()
    for v in MT.values():
        for w in v: RV[w[1]]+=1
    for n in SEL:
        g=collections.Counter(clean(r[2]).lower() for r in R if n in r[3])
        # flag double-tagged
        t=collections.Counter((r[0],r[1]) for r in R if n in r[3]); rb={k:sum(w[1]==n for w in v) for k,v in MT.items()}
        dif=[f'{c}:{v} {x}/{rb.get((c,v),0)}' for (c,v),x in t.items() if x!=rb.get((c,v),0)]+[f'{c}:{v} 0/{x}' for (c,v),x in rb.items() if x and (c,v) not in t]
        print(f'\n## {n} {S[n]["g"]} {S[n]["t"]} tag{C[n]} rob{RV[n]} DIF {dif[:14]}\n  DEF {S[n]["der"]} {S[n]["d"]} KJV {S[n]["k"]}')
        print('  ','; '.join(f'{a} {b}' for a,b in g.most_common()))
