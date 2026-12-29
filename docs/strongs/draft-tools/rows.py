from lib import *
def draft(path,g):
    """-> {(c,v):[(text,[nums],flag,wj)]}, issues"""
    out={};iss=[];wj=False;X={}
    for l in open(path,encoding='utf-8'):
        l=l.strip()
        if not l: continue
        ref,t=l.split(' ',1);k=tuple(map(int,ref.split(':')));rows=[];used=C()
        G=g[k]
        for m in re.finditer(r'\s*([«»])(?=\s|$)|\s*([^=]+?)=([\d.?@]*)(?=\s|$)',t):
            if m[1]: wj=m[1]=='«';continue
            f='?' in m[3]; ids=[] if '@' in m[3] else sorted(int(x) for x in m[3].replace('?','').split('.') if x)
            mm=re.match(r'(\d+)@([\d.]+)$',m[3])
            if mm:
                kk=(k[0],int(mm[1])); jj=[int(x) for x in mm[2].split('.')]
                X.setdefault(kk,C()).update(jj)
                rows.append((m[2].strip(),[g[kk][j-1][1] for j in jj],f,wj,[]));continue
            for i in ids:
                if i>len(G): iss.append((k,'range',m[2],i))
                used[i]+=1
            rows.append((m[2].strip(),[G[i-1][1] for i in ids if i],f or 0 in ids,wj,ids))
        for i in range(1,len(G)+1):
            if used[i]+X.get(k,C())[i]!=1: iss.append((k,'greek unused' if not used[i] else 'greek used twice',i,G[i-1][0],G[i-1][1],G[i-1][3]))
        out[k]=rows
    iss=[x for x in iss if not(x[1]=='greek unused' and X.get(x[0],C())[x[2]]==1)]
    return out,iss
C=collections.Counter
def rebuild(d,u):
    return [(k,' '.join(r[0] for r in d[k]),u[k]) for k in d if ' '.join(r[0] for r in d[k])!=u[k]]
