from local_inputs import required_dir
import json, os, re, zipfile, hashlib, html
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parent.parent
PACK = required_dir('SERAPH_MODS_DIR')
OUT = ROOT / 'docs' / 'mods' / 'entries'
OUT.mkdir(parents=True, exist_ok=True)

def clean(s):
    return re.sub(r'\s+', ' ', str('' if s is None else s)).strip()
def cell(s):
    return clean(s).replace('|', r'\|').replace('<', '&lt;').replace('>', '&gt;') or '未声明'
def parse(raw):
    try:
        text = raw.decode('utf-8-sig')
        try: return json.loads(text)
        except ValueError:
            # Some mod manifests permit trailing commas. Only remove commas outside strings.
            result=[]; quoted=False; escaped=False
            for i, ch in enumerate(text):
                if quoted:
                    result.append(ch)
                    if escaped: escaped=False
                    elif ch == chr(92): escaped=True
                    elif ch == chr(34): quoted=False
                elif ch == chr(34): quoted=True; result.append(ch)
                elif ch == ',' and text[i+1:].lstrip().startswith(('}', ']')): continue
                else: result.append(ch)
            return json.loads(''.join(result))
    except (ValueError, UnicodeError): return {}
def load_item(path):
    if path.is_dir():
        files = [p for p in path.rglob('*') if p.is_file()]
        metadata = next((p for p in files if p.name.lower() == 'modinfo.json'), None)
        data = parse(metadata.read_bytes()) if metadata else {}
        readme = next((p for p in files if re.match(r'^readme(?:[._-]|$)', p.name, re.I) and p.stat().st_size < 100000), None)
        note = readme.read_text(encoding='utf-8-sig', errors='replace') if readme else ''
    else:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            info = next((n for n in names if n.lower().strip('/') == 'modinfo.json'), None)
            data = parse(z.read(info)) if info else {}
            readme = next((n for n in names if '/' not in n.strip('/') and re.match(r'^readme(?:[._-]|$)', n, re.I) and z.getinfo(n).file_size < 100000), None)
            note = z.read(readme).decode('utf-8-sig', errors='replace') if readme else ''
    return {str(k).lower():v for k,v in data.items()}, note

def safe_text(s):
    s = s.replace('\x00', '')
    return s[:12000].strip()

entries=[]
for path in sorted(PACK.iterdir(), key=lambda x: x.name.casefold()):
    if not path.is_dir() and path.suffix.lower() != '.zip': continue
    try: d,note=load_item(path)
    except (OSError, zipfile.BadZipFile): d,note={},''
    ident=clean(d.get('modid')) or path.stem
    slug=re.sub(r'[^a-z0-9-]+','-',ident.lower()).strip('-') or hashlib.sha256(path.name.encode()).hexdigest()[:12]
    name=clean(d.get('name')) or path.stem
    entries.append({'slug':slug,'name':name,'id':ident,'version':clean(d.get('version')) or '未声明','file':path.name,
                    'side':{'client':'客户端','server':'服务端','universal':'通用'}.get(clean(d.get('side')).lower(),'未单独声明'),
                    'dependencies':{k:clean(v) for k,v in d.get('dependencies',{}).items()}})
# A directory may contain outdated copies with the same mod ID. Publish only
# the highest declared version, keeping stable links keyed by that ID.
latest={}
for entry in entries:
    key=entry['id'].casefold()
    version=lambda e:tuple(int(n) for n in re.findall(r'\d+',e['version']))
    if key not in latest or version(entry)>version(latest[key]):
        latest[key]=entry
entries=list(latest.values())
# This client-only single-player helper is intentionally outside the public pack catalogue.
entries=[entry for entry in entries if entry['id'].casefold() != 'buildwrightserver']
index=['# 整合包模组图鉴','',f'本地快照共收录 **{len(entries)}** 个安装包或模组目录。每个条目记录包内声明，点击查看详细信息；清单不代表服务器当前运行状态。','', '| 名称 | 模组 ID | 版本 |', '| --- | --- | --- |']
for e in sorted(entries,key=lambda e:e['name'].casefold()): index.append('| [{}](/mods/entries/{}) | `{}` | {} |'.format(cell(e['name']),e['slug'],cell(e['id']),cell(e['version'])))
(ROOT/'scripts/inventory-manifest.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
from site_catalogue import main as refresh_catalogue
refresh_catalogue()

class TextHTML(HTMLParser):
    def __init__(self): super().__init__(); self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag=='br': self.parts.append('\n')
        elif tag in ('p','div'): self.parts.append('\n\n')
        elif tag=='strong': self.parts.append('**')
    def handle_endtag(self,tag):
        if tag=='strong': self.parts.append('**')
        elif tag in ('p','div'): self.parts.append('\n\n')
    def handle_data(self,data):
        self.parts.append(data)
survival=next(e for e in entries if e['id']=='vsslssmod')
package=PACK/survival['file']
prefix='assets/vsslssmod/config/handbook/'
langfile='assets/vsslssmod/lang/zh-cn.json'
if package.is_dir():
    langs=json.loads((package/langfile).read_text(encoding='utf-8-sig'))
    handbook=[json.loads(p.read_text(encoding='utf-8-sig')) for p in sorted((package/prefix).glob('*.json'))]
else:
    with zipfile.ZipFile(package) as archive:
        langs=json.loads(archive.read(langfile).decode('utf-8-sig'))
        handbook=[json.loads(archive.read(n).decode('utf-8-sig')) for n in sorted(archive.namelist()) if n.startswith(prefix) and n.endswith('.json')]
survival_version=survival['version']
chapters=['# 生存模拟游戏内手册','', f'生存模拟 {survival_version} 中文游戏内手册。按 H 搜索章节标题或物品名称即可查看配方。','']
from public_content import pack_handbook
versions = {e['slug']:e['version'] for e in entries}
for d in handbook:
    title=langs.get(d['title'].split(':',1)[-1],d['title']); text=langs.get(d['text'].split(':',1)[-1],d['text']); parser=TextHTML(); parser.feed(text)
    body=re.sub(r'\n{3,}','\n\n',''.join(parser.parts)).strip().replace('<','&lt;')
    chapters += ['## '+title, '', pack_handbook(body, versions), '']
from wiki_content import write_generated
write_generated(ROOT/'docs/guide/handbook.md','\n'.join(chapters))
print('Indexed',len(entries),'packages and generated handbook')
