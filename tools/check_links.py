"""Opt-in bounded HTTPS audit. No JS, cookies, logins, third-party scanner or catalog edits."""
import argparse, datetime, http.client, ipaddress, json, socket, ssl, time, sys
from pathlib import Path
from urllib.parse import urlsplit, urljoin
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build import load, valid_url
MAX_BODY=65536
MAX_REDIRECTS=4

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
    def __init__(self,timeout=8,delay=1.0): self.timeout=timeout;self.delay=delay;self.last={};self.blocked=set()
    def request(self,url):
        if not valid_url(url) or urlsplit(url).port not in (None,443):raise ValueError('URL/redirect non HTTPS o porta non ammessa')
        u=urlsplit(url); host=u.hostname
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
            loc=r.getheader('Location');content=r.getheader('Content-Type','');size=0
            # Never fetch full media; bounded sample for textual responses only.
            if r.status in (200,206) and ('text/' in content or 'json' in content):size=len(r.read(MAX_BODY))
            return {'url':url,'http':r.status,'location':loc,'content_type':content,'sample_bytes':size,'elapsed_ms':round((time.monotonic()-started)*1000),'retry_after':r.getheader('Retry-After')}
        finally:c.close()
    def check(self,url):
        hops=[];seen=set();current=url
        try:
            for i in range(MAX_REDIRECTS+1):
                if current in seen:raise ValueError('Loop redirect')
                seen.add(current);h=self.request(current);hops.append(h)
                if h['http'] not in (301,302,303,307,308) or not h['location']:
                    status=h['http'];result='http_response' if 200<=status<300 else 'blocked_or_limited' if status in (401,403,429) else 'http_error'
                    return {'result':result,'hops':hops,'final_url':current}
                current=urljoin(current,h['location'])
            raise ValueError('Troppi redirect')
        except (OSError,ValueError,http.client.HTTPException) as e:
            return {'result':'inconclusive','error':type(e).__name__+': '+str(e),'hops':hops,'final_url':current}

def select_rows(rows,scope):
    return [r for r in rows if scope=='all' or r['essential'] or r['emergency'] or (scope=='review' and (r['risk'] or r['evidence']))]

def write_report(path,report):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temp.replace(path)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--scope',choices=['priority','review','all'],default='priority');p.add_argument('--limit',type=int);p.add_argument('--output',type=Path,default=Path('reports/link-audit.json'));a=p.parse_args();rows=select_rows(load()['items'],a.scope);rows=rows[:max(0,a.limit)] if a.limit is not None else rows
    result=[];audit=Auditor()
    report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':a.scope,'method':'bounded HTTPS GET; HTTP evidence only, not functional or full transfer size','planned':len(rows),'complete':False,'items':result}
    write_report(a.output,report)
    for r in rows:
        if r['category'] in ('Email','HomeBanking','AI','Cloud e produttività') or 'pagamenti' in r['category']:
            entry={'result':'skipped_sensitive','hops':[]}
        else:entry=audit.check(r['url'])
        result.append({'id':r['id'],'url':r['url'],**entry});write_report(a.output,report);print(r['id'],entry['result'],flush=True)
    report['complete']=True;write_report(a.output,report)
if __name__=='__main__':main()
