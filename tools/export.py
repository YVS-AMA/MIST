"""Regenerate the CSV and GeoJSON exports from index.html.  python3 tools/export.py index.html outdir"""
import json,csv,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from page import load
s,D,_,_=load(sys.argv[1]); out=sys.argv[2]
cols="sea seas name imo date time area lat lon acc flag vtype dtype weapon dcount dead icount injured acount abandoned sunk towed status notes sources".split()
lab={"Unknown":"Unknown weapon","Mine":"Sea mine","?":"Drone (type not reported)"}
def g(d,c):
    if c=='seas': return '; '.join(d.get('seas',[]))
    if c=='sources': return '; '.join(x['u'] for x in d['src'])
    if c=='status': return {'anchor':'At anchor','way':'Underway','berth':'Moored, berthed or in port'}.get(d.get('st',''),'')
    if c=='dtype': return lab.get(d['dtype'],d['dtype'])
    v=d.get(c); return '' if v is None else v
with open(os.path.join(out,'drone_attacks_merchant_ships.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(cols)
    for d in sorted(D,key=lambda x:x['date'],reverse=True): w.writerow([g(d,c) for c in cols])
feat=[{"type":"Feature","geometry":{"type":"Point","coordinates":[d['lon'],d['lat']]},"properties":{c:g(d,c) for c in cols if c not in('lat','lon')}} for d in D if d.get('lat') is not None]
json.dump({"type":"FeatureCollection","features":feat},open(os.path.join(out,'drone_attacks_merchant_ships.geojson'),'w',encoding='utf-8'),ensure_ascii=False)
