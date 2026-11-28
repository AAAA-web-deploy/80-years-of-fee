from pathlib import Path
from html.parser import HTMLParser
import re, json, subprocess, shutil
root=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
    def __init__(self): super().__init__(); self.refs=[]; self.ids=[]; self.fragments=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        for k in ('src','href'):
            v=a.get(k,'')
            if v.startswith('#'):self.fragments.append(v[1:])
            elif v and not v.startswith(('https:','http:','data:','mailto:')):self.refs.append(v)
p=Parser();p.feed((root/'index.html').read_text(encoding='utf-8')); refs=p.refs+re.findall(r"url\(['\"]?([^'\")]+)", (root/'styles.css').read_text(encoding='utf-8'))
missing=[r for r in refs if not (root/r).is_file()];bad_fragments=[r for r in p.fragments if r not in p.ids];assert not missing,missing;assert not bad_fragments,bad_fragments;assert len(set(p.ids))==len(p.ids)
node=shutil.which('node')
if node:
    for f in ('app.js','config.js'):subprocess.run([node,'--check',str(root/f)],check=True)
print(json.dumps({'local_references_checked':len(set(refs)),'missing':missing,'broken_fragments':bad_fragments,'unique_ids':True,'node_syntax_checked':bool(node)},indent=2))
