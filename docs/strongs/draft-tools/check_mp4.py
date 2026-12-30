from mk import *
PR={1519,1722,1909,4314,1537,575,1223,3326,3844,4012,5259,2596,5228,4253,473,4862}
CJ={2532,1161,1063,3767,235,3754,2443,1437,1487,2228,3761,3366,3777,5119}
SK=PR|CJ|{3588}
n=0
for k,rs in d.items():
  gs=g[k];num={i:x for r in rs for i,x in zip(r[4],r[1])} if all(len(r[4])==len(r[1]) for r in rs) else None
  seq=[i for r in rs for i in r[4] if i]
  num=dict(zip(range(1,len(gs)+1),[t[1] for t in gs]))
  pos={}
  for q,i in enumerate(seq): pos.setdefault(i,q)
  row={i:a for a,r in enumerate(rs) for i in r[4] if i}
  # preposition must be followed by its object
  for i in seq:
    if num[i] in PR:
      j=[x for x in range(i+1,i+6) if x in pos and num[x] not in SK][:3]
      if j and not any(0<=pos[x]-pos[i]<=4 for x in j):
        n+=1;print('PREP',f"{k[0]}:{k[1]}",rs[row[i]][0],num[i],'| obj',[rs[row[x]][0] for x in j])
  cj=[i for i in seq if num[i] in CJ]
  for a,b in zip(cj,cj[1:]):
    if a>b and not(b+1==a or row[a]==row[b]): n+=1;print('CONJ',f"{k[0]}:{k[1]}",rs[row[a]][0],num[a],a,'>',rs[row[b]][0],num[b],b)
  # function word far from both Greek neighbours
  for i in seq:
    if num[i] in (846,3588,1473,4771,3778,3956,1438,1565,3739,5101,5100,302,3361,3756):
      nb=[pos[x] for x in range(i-2,i+3) if x!=i and x in pos]
      if nb and min(abs(pos[i]-q) for q in nb)>3: n+=1;print('FAR',f"{k[0]}:{k[1]}",rs[row[i]][0],num[i],gs[i-1][0],'nbrs',[rs[row[x]][0] for x in range(i-2,i+3) if x!=i and x in row])
print(n)
