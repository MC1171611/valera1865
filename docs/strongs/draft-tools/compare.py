from flag import *
g=greek('MT');d,_=draft('a/MT.txt',g);F=flags(d,g,'test')
s=sheet('/home/claude/valera1865/docs/strongs/RV1865.wpl.xlsx')
nk=lambda t:re.sub(r'\\\w+\*?','',t).split()
tot=diff=0;nm=0;D=[]
for k in d:
    def segs(rows):
        out=[];p=0
        for r in rows:
            w=nk(r[0]);out.append((p,p+len(w),r));p+=len(w)
        return out,p
    A,pa=segs(d[k]);B,pb=segs(s[k])
    if pa!=pb: print('TEXT',k,pa,pb)
    ba={x[1] for x in A}&{x[1] for x in B};st0=0
    for e in sorted(ba):
        a=[x[2] for x in A if st0<=x[0]<e];b=[x[2] for x in B if st0<=x[0]<e]
        na=C(n for r in a for n in r[1]);nb=C(n for r in b for n in r[1]);tot+=1
        nm+=len(a)==len(b)
        if na!=nb:
            fl=any(r[2] for r in a) or any(i in r[4] for i,*_ in F.get(k,[]) for r in a)
            D.append((k,' | '.join(f"{r[0]} {r[1]}" for r in a),' | '.join(f"{r[0]} {r[1]}" for r in b),fl))
        w1={r[3] for r in a if r[1]};w2={r[2] for r in b if r[1]}
        if w1!=w2: print('WJ',k,[r[0] for r in a],w1,w2)
        st0=e
print(tot,'segments; same split',nm,'; differing',len(D),'; flags',sum(map(len,F.values())))
for x in D: print(*x,sep='  ## ')
print('FLAGS');
for k,v in F.items():
    for i,w,num,c,b_,h,s_ in v: print(k,w,num,'A:',d[k][c][0] if c is not None else None,'| B:',d[k][b_][0])
