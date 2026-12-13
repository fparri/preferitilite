# Risultati delle verifiche — candidata 11 dicembre 2026

## Ambiente e stato

Python 3.13.5, Node 22.16.0, Chromium 144.0.7559.96 su Linux Debian 13, Playwright 1.57.0. Test locali; nessuna run GitHub Actions, repository o release attestati. Build ufficiale esclusivamente in CI. Le verifiche dirette di rete sono bloccate dal DNS dell'ambiente; browser bloccato da policy per `file://` e HTTP loopback. La fixture Chromium incorporata usa `page.set_content` e storage simulato: non è una prova reale di persistenza locale.

## Misure riproducibili dei file

| File | Byte raw | Byte gzip (mtime=0) |
|---|---:|---:|
| originale 1.0 | 11.185 | 3.153 |
| originale 2.0 | 179.551 | 21.785 |
| candidato completo | 74.332 | 17.101 |
| candidato lite | 49.424 | 10.685 |
| candidato export browser | 15.251 | 4.510 |

Completo: circa -58,6% di byte raw rispetto alla 2.0, con 213 vs 190 voci. Il Lite contiene note e metadati che la 1.0 non aveva; non è un confronto a parità di contenuti. Gzip è misura di confronto, non del file locale. Nessuna misura di prestazioni hardware. Hash SHA256:
- baseline 1.0 `d3f7f505e9fedeb20c48b8eebd564dde3dfba7e74c35b0b9d487245a84114c57`
- baseline 2.0 `01e7c2929def44832148bb2833d90fbcbf9e82065e619225eb8b7b59442e3d69`
- preview completa `3238c9c7d2ca6a4ca94b42a583787c098cb776135be12b3bcd72d800c6aad167`
- preview lite `42fffb6c5b2fa4e169c6a0c0f6607f3cf595ef68cff59e29003488103a8999ab`
- preview export `18a582cfa71864430641e26ff795ea8b5607ea15b574a196e1ff705c34b75e6f`

## Esecuzioni

`python -m unittest discover -s tests -v` — **13 PASS** (8 generazione/catalogo: unicità, parità, HTML statico e assenza attributi risorse remote, determinismo render, riconciliazione baseline, URL invalidi, duplicati, escaping, export; 5 checker: indirizzo privato, redirect, loop, downgrade HTTP, throttling classificato). Fixture del checker, non prova rete. `node --check assets/app.js` PASS; parsing YAML dei due workflow con PyYAML BaseLoader PASS, non equivale alla validazione o esecuzione GitHub. `python build.py --out /tmp/lowband-preview` PASS. I file locali non sono distribuiti come artifact ufficiali.

`python tests/browser_check.py /tmp/lowband-preview --chromium /usr/bin/chromium --embedded` — PASS. Test Chromium con documento incorporato: 213 link, ricerca multiparola e ordine inverso/accents, No-JS filter, zero risultati, reset, stelle e ripristino con storage simulato, export/import v3, import mappa URL legacy e valori non riconosciuti, rifiuto JSON malformato, JS disattivato, Lite senza script, storage negato, migrazione legacy simulata, viewport 320 senza overflow, nessuna richiesta remota osservata. Non è verifica universale; non sono stati testati link esterni, reale navigation click, lettore schermo, tutti i filtri combinati, zoom/tastiera/dark/print, Firefox/Safari o dispositivi vintage. In CI le prove file e HTTP sono gate reali. I tentativi di goto file e loopback sono falliti con `ERR_BLOCKED_BY_ADMINISTRATOR`. Non aggirare la policy.

`python tools/check_links.py --limit 2 --output /tmp/lowband-audit.json` — due esiti inconcludenti (DuckDuckGo, Marginalia), `gaierror Temporary failure in name resolution`. Non prova di indisponibilità dei siti. Eseguire audit priority e successivamente all da GitHub Actions; distinguere HTTP e funzionalità. Consultazioni web descritte in CATALOG_AUDIT.md, nessuna misura No-JS o peso dei siti. Non eseguiti test di login, navigazione video o verifica capillare di domini sensibili. Non dichiarare release stabile.

## Gate aperti

1. Prima run GitHub Actions reale e download/checksum degli artifact; verificare build e test file/HTTP su commit esatto.
2. Verifica funzionale dei 17 link prioritari attivi, poi dei restanti e dei recuperi; audit tecnico separato; classificazioni ancora incerte.
3. Migrazione reale delle stelle su browser dell’autore, accessibilità, dispositivi datati e benchmark se pertinenti.

Non sono stati creati repository, tag, release o pubblicati dati. La candidata usa il nome esistente, main come convenzione, nessuna licenza assegnata. I due file iniziali restano immutati. Il pacchetto sorgente è pronto per il caricamento, non è un artifact ufficiale.
