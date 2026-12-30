from load import *
import json,glob
from lxml import etree
R=load()
F={}
for f in glob.glob('/home/claude/concordancia-rv1865/public/datos/api/formas-*.json'): F.update(json.load(open(f)))
S={}
for e in etree.parse('/home/claude/morphgnt/strongs-dictionary-xml/strongsgreek.xml').iter('entry'):
    g=e.find('greek')
    if g is None: continue
    def tx(x):
        if x is None: return ''
        s=x.text or ''
        for c in x:
            s+={'greek':c.get('unicode') or '','strongsref':('H' if c.get('language')=='HEBREW' else 'G')+(c.get('strongs') or '')}.get(c.tag,c.text or '')+(c.tail or '')
        return re.sub(r'\s+',' ',s).strip()
    S[int(e.get('strongs'))]=dict(g=g.get('unicode'),t=g.get('translit'),der=tx(e.find('strongs_derivation')),d=tx(e.find('strongs_def')),k=tx(e.find('kjv_def')))
def rob(bk):
    t=open(f'/home/claude/byztxt/greektext-textus-receptus/parsed/{bk}.UTR',encoding='latin1').read()
    t=re.sub(r'\|([^|]*)\|([^|]*)\|',r'\2',t)
    o={}
    for m in re.finditer(r'(\d+):(\d+)(.*?)(?=\d+:\d+|\Z)',t,re.S):
        o[(int(m[1]),int(m[2]))]=[(a,int(b),p) for a,b,p in re.findall(r'(\S+)\s+(\d+)(?:\s+\d+)*\s+\{([^}]*)\}',m[3])]
    return o
