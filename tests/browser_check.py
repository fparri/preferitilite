"""Optional desktop/CI Playwright test (not a runtime dependency)."""
import argparse, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('--chromium');p.add_argument('--engine',choices=['chromium','firefox','webkit'],default='chromium');p.add_argument('--base-url');p.add_argument('--embedded',action='store_true');a=p.parse_args();url=(a.base_url.rstrip('/')+'/preferiti.html') if a.base_url else (a.directory/'preferiti.html').resolve().as_uri()
def navigate(page, lite=False, deny=False):
 if not a.embedded:
  page.goto(url.rsplit('/',1)[0]+'/preferiti-lite.html' if lite else url);return
 # Restricted browser fixture: emulate storage on about:blank. No claim of file:// persistence.
 if deny:
  page.evaluate("Object.defineProperty(window,'localStorage',{configurable:true,get:function(){throw Error('denied')}})")
 else:
  page.evaluate("""if(!window._fixtureStore){window._fixtureStore={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window._fixtureStore[k]||null,setItem:(k,v)=>window._fixtureStore[k]=v,clear:()=>{window._fixtureStore={}}}})}""")
 page.set_content((a.directory/('preferiti-lite.html' if lite else 'preferiti.html')).read_text(encoding='utf-8'))
with sync_playwright() as pw:
 browser=getattr(pw,a.engine).launch(**({'executable_path':a.chromium,'args':['--no-sandbox']} if a.chromium and a.engine=='chromium' else {}))
 page=browser.new_page(viewport={'width':320,'height':568}); errors=[]; requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url));navigate(page)
 assert page.locator('#controls').is_visible();n=page.locator('#catalog li').count();assert n>0
 assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 assert page.locator('#indice h3').count()==6
 page.locator('#compact').focus();page.keyboard.press('Space');assert page.locator('#compact').is_checked();assert page.locator('#catalog .n:visible').count()==0;page.emulate_media(media='print');assert page.locator('#catalog .n:visible').count()>0;page.emulate_media(media='screen');page.locator('#compact').uncheck();assert page.locator('#catalog .n:visible').count()>0
 page.locator('#filter').select_option('core');assert page.locator('#catalog li:visible').count()==page.locator('#catalog li[data-f~=core]').count();page.locator('#filter').select_option('doc');assert page.locator('#catalog li:visible').count()==n;page.locator('#filter').select_option('ok');assert page.locator('#empty').is_visible();page.locator('#reset').click()
 original_order=page.locator('#catalog li').evaluate_all('(els)=>els.map(e=>e.id)')
 page.locator('#q').fill('ricerca');visible_order=page.locator('#catalog li:visible').evaluate_all('(els)=>els.map(e=>e.id)');assert visible_order==[i for i in original_order if i in visible_order];page.locator('#reset').click()
 page.locator('#q').fill('wiby motori');assert page.locator('#catalog li:visible').count()==1
 page.locator('#q').fill('motori wiby');assert page.locator('#catalog li:visible').count()==1
 page.locator('#q').fill('credit agricole');assert page.locator('#catalog li:visible').count()==1
 page.locator('#q').fill('zzzznonexistent');assert page.locator('#empty').is_visible() and page.locator('#open').is_disabled()
 page.locator('header a[href="#indice"]').click();assert page.locator('#indice').is_visible() and page.locator('#catalog li:visible').count()==n;page.locator('#q').fill('wiby');page.locator('#catalog section:visible a[href="#top"]').click();assert page.locator('#indice').is_visible() and page.locator('#catalog li:visible').count()==n;page.locator('#reset').click();assert page.locator('#catalog li:visible').count()==n
 page.locator('#filter').select_option('nojs');assert page.locator('#catalog li:visible').count()==page.locator('#catalog li[data-f~="none"]').count()
 page.locator('#reset').click();page.locator('#filter').select_option('lite');assert page.locator('#catalog li:visible').count()==page.locator('#catalog li[data-f~="lite"], #catalog li[data-f~="ultralite"]').count();page.locator('#reset').click();page.locator('#catalog li .star').first.click();page.locator('#filter').select_option('favorites');assert page.locator('#catalog li:visible').count()==1
 (navigate(page) if a.embedded else page.reload());page.locator('#filter').select_option('favorites');assert page.locator('#catalog li:visible').count()==1
 page.locator('summary').click();page.locator('#export').click();data=json.loads(page.locator('#backup').input_value());assert len(data['ids'])==1
 page.locator('#backup').fill('{oops');page.locator('#import').click();assert 'non valido' in page.locator('#storage').inner_text();assert page.locator('#catalog li:visible').count()==1
 page.locator('#backup').fill(json.dumps({'version':1,'ids':[page.locator('#catalog li').nth(1).get_attribute('id')]}));page.locator('#import').click();assert page.locator('#catalog li:visible').count()==2
 page.locator('#backup').fill(json.dumps({'https://farside.link/redlib/':1,'https://farside.link/':1}));page.locator('#import').click();assert page.locator('#catalog li:visible').count()==3;assert 'non riconosciute: 0' in page.locator('#storage').text_content();assert 'ID inattivi conservati: 1' in page.locator('#storage').text_content();page.locator('#export').click();assert 'b064' in json.loads(page.locator('#backup').input_value())['ids']
 page.locator('#backup').fill(json.dumps({'version':1,'ids':['b074']}));page.locator('#import').click();assert page.locator('#catalog li:visible').count()==3;assert 'ID inattivi conservati: 1' in page.locator('#storage').text_content();page.locator('#export').click();assert 'b074' in json.loads(page.locator('#backup').input_value())['ids']
 (navigate(page) if a.embedded else page.reload());page.locator('summary').click();page.locator('#export').click();assert 'b074' in json.loads(page.locator('#backup').input_value())['ids']
 page.locator('#backup').fill(json.dumps({'version':1,'ids':['b230']}));page.locator('#import').click();page.locator('#export').click();assert 'b230' in json.loads(page.locator('#backup').input_value())['ids'];assert page.locator('#b230').count()==0
 page.locator('#backup').fill(json.dumps({'version':1,'ids':['b014','b210']}));page.locator('#import').click();page.locator('#export').click();saved=json.loads(page.locator('#backup').input_value())['ids'];assert {'b014','b210'}<=set(saved);assert 'b233' not in saved;assert page.locator('#b014,#b210').count()==0
 # Restored Wikimore uses the original ID, including old URL migrations.
 page.locator('#backup').fill(json.dumps({'version':1,'ids':['b020']}));page.locator('#import').click();assert page.locator('#b020').is_visible();assert page.locator('#b020 .star').get_attribute('aria-pressed')=='true'
 page.locator('#backup').fill(json.dumps({'https://wp.dc09.ru/':1}));page.locator('#import').click();assert page.locator('#b020 .star').get_attribute('aria-pressed')=='true'
 # Import/export must round-trip even for valid inactive IDs of maximum length.
 long_ids=['future-'+str(i).zfill(4)+'-'+'a'*52 for i in range(1100)]
 page.locator('#backup').fill(json.dumps({'version':1,'ids':long_ids}));page.locator('#import').click();assert 'non valido' not in page.locator('#storage').text_content();page.locator('#export').click();large=page.locator('#backup').input_value();assert len(large)>65536
 page.locator('#import').click();assert 'non valido' not in page.locator('#storage').text_content();assert set(long_ids)<=set(json.loads(large)['ids'])
 assert not errors,errors;assert not any(u!=url and u.startswith(('https:','http:')) for u in requests),requests
 no=browser.new_page(java_script_enabled=False);navigate(no);assert not no.locator('#controls').is_visible();assert no.locator('#catalog li:visible').count()==n;assert no.locator('.star').count()==0
 navigate(no,lite=True);assert no.locator('section li:visible').count()==n;assert no.locator('script').count()==0
 core=browser.new_page(java_script_enabled=False);core_url=url.rsplit('/',1)[0]+'/preferiti-core.html'
 if a.embedded:core.set_content((a.directory/'preferiti-core.html').read_text(encoding='utf-8'))
 else:core.goto(core_url)
 assert 0<core.locator('section li:visible').count()<n and core.locator('script,style').count()==0;core.close()
 denied=browser.new_page();denied.add_init_script("Object.defineProperty(window,'localStorage',{get:function(){throw Error('denied')}})");navigate(denied,deny=True);denied.locator('#catalog .star').first.click();assert denied.locator('#catalog .star').first.get_attribute('aria-pressed')=='true';assert 'temporanee' in denied.locator('#storage').text_content()
 # Legacy migration on same file origin (cannot read storage of another file).
 mig=browser.new_page();navigate(mig);mig.evaluate("localStorage.clear();localStorage.setItem('preferiti-lowband-stars',JSON.stringify({'https://4get.ca/instances':1}))");(navigate(mig) if a.embedded else mig.reload());mig.locator('#filter').select_option('favorites');assert mig.locator('#catalog li:visible').count()==1
 # Explicit schema regression: no active ultralite item is needed to exercise the filter.
 import sys,copy
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]));import build
 fixture=copy.deepcopy(build.load());fixture['items'][0]['weight']='ultralite'
 ultra=browser.new_page();ultra.set_content(build.render(fixture));ultra.locator('#filter').select_option('lite');assert ultra.locator('#'+fixture['items'][0]['id']).is_visible();ultra.close()
 # CSS-less directory and high text scale / dark / print: limited structural checks, not WCAG certification.
 navigate(no);no.evaluate("document.querySelectorAll('style').forEach(x=>x.remove())");assert no.locator('section li:visible').count()==n and not no.locator('#controls').is_visible()
 visual=browser.new_page(viewport={'width':320,'height':568},color_scheme='dark');navigate(visual);visual.evaluate("document.documentElement.style.fontSize='200%'");assert visual.evaluate('document.documentElement.scrollWidth <= innerWidth');visual.emulate_media(media='print');assert not visual.locator('#controls').is_visible();visual.close()
 print('PASS: '+('embedded fixture (storage mocked)' if a.embedded else 'real navigation')+'; '+a.engine,browser.version,'; links',n,'; multiword/accent search, filters, empty/reset, stars/reload, export/import, no-JS, denied storage, legacy migration, 320px, no remote requests; index/reset, ultralite fixture, large backup, dark/200%/print, CSS-less')
 browser.close()
