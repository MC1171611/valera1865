from lib import *
import sys
code,f,chs=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
g=greek(code);u=usfm('/home/claude/valera1865/USFM/'+f)
for k in u:
    if k[0] in chs:
        print(f"{k[0]}:{k[1]} {u[k]}")
        print('   '+' '.join(f"{i}{v}:{w}{'' if n in (3588,2532,846,1161,1473,4771) else '/'+str(n)}" for i,(w,n,p,v) in enumerate(g[k],1)))
