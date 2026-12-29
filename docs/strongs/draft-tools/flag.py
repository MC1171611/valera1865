from b import *
def flags(d,g,model):
    a,b=pickle.load(open(model+'.pkl','rb'))
    out={}
    for k,rows in d.items():
        G=g[k]; toks=[];own=[]
        for r,row in enumerate(rows):
            if not row[4] and row[0].startswith('\\add'): continue
            for w in clean(row[0]): toks.append(st(w));own.append(r)
        n=len(toks);m=len(G)
        S=[[ (a.get((G[i][1],y),1e-7)*b.get((y,G[i][1]),1e-7))**.5*math.exp(-3*abs(i/m-j/n)) for j,y in enumerate(toks)] for i in range(m)]
        cur={i-1:r for r,row in enumerate(rows) for i in row[4]}
        for i in range(m):
            sc=collections.defaultdict(float)
            for j in range(n): sc[own[j]]=max(sc[own[j]],S[i][j])
            if not sc: continue
            best=max(sc,key=sc.get); c=cur.get(i)
            here=sc.get(c,1e-7) if c is not None else 1e-7
            o=max((S[x][j] for x in range(m) if x!=i and G[x][1]!=G[i][1] for j in range(n) if own[j]==best),default=0)
            if G[i][1]!=3588 and best!=c and sc[best]>o and sc[best]/max(here,1e-7)>=3: out.setdefault(k,[]).append((i+1,G[i][0],G[i][1],c,best,here,sc[best]))
    return out
