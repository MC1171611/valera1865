from mk import *
A=pickle.load(open('m0.pkl','rb'));B=pickle.load(open('m1.pkl','rb'))
T=collections.defaultdict(C);TW=C();Nn=C()
for V in (mat,d):
  for rs in V.values():
    for r in rs:
      ws=set(W(r[0]))
      for x in r[1]:
        Nn[x]+=1
        for w in ws:T[x][w]+=1
      for w in ws:TW[w]+=1
def ind(ws,x): return max([(A.get((x,w),1e-6)*B.get((w,x),1e-6))**.5 for w in ws] or [1e-6])
def own(ws,x,o): return max([((T[x][w]-o)+.02)/((Nn[x]-o)+1)*((T[x][w]-o)+.02)/((TW[w]-o)+1) for w in ws] or [1e-4])**.5
L=[]
for k,rs in d.items():
  R=[(r,W(r[0])) for r in rs if r[1]]
  for i in range(len(R)):
    for j in range(i+1,len(R)):
      a,wa=R[i];b,wb=R[j]
      for x in a[1]:
        for y in b[1]:
          if x==y or x in b[1] or y in a[1] or not wa or not wb: continue
          gi=math.log(ind(wa,y)*ind(wb,x)/(ind(wa,x)*ind(wb,y)));go=math.log(own(wa,y,0)*own(wb,x,0)/(own(wa,x,1)*own(wb,y,1)))
          if (gi>.7 and go>-1) or go>.7: L.append((max(gi,0)+max(go,0),k,a[0],a[1],b[0],b[1],lm(x),lm(y),round(gi,1),round(go,1)))
L.sort(key=lambda t:-t[0]);print(len(L))
for l in L: print(f"{l[1][0]}:{l[1][1]}",l[2],l[3],'<>',l[4],l[5],l[6],l[7],l[8],l[9])
