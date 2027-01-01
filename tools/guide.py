#!/usr/bin/env python3
"""Small editor for the guide. Run from the repo root. Nothing here prints whole files.

  find  WORDS               ids whose name or text holds all words
  show  ID                  one step: text, drive, trigger, neighbours
  set   ID FIELD JSON       change one field ("null" removes it)     set story12-prologue bt '"Now"'
  add   ID FIELD "TEXT" [N] put a line into a list field (how, av ...) at place N (from 0), else at the end
  text  ID OLD NEW          replace words inside one step (must occur once)
  move  ID DRIVE [AFTER]    put a stop into another drive; without AFTER it goes where it costs the least way
  drive N                   the stops of a drive, in order
  check                     files, order of triggers, duplicates
  bump                      new version text in version.json, sync.js and route.json (always last)
"""
import json,sys,math,re,datetime
L=lambda f:json.load(open(f+'.json',encoding='utf8'))
def W(f,o): json.dump(o,open(f+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
I,P,R,O=L('items'),L('pins'),L('route'),L('order');DI={i['id']:i for i in I};DP={p['id']:p for p in P}
def rec(k):
    if k in DI: return 'items',DI[k]
    if k in DP: return 'pins',DP[k]
    sys.exit('no such id: '+k)
save=lambda w:W(w,I if w=='items' else P)
def xy(k):
    o=DP.get(k) or R['stops'].get(k);return (o['x'],o['y']) if o and o.get('x') is not None else None
def where(k): return next((n for n,s in R['seq'].items() if k in s),None)
def trig(k):
    o=DP.get(k) or R['stops'].get(k) or {};return ([o['af']] if o.get('af') else [])+(o.get('all') or [])
def check():
    bad=[];at={};i=0
    for n in sorted(R['seq'],key=int):
        for k in R['seq'][n]:
            if k[0]=='@': continue
            if k in at: bad.append(f'{k} is in two places')
            if k not in DI and k not in DP: bad.append(f'{k} has no text')
            i+=1;at[k]=(int(n),i)
    for k in at:
        for a in trig(k):
            if a in at and at[a][1]>at[k][1]: bad.append(f'{k} (drive {at[k][0]}) comes before its trigger {a} (drive {at[a][0]})')
        d=(DI.get(k) or {}).get('due')
        if d is not None and at[k][0]>d+1: bad.append(f'{k} is planned at {at[k][0]}, its door closes at {d}')
    for t in R['trips']:
        if [k for k in t['ids'] if k not in at]: bad.append(f"trip {t['id']} has a stop that is not in a drive")
    v={L('version')['v'],R['v'],re.search(r"VER='([^']*)'",open('sync.js').read())[1]}
    if len(v)>1: bad.append('version texts differ: run bump')
    print('\n'.join(bad) if bad else f'ok: {len(at)} stops, {len(I)} texts')
def main(a):
    c=a[0] if a else ''
    if c=='find':
        for k,o in {**DP,**DI}.items():
            t=json.dumps(o,ensure_ascii=False).lower()
            if all(w.lower() in t for w in ' '.join(a[1:]).split()): print(k,'|',o.get('t') if k in DI else o['n'],'| drive',where(k) or (O.index(k) if k in O else '-'))
    elif c=='show':
        w,o=rec(a[1]);n=where(a[1]);print(w,json.dumps(o,ensure_ascii=False,indent=1));print('drive',n or (O.index(a[1]) if a[1] in O else None),'trigger',trig(a[1]),'stop',R['stops'].get(a[1]))
        if n: s=R['seq'][n];i=s.index(a[1]);print('neighbours',s[max(0,i-2):i+3])
    elif c=='set':
        w,o=rec(a[1]);v=json.loads(a[3]);o.pop(a[2],None) if v is None else o.__setitem__(a[2],v);save(w);print('done')
    elif c=='add':
        w,o=rec(a[1]);l=o.setdefault(a[2],[]);l.insert(int(a[4]) if len(a)>4 else len(l),a[3]);save(w);print(l)
    elif c=='text':
        w,o=rec(a[1]);t=json.dumps(o,ensure_ascii=False);x,y=(json.dumps(q,ensure_ascii=False)[1:-1] for q in a[2:4]);assert t.count(x)==1,f'found {t.count(x)} times'
        n=json.loads(t.replace(x,y));o.clear();o.update(n);save(w);print('done')
    elif c=='move':
        k,n=a[1],a[2];old=where(k);s=R['seq'].setdefault(n,[]);p=xy(k)
        if old:
            R['seq'][old].remove(k)
            for t in R['trips']:
                if k in t['ids']: t['ids'].remove(k)
        if len(a)>3: i=s.index(a[3])+1
        else:
            g=next(l for l in R['legs'] if l['n']==int(n));q=[(tuple(g['a'][:2]),0)];tr=0
            for j,e in enumerate(s):
                if e[0]=='@': tr=e!='@back';continue
                if not tr and xy(e): q.append((xy(e),j+1))
            q.append((tuple(g['b'][:2]),len(s)));d=math.dist;i=min(range(len(q)-1),key=lambda z:d(q[z][0],p)+d(p,q[z+1][0])-d(q[z][0],q[z+1][0]));i=q[i][1]
        s.insert(i,k)
        for o in (DP.get(k),R['stops'].get(k)):
            if o is not None:
                o['l']=int(n);o.pop('t',None)
                if 'lo' in o: o['lo']=min(o['lo'],int(n))
        w=R['win'].get(k)
        if w and not any(x<=int(n)<=y for x,y in w): w.append([int(n),int(n)])
        W('route',R);W('pins',P);print('now in drive',n,'between',s[max(0,i-1):i+2]);check()
    elif c=='drive': print('\n'.join(f"{k} | {(DP.get(k) or {}).get('n') or (DI.get(k) or {}).get('t','')}" for k in R['seq'].get(a[1],[])))
    elif c=='check': check()
    elif c=='bump':
        v=a[1] if len(a)>1 else datetime.datetime.now().strftime('%-d %b %Y, %H:%M');R['v']=v;W('route',R);W('version',{'v':v});t=open('sync.js').read();open('sync.js','w').write(re.sub(r"VER='[^']*'",f"VER='{v}'",t,count=1));print(v);check()
    else: print(__doc__)
main(sys.argv[1:])
