from mk import *
nz=lambda t:' '.join(clean(t))
M=collections.defaultdict(set)
for rs in mat.values():
  for r in rs:
    M[tuple(x for x in r[1] if x!=3588)].add(nz(r[0]))
O=collections.defaultdict(lambda:collections.defaultdict(list))
for k,rs in d.items():
  for r in rs:
    n=tuple(x for x in r[1] if x!=3588)
    if n and nz(r[0]) not in M[n]: O[n][nz(r[0])].append(f"{k[0]}:{k[1]}")
gl=lambda x:(D.get('G%s'%x,{}).get('strongs_def') or '?').strip()[:38]
for n in sorted(O):
  print('+'.join(map(str,n)),'|',' + '.join(gl(x) for x in n) if len(n)<3 else '','|','; '.join(w+' '+v[0]+(f'(x{len(v)})' if len(v)>1 else '') for w,v in O[n].items()))
