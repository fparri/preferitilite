"""Build static standalone pages. Python standard library only."""
import argparse, gzip, hashlib, html, json, re, unicodedata
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent
E=lambda s:html.escape(str(s),quote=True)

def load():
    data=json.loads((ROOT/'bookmarks.json').read_text(encoding='utf-8')); validate(data); validate_retired(data, json.loads((ROOT/'baseline/retired-v2.json').read_text(encoding='utf-8'))); return data

def valid_url(url,https=True):
    if not isinstance(url,str) or re.search(r'[\s\x00-\x1f\x7f\\]',url): return False
    try:
        u=urlsplit(url); return u.scheme in (('https',) if https else ('http','https')) and bool(u.hostname) and u.username is None and u.password is None and u.port in (None,443 if u.scheme=='https' else 80)
    except ValueError: return False

def validate(data):
    if data['schema']!=1: raise ValueError('Schema')
    cats=data['categories']; ids=set(); urls=set(); aliases=set()
    if len(cats)!=len(set(cats)) or not all(isinstance(c,str) and c for c in cats): raise ValueError('Categorie')
    for r in data['items']:
        if not re.fullmatch(r'[a-z][a-z0-9-]{1,63}',r['id']) or r['id'] in ids: raise ValueError('ID '+r['id'])
        if not valid_url(r['url']) or r['url'] in urls: raise ValueError('URL '+r['url'])
        if r['category'] not in cats: raise ValueError('Categoria')
        # Editorial admission is explicit, not inferred from URL or HTTP status.
        a=r.get('admission')
        if not isinstance(a,dict) or a.get('mode') not in ('direct','index') or not isinstance(a.get('basis'),str) or not a['basis'].strip() or not isinstance(a.get('date'),str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',a['date']): raise ValueError('Ammissione non documentata: '+r['id'])
        if r['type']=='project' or (r['type']=='index') != (a['mode']=='index') or r['status']=='retired': raise ValueError('Voce non ammissibile: '+r['id'])
        for k,opts in {'weight':('ultralite','lite','standard','heavy','unknown'),'javascript':('none','optional','required','unknown'),'type':('official','independent','alternative','proxy','redirector','index','project','unknown'),'status':('unchecked','ok','degraded','unreachable','retired'),'role':('primary','fallback')}.items():
            if r[k] not in opts: raise ValueError(k)
        for k in ('essential','emergency','risk'):
            if type(r[k]) is not bool: raise ValueError(k)
        for k in ('name','description'):
            if not isinstance(r[k],str) or (k=='name' and not r[k].strip()): raise ValueError(k)
        if not isinstance(r['tags'],list) or not all(isinstance(t,str) for t in r['tags']): raise ValueError('tags')
        if r['status']!='unchecked' and not r['last_checked']: raise ValueError('Stato senza prova')
        if r['category'] in ('Email','HomeBanking','AI','Cloud e produttività') and r['type'] not in ('official','unknown'): raise ValueError('Servizio sensibile')
        for a in r['legacy_urls']:
            if not valid_url(a,False) or a in aliases: raise ValueError('Alias '+a)
            aliases.add(a)
        ids.add(r['id']);urls.add(r['url'])
    if aliases & urls: raise ValueError('Collisione alias/URL')
    return data

def validate_retired(data, retired):
    active={r['id'] for r in data['items']}; urls={r['url'] for r in data['items']}; seen=set()
    for entry in retired:
        r=entry['record']; i=r['id']
        if i in active or i in seen or r['url'] in urls: raise ValueError('Record archiviato riutilizzato: '+i)
        if r['status']!='retired' or not r['evidence'] or not entry['reason']: raise ValueError('Archivio senza motivazione: '+i)
        seen.add(i)


WEIGHT={'ultralite':'Ultra-lite','lite':'Lite','standard':'Standard','heavy':'Pesante','unknown':'Peso?'}
JS={'none':'No-JS','optional':'JS opz.','required':'JS','unknown':'JS?'}
TYPE={'official':'Ufficiale','independent':'Indipendente','alternative':'Alternativo','proxy':'Proxy','redirector':'Redirector','index':'Indice','project':'Progetto','unknown':''}
def row(r,lite):
    # Tags and historical classification remain in source; only unique supplementary tokens in output.
    tags=' '.join(t for t in dict.fromkeys(r['tags']) if len(t)>2 and t.lower() not in (r['name']+' '+r['url']+' '+r['category']+' '+r['description']).lower() and t not in ('standard','lite','https','livello1','livello2','livello3','livello4','lowband','fallback','fragile','unknown','nojs','affidabile','emergenza','essenziale','javascript'))
    labels=[WEIGHT[r['weight']],JS[r['javascript']]]
    if r['essential']: labels.append('Essenziale')
    if r['emergency']: labels.append('Rete debole')
    if r['role']=='fallback': labels.append('Fallback')
    if r['risk']: labels.append('Fragile')
    if TYPE[r['type']]: labels.append(TYPE[r['type']])
    flags=' '.join([r['weight'],r['javascript'],r['role']]+[k for k in ('essential','emergency','risk') if r[k]])
    attrs='' if lite else f' id="{E(r["id"])}" data-f="{E(flags)}"'+(f' data-t="{E(tags)}"' if tags else '')+(f' data-old="{E(" ".join(r["legacy_urls"]))}"' if r['legacy_urls'] else '')
    note=f'<br><small class="note">{E(r["description"])}</small>' if r['description'] else ''
    return f'<li{attrs}><a href="{E(r["url"])}">{E(r["name"])}</a> <small class="meta">{E(" · ".join(labels))}</small>{note}</li>'

def alphabetical_key(r):
    # Locale-independent ordering: casefold, decompose, strip combining marks.
    name=unicodedata.normalize('NFD',r['name'].casefold())
    return (''.join(c for c in name if not unicodedata.category(c).startswith('M')),r['id'])

def category_items(data,category):
    return sorted((r for r in data['items'] if r['category']==category),key=alphabetical_key)

def render(data,lite=False):
    cats=data['categories']; items=data['items']; nav=[]; sections=[]; options=[]
    for i,cat in enumerate(cats):
        key=f'c{i+1}'; entries=category_items(data,cat);nav.append(f'<a href="#{key}">{E(cat)}</a>'); options.append(f'<option value="{key}">{E(cat)}</option>'); sections.append(f'<section id="{key}"><h2>{E(cat)} <small class="count">({len(entries)})</small></h2><ul>\n'+ '\n'.join(row(r,lite) for r in entries) +'\n</ul><p class="back"><a href="#top">Torna all’indice</a></p></section>')
    name='lite' if lite else 'full'; template=(ROOT/f'templates/{name}.html').read_text(encoding='utf-8')
    values={'NAV':' · '.join(nav),'SECTIONS':'\n'.join(sections),'COUNT':str(len(items)),'OPTIONS':''.join(options),'CSS':(ROOT/'assets/style.css').read_text(encoding='utf-8'),'JS':(ROOT/'assets/app.js').read_text(encoding='utf-8')}
    return re.sub(r'@@([A-Z]+)@@',lambda m:values[m[1]],template)

def browser_bookmarks(data):
    s=['<!DOCTYPE NETSCAPE-Bookmark-file-1>','<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">','<TITLE>Preferiti Low-Band</TITLE>','<H1>Preferiti Low-Band</H1>','<DL><p>']
    for c in data['categories']:
        s.extend([f'<DT><H3>{E(c)}</H3>','<DL><p>']);s.extend(f'<DT><A HREF="{E(r["url"])}">{E(r["name"])}</A>' for r in category_items(data,c));s.append('</DL><p>')
    return '\n'.join(s+['</DL><p>',''])

def build(out):
    data=load();out.mkdir(parents=True,exist_ok=True)
    for name,text in [('preferiti.html',render(data)),('preferiti-lite.html',render(data,True)),('preferiti-browser.html',browser_bookmarks(data))]:
        b=text.encode();(out/name).write_bytes(b);print(f'{name}: {len(b)} byte, gzip {len(gzip.compress(b,mtime=0))} byte, SHA256 {hashlib.sha256(b).hexdigest()}')
    return data
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT/'dist');build(p.parse_args().out)
