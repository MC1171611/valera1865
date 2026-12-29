from flag import *
g=greek('MR');d,iss=draft('a/MR.txt',g);F=flags(d,g,'full')
print('ISSUES',*iss,sep='\n');print('REBUILD',rebuild(d,usfm('/home/claude/valera1865/USFM/42MRKESrv1865.SFM')),len(d))
print('rows',sum(map(len,d.values())),'greek',sum(len(g[k]) for k in d))
for k,v in F.items():
    for i,w,num,c,b_,h,s_ in v: print(k,w,num,'A:',d[k][c][0] if c is not None else None,'| B:',d[k][b_][0])
print('MATTHEW PRACTICE')
s=sheet('/home/claude/valera1865/docs/strongs/RV1865.wpl.xlsx')
cl=lambda t:re.sub(r'[^\wáéíóúñü ]','',re.sub(r'\\\w+\*?','',t)).lower().strip()
P=collections.defaultdict(C);W=collections.defaultdict(C)
for rows in s.values():
    for t,n,_ in rows: P[cl(t)][tuple(n)]+=1
for k,rows in d.items():
    for r in rows:
        p=P.get(cl(r[0]))
        if p and tuple(r[1]) not in p: print(k,r[0],r[1],p.most_common(3))
print('WJ',[(k,' '.join(r[0] for r in v if r[3])) for k,v in d.items() if any(r[3] for r in v)])
