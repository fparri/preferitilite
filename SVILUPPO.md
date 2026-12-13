# Architettura e manutenzione

## File

- `bookmarks.json`: unica fonte delle voci attive; schema 1, lista categorie ordinate e lista items. ID `bNNN` assegnati alla migrazione, non rigenerare dopo ordinamento o modifica URL. Non riutilizzare ID ritirati.
- `baseline/preferiti.html`, `baseline/preferiti2.0.html`: originali immutati. `baseline/reconciliation.json`: decisione per ogni URL originale. `baseline/retired-v2.json`: record interi delle tre voci Farside dismesse e associazioni eventuali. Nessuno è un output nuovo da modificare.
- `build.py`: validazione, escaping HTML, rendering template, output deterministicamente in UTF-8. `templates/full.html`, `templates/lite.html`, `assets/style.css`, `assets/app.js`: sorgenti. L'iniezione dei token del template avviene una sola volta; contenuto catalogo escapato, non interpretato come markup. Il generatore usa Python standard library e non fa richieste.
- `tools/check_links.py`: scanner opt-in HTTPS, separato; `tests/`: unittest e collaudo Playwright. `.github/workflows/`: build e audit. `dist/` e `reports/` ignorati da Git.

## Catalogo e migrazione

Ogni item ha `id`, `name`, `url`, `category`, `description`, `tags`, `weight`, `javascript`, `type`, `status`, `risk` (bool), `role`, `essential`, `emergency`, `last_checked`, `legacy_urls`, `legacy`, `evidence`. I campi tassonomici sono spiegati in MASTER §4. `legacy` conserva livello, stato, flag e origine pregressi; i due HTML originali conservano i testi integrali. `evidence` contiene date/metodo/fonte/esito di osservazioni editoriali/documentali; `last_checked` non viene riempito per mero accesso a una fonte. Lo stato attivo iniziale è `unchecked` per tutti. Le stime storiche di peso/JS sono dichiarate in testa. Le decisioni di archiviazione sono distinte da guasto. Il validatore verifica unicità URL/ID, categorie, tipi, valori ammessi, alias senza collisioni, schema e URL HTTPS privi di credenziali; non certifica proprietà dei domini. Per gli alias storici ammette HTTP, senza generarli come link attivi. Non contiene regole automatiche di promozione da HTTP a ok. Il checker non scrive il catalogo.

Gli output completi contengono data-f (peso, JS, ruolo, flag), data-t (tag supplementari), data-old (alias), ID stabile e markup semantico compatto; tag originari sono nel JSON. I testi vengono indicizzati una sola volta all'init, in AND su parole normalizzate. Filtri in un passaggio, contatori per sezione, indice nascosto durante ricerca/filtro. La ricerca conserva le etichette funzionali. Le stelle sono aggiunte solo dall'enhancement JS. CSS compatto, nessuna sticky bar, asset embedded, referrer policy no-referrer. Il template lite usa liste e ancore HTML, senza CSS/JS e con le stesse note. L'export Netscape contiene categorie e URL, non le stelle personali né note.

Persistenza: chiave v3 `preferiti-lowband-stars-v3` schema `{ "version": 1, "ids": ["b005"] }`. La 2.0 usa `preferiti-lowband-stars` con mappa URL→1; la migrazione automatica avviene solo se accessibile nella medesima origine e non esiste la nuova chiave, conservando la vecchia. Supportato import manuale di entrambi gli schemi, massimo 64 KiB/2000 valori, merge, segnalazione sconosciuti. Non si può leggere lo storage di un file diverso; non promettere migrazione universale. Nessuna lettura degli appunti da script. Se localStorage manca, stato in memoria. Nessuna cronologia delle visite.

## CI

Runner ubuntu-24.04, Python 3.13.5; Node preinstallato sul runner per syntax check. Playwright 1.57.0 solo per test CI. Azioni fissate ai commit ufficiali corrispondenti alle release:
- checkout v6.0.2: https://github.com/actions/checkout/commit/de0fac2e4500dabe0009e67214ff5f5447ce83dd
- setup-python v6.2.0: https://github.com/actions/setup-python/commit/a309ff8b426b58ec0e2a45f0f869d46889d02405
- upload-artifact v4.6.2: https://github.com/actions/upload-artifact/commit/ea165f8d65b6e75b540449e92b4886f43607fa02

Permessi contents read, niente secret/token personale, checkout senza persistenza credenziali, no pull_request_target. Build su main/PR/manuale: unittest, doppia generazione e confronto, JS syntax, Chromium file/HTTP, packaging da git archive HEAD, checksum e metadata. Il source zip della CI non contiene dist perché escluso dal repository. Diagnostica separata anche su fallimento. Workflow non eseguiti al momento della consegna. Documentazione di riferimento: https://docs.github.com/en/actions/tutorials/build-and-test-code/python e https://docs.github.com/en/actions/tutorials/store-and-share-data .

## Audit di rete

`check_links.py` seleziona gli attivi (priorità o tutti), esclude intere categorie sensibili, blocca indirizzi non globali anche dopo redirect, TLS con verifica certificato e connessione IP pinned, GET limitato a campione testuale max 65.536 byte, senza esecuzione script/media; uno alla volta con pacing per host, limite redirect/loop, stop host se 429 o Retry-After. Timeout socket, non un limite duro di DNS o durata totale; la CI ha timeout 35 min. Il controllo risolve un solo IP tra quelli pubblici e non riprova su altri: può dare falsi negativi IPv6/rete. Le risposte 206 sono HTTP, non prove di pagina operativa. Non aggira protezioni. Non modifica/aggiorna automaticamente stati del catalogo. Un eventuale report parziale potrebbe non essere scritto se il job viene interrotto per timeout: consultare i log. Non dichiarare checker completo, eseguire prove funzionali a parte.
