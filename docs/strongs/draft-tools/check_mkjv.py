from mk import *
F={}
for t,l in {1510:'1488 1498 1511 1526 2070 2071 2075 2076 2077 2252 2258 2277 2468 5600 5607',1473:'1691 1698 1700 2248 2249 2254 2257 3165 3427 3450',4771:'4571 4671 4675 5209 5210 5213 5216',3778:'5023 5024 5025 5026 5124 5125 5126 5127 5128 5129 5130'}.items():
  for x in l.split(): F[int(x)]=t
K=collections.defaultdict(lambda:collections.defaultdict(list))
raw=open('src/kjvmar.json',encoding='utf-8').read()
n=0
for m in re.finditer(r'"Mar\|(\d+)\|(\d+)":\{"en":"(.*?)","bg"',raw,re.S):
    r=(int(m[1]),int(m[2]));n+=1
    for t,q in re.findall(r'([^\[\]]*)((?:\[G\d+\])+)',m[3]):
      for x in re.findall(r'G(\d+)',q): K[r][F.get(int(x),int(x))].append(t.strip())
print('verses',n,[k for k in d if k not in K])
sk={3588,846,1473,4771,1510,3778,2532,1161}
P=collections.defaultdict(list)
for k,rs in d.items():
  u=C(x for r in rs for x in r[1])
  a=[x for x in K[k] if x not in u and x not in sk];b=[x for x in u if x not in K[k] and x not in sk]
  for x in a:P['K',x].append(f"{k[0]}:{k[1]} {'/'.join(K[k][x])}")
  if a:
    for x in b:P['O',x].append(f"{k[0]}:{k[1]} {'/'.join(r[0] for r in rs if x in r[1])}")
for k in sorted(P): print(*k,lm(k[1]),len(P[k]),'; '.join(P[k][:14]))
