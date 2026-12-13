"""Opt-in bounded HTTPS audit. No JS, cookies, logins, third-party scanner or catalog edits."""
import argparse, datetime, hashlib, http.client, ipaddress, json, socket, ssl, time, sys
from pathlib import Path
from urllib.parse import urlsplit, urljoin
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build import ROOT, load, valid_url
MAX_BODY=65536
MAX_REDIRECTS=4
SENSITIVE_CATEGORIES={'Email','HomeBanking','AI','Cloud e produttività','Acquisti, tracking e pagamenti'}

def sensitive(row):
    return row['category'] in SENSITIVE_CATEGORIES or row.get('id') in {'b259','b261','b262','b268','b282'}

def host_key(host):
    host=host.lower().rstrip('.')
    return host[4:] if host.startswith('www.') else host

def sensitive_hosts(rows):
    return {host_key(urlsplit(url).hostname) for r in rows if sensitive(r)
            for url in [r['url'], *r.get('legacy_urls', [])]}

class SensitiveRedirect(ValueError):
    pass

class RedirectError(ValueError):
    pass


def error_kind(exc):
    if isinstance(exc,socket.gaierror):return 'dns'
    if isinstance(exc,ssl.SSLError):return 'tls'
    if isinstance(exc,TimeoutError):return 'timeout'
    if isinstance(exc,RedirectError):return 'redirect'
    if isinstance(exc,ValueError):return 'policy_or_url'
    if isinstance(exc,http.client.HTTPException):return 'http_protocol'
    return 'network'


def challenge_hint(sample):
    # Heuristic only: a signature in a bounded HTML sample is not proof of bot blocking.
    sample=sample.lower()
    if b'cf-chl-' in sample or b'challenge-platform' in sample:return 'cloudflare_challenge'
    if b'anubis' in sample and (b'not a bot' in sample or b'proof-of-work' in sample):return 'anubis_challenge'
    return None


def addresses(host,port):
    info=socket.getaddrinfo(host,port,type=socket.SOCK_STREAM)
    ips=list(dict.fromkeys(i[4][0] for i in info))
    if not ips or any(not ipaddress.ip_address(i).is_global for i in ips):
        raise ValueError('Destinazione non pubblica o DNS vuoto')
    return ips

class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self,host,ip,timeout):
        super().__init__(host,443,timeout=timeout,context=ssl.create_default_context());self.ip=ip
    def connect(self):
        raw=socket.create_connection((self.ip,443),self.timeout)
        try:self.sock=self._context.wrap_socket(raw,server_hostname=self.host)
        except BaseException:raw.close();raise

class Auditor:
    def __init__(self,timeout=8,delay=1.0,excluded_hosts=()): self.timeout=timeout;self.delay=delay;self.last={};self.blocked=set();self.excluded_hosts=set(excluded_hosts)
    def request(self,url):
        if not valid_url(url) or urlsplit(url).port not in (None,443):raise ValueError('URL/redirect non HTTPS o porta non ammessa')
        u=urlsplit(url); host=u.hostname
        normalized=host_key(host)
        if any(normalized==h or normalized.endswith('.'+h) for h in self.excluded_hosts):
            raise SensitiveRedirect('Host escluso dal controllo automatico')
        if host in self.blocked:raise ValueError("Host ha richiesto pausa: nessun altro tentativo in questo audit")
        ip=addresses(host,443)[0]
        # One request at a time; per-host pacing, no retry after throttling.
        time.sleep(max(0,self.delay-(time.monotonic()-self.last.get(host,0))))
        self.last[host]=time.monotonic();c=PinnedHTTPS(host,ip,self.timeout)
        started=time.monotonic();path=(u.path or '/')+('?' +u.query if u.query else '')
        try:
            c.request('GET',path,headers={'User-Agent':'Preferiti-LowBand-LinkAudit/1.0 (manual public-link check)','Accept':'text/html,text/plain;q=0.9,*/*;q=0.1','Accept-Encoding':'identity','Range':'bytes=0-65535','Connection':'close'})
            r=c.getresponse();
            if r.status==429 or r.getheader('Retry-After'):self.blocked.add(host)
            loc=r.getheader('Location');content=r.getheader('Content-Type','');sample=b''
            # Never fetch full media; bounded sample for textual responses only.
            if r.status in (200,206,403,429,503) and ('text/' in content or 'json' in content):sample=r.read(MAX_BODY)
            return {'url':url,'http':r.status,'location':loc,'content_type':content,'sample_bytes':len(sample),'challenge_hint':challenge_hint(sample) if 'html' in content else None,'elapsed_ms':round((time.monotonic()-started)*1000),'retry_after':r.getheader('Retry-After')}
        finally:c.close()
    def check(self,url):
        hops=[];seen=set();current=url
        try:
            for i in range(MAX_REDIRECTS+1):
                if current in seen:raise RedirectError('Loop redirect')
                seen.add(current);h=self.request(current);hops.append(h)
                if h['http'] not in (301,302,303,307,308) or not h['location']:
                    status=h['http'];result='http_response' if 200<=status<300 else 'blocked_or_limited' if status in (401,403,429) else 'http_error'
                    return {'result':result,'hops':hops,'final_url':current,'detail': 'possible_bot_challenge' if h.get('challenge_hint') else 'http_'+str(status)}
                current=urljoin(current,h['location'])
            raise RedirectError('Troppi redirect')
        except SensitiveRedirect as e:
            return {'result':'skipped_sensitive_redirect','error':str(e),'hops':hops,'final_url':current}
        except (OSError,ValueError,http.client.HTTPException) as e:
            return {'result':'inconclusive','error_kind':error_kind(e),'error':type(e).__name__+': '+str(e),'hops':hops,'final_url':current}

def select_rows(rows,scope):
    return [r for r in rows if scope=='all' or r['essential'] or r['emergency'] or (scope=='review' and (r['risk'] or r['evidence']))]

def write_report(path,report):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temp.replace(path)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--scope',choices=['priority','review','all'],default='priority');p.add_argument('--offset',type=int,default=0,help='Zero-based offset within selected scope');p.add_argument('--limit',type=int,help='Maximum number of selected records in this run');p.add_argument('--budget-seconds',type=int,default=1500,help='Stop before starting another item after this elapsed time');p.add_argument('--output',type=Path,default=Path('reports/link-audit.json'));a=p.parse_args()
    if a.budget_seconds<1 or a.offset<0 or (a.limit is not None and a.limit<1):p.error('Limiti non validi')
    catalog=load()['items'];selected=select_rows(catalog,a.scope)
    if a.offset>len(selected):p.error('Offset oltre le voci selezionate')
    rows=selected[a.offset:a.offset+a.limit] if a.limit is not None else selected[a.offset:]
    result=[];audit=Auditor(excluded_hosts=sensitive_hosts(catalog));started=time.monotonic()
    report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'catalog_sha256':hashlib.sha256((ROOT/'bookmarks.json').read_bytes()).hexdigest(),'scope':a.scope,'method':'bounded HTTPS GET; HTTP evidence only, not functional or full transfer size','selected':len(selected),'planned':len(rows),'offset':a.offset,'complete':False,'scope_complete':False,'next_offset':a.offset if a.offset<len(selected) else None,'items':result}
    write_report(a.output,report)
    for r in rows:
        if time.monotonic()-started>=a.budget_seconds:
            report['stop_reason']='time_budget';write_report(a.output,report);print('Audit parziale: budget temporale raggiunto',flush=True);return 2
        if sensitive(r):
            entry={'result':'skipped_sensitive','hops':[]}
        else:entry=audit.check(r['url'])
        result.append({'id':r['id'],'url':r['url'],**entry})
        next_index=a.offset+len(result)
        report['next_offset']=next_index if next_index<len(selected) else None
        write_report(a.output,report);print(r['id'],entry['result'],flush=True)
    report['complete']=True;report['scope_complete']=a.offset==0 and len(result)==len(selected);write_report(a.output,report);return 0
if __name__=='__main__':sys.exit(main())
