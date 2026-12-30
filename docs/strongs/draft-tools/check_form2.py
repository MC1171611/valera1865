from mk import *
gm=lib.greek('MT')
miss=collections.defaultdict(list);tot=C()
for k,t in gm.items():
  s=C(x for r in mat.get(k,[]) for x in r[1])
  gc=C(x[1] for x in t)
  for a,n,p,v in t:
    if v=='S':continue
    tot[a,n]+=1
    if s[n]<gc[n]: miss[a,n].append((f"{k[0]}:{k[1]}",[x for x in s if s[x]>gc[x]]))
mk=collections.defaultdict(list)
for k,rs in d.items():
  for i,t in enumerate(g[k],1):
    if (t[0],t[1]) in miss: mk[t[0],t[1]].append(f"{k[0]}:{k[1]}")
for f,v in sorted(mk.items()):
  m=[x for x in miss[f] if x[1]]
  if m: print(f,'Mt',len(m),'/',tot[f],m[:4],'| Mk',v[:6],len(v))
