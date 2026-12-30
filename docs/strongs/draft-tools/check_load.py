import sys,math,pickle,json,re,collections
sys.path[:0]=['/tmp/w'];C=collections.Counter
import lib
from rows import draft
g=lib.greek('MR');d,iss=draft('/tmp/w/a/ALL.txt',g)
s=open('/tmp/ck/src/dict.js').read();s=s[s.index('{',s.index('strongsGreekDictionary =')):s.rindex('}')+1];D=json.loads(s)
lm=lambda x:D.get('G%s'%x,{}).get('lemma','—')
mat=lib.sheet('/home/claude/valera1865/docs/strongs/RV1865.wpl.xlsx')
import importlib.util
src=open('/tmp/ck/al3.py').read().split("if __name__")[0]
ns={'__name__':'al'};exec(src,ns);clean,st=ns['clean'],ns['st']
W=lambda t:[st(x) for x in clean(t)]
