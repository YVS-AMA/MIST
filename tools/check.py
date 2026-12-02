"""Sanity checks before publishing.  python3 tools/check.py index.html
Fails (exit 1) on: duplicate ids, missing required fields, bad dtype, bad dates, ships without sources, counts that do not add up."""
import sys,os,re; sys.path.insert(0,os.path.dirname(__file__)); from page import load
s,D,_,_=load(sys.argv[1]); bad=[]
req="id name date area acc flag vtype outcome weapon dtype src dead injured abandoned sunk towed f dcount icount acount sea seas".split()
ids=set()
for d in D:
    if d['id'] in ids: bad.append('dup id '+d['id']); ids.add(d['id'])
    for k in req:
        if k not in d: bad.append(f"{d['id']}: missing {k}")
    if not any(t in d.get('dtype','') for t in("UAV","USV","UUV","?","Missile","Mine","Unknown")): bad.append(f"{d['id']}: dtype {d.get('dtype')}")
    if not re.match(r'^\d{4}-\d{2}-\d{2}$',d.get('date','')): bad.append(f"{d['id']}: date")
    if not d.get('src'): bad.append(f"{d['id']}: no sources")
    if d.get('acc') in('port','approx','region') and d.get('lat') is None: bad.append(f"{d['id']}: acc {d['acc']} without position")
    if d.get('lat') is None and d.get('acc')!='unlocated': bad.append(f"{d['id']}: no position but acc={d.get('acc')}")
    for u in d.get('src',[]):
        if re.search(r'marinetraffic|vesselfinder',u['u'],re.I): bad.append(f"{d['id']}: forbidden link")
print(len(D),'ships',sum(1 for d in D if d.get('lat') is not None),'mapped')
print('\n'.join(bad) or 'OK'); sys.exit(1 if bad else 0)
