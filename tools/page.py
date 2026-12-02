"""Read and write the DATA array inside index.html.
python3 tools/page.py summary index.html
Functions: load(path) -> (html, data, start, end); save(path, html, data, start, end)."""
import json,sys
MARK='const DATA = '
def load(path):
    s=open(path,encoding='utf-8').read(); i=s.index(MARK)+len(MARK)
    D,e=json.JSONDecoder().raw_decode(s[i:]); return s,D,i,e
def save(path,s,D,i,e):
    open(path,'w',encoding='utf-8').write(s[:i]+json.dumps(D,ensure_ascii=False)+s[i+e:])
if __name__=='__main__' and sys.argv[1]=='summary':
    s,D,i,e=load(sys.argv[2]); print(len(D),'ships;',sum(1 for d in D if d.get('lat') is not None),'mapped; latest',max(d['date'] for d in D))
