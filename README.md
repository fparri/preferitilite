# Preferiti Low-Band

Raccolta personale di accesso al web, con attenzione a small web, servizi leggeri, browser datati e autonomia. Candidata 3.0, ciclo 13 dicembre 2026 r11, **non release stabile**. 251 voci, tutte disponibili anche nella versione HTML pura. Comprende 14 indici utili, distinti dai servizi diretti; la loro presenza non garantisce il funzionamento delle destinazioni elencate. Le destinazioni richiedono una connessione; le classificazioni storiche/editoriali Lite/No-JS sono stime, non misure attuali.

## Generare i file ufficiali con GitHub Actions

1. Estrai lo ZIP sorgente. Crea o usa il repository che desideri; il ramo principale previsto dal workflow è `main`.
2. Carica **il contenuto** della cartella estratta nella radice del repository, comprese `.github/workflows/` e `.gitignore` (file nascosti). Non serve caricare `dist/` o installare Python sul computer. Prima di scegliere la visibilità pubblica, verifica che il catalogo e gli originali siano contenuti che vuoi pubblicare; licenza non assegnata.
3. Effettua il commit su `main` e apri Actions → Build Preferiti Low-Band. Se necessario, abilita GitHub Actions e avvia Run workflow.
4. Solo se la run termina con successo, scarica l'artifact `preferiti-lowband-<run_id>-<run_attempt>` in Artifacts. Estrai i file.

| File | Uso |
|---|---|
| `preferiti.html` | Completo con filtri, ricerca e stelle |
| `preferiti-lite.html` | Solo HTML: indice, link, note e metadati |
| `preferiti-core.html` | 23 candidati a bassa banda in HTML puro, selezione provvisoria (non benchmark) |
| `preferiti-browser.html` | Import dei segnalibri nel browser (formato Netscape) |
| `BUILD_INFO.txt` | Commit, run e ambiente |
| `SHA256SUMS.txt` | Integrità dei file |
| `preferiti-lowband-<commit>-source.zip` | Sorgente esatto del commit |

Nessun hosting, account o connessione iniziale richiesti dopo il download. Gli artifact GitHub richiedono accesso al repository e sono soggetti alla conservazione configurata. Non ci sono release o Pages automatiche. Se la build fallisce, scarica `test-reports-…` e leggi i log; non usare un output come validato.

## Uso della pagina completa

I preferiti sono ordinati alfabeticamente in ogni categoria, anche in Lite e nell’export browser. Cerca per più parole in qualsiasi ordine: `wiby motori`, `reddit nojs`, `credit agricole`. Seleziona Vista e Categoria; l'opzione Solo Lite o No-JS restringe ai due gruppi in OR. Vista Core (stima) mostra i candidati del file Core. Documentati significa osservazioni anche inconcludenti; Collaudati richiede prova registrata. Compatta nasconde solo le note, che restano ricercabili e tornano in stampa. Reset ripristina i filtri ma non cancella le stelle né cambia la modalità compatta. L’indice raggruppa le categorie in sei macroaree. Apri primo segue il primo link visibile; le stelle non aprono il sito. Il link all'indice ritorna alla directory. Le note e le stime restano leggibili senza JS; le funzioni avanzate scompaiono.

Le stelle sono locali. In Gestisci le stelle → Esporta, copia il JSON e custodiscilo localmente; nella nuova pagina incollalo e premi Importa/unisci. L'importazione unisce e non cancella le stelle esistenti. Gli ID v3 inattivi (per esempio XCancel archiviato) restano nel backup ma non appaiono tra i risultati; il limite è 2000 ID e 262.144 unità UTF-16 per il testo importato. Se lo storage è bloccato, puoi comunque usare le stelle temporaneamente e copiarle prima di chiudere. Non condividere il backup se contiene preferenze personali.

### Migrazione 2.0

La vecchia chiave `preferiti-lowband-stars` viene letta automaticamente solo quando la nuova pagina ha accesso allo stesso storage. Non cancelliamo la chiave precedente. Browser e percorsi file diversi possono isolare i dati. Conserva prima una copia della vecchia pagina e del backup; non sovrascrivere l'originale senza copia. Se vuoi trasferire manualmente le stelle 2.0, apri il vecchio HTML nel browser dove le avevi salvate, apri la console di sviluppo e valuta **soltanto** `localStorage.getItem('preferiti-lowband-stars')`. Copia il valore JSON restituito (nei DevTools Chromium puoi usare `copy(localStorage.getItem('preferiti-lowband-stars'))` per copiarlo direttamente); non eseguire comandi di terzi e non condividere il valore. Incollalo nella nuova pagina, Gestisci le stelle → Importa/unisci. Se il valore è null, il browser non espone il vecchio storage in quel contesto. Gli URL archiviati noti recuperano l’ID originale inattivo; quelli sconosciuti vengono segnalati, conserva il backup originale. Redlib/Invidious via Farside hanno mappatura ai rispettivi indici; la home Farside dismessa conserva il proprio ID inattivo.

## Audit dei link (separato)

Actions → Manual link audit → Run workflow → `priority` (11), `review` (251, ora coincide con all perché ogni voce ha osservazioni) oppure `all` (251 prima delle esclusioni sensibili). Lo script interroga soltanto URL pubblici selezionati, non effettua login e salta categorie e singoli servizi sensibili e i loro host noti anche dopo redirect. Il budget morbido è 25 minuti, controllato fra voci; se raggiunto, la run termina con report parziale e codice 2. Il workflow propone `offset=0` e `limit=50`. Per proseguire, usa `next_offset` del report (null = fine), mantenendo stesso scope e commit/hash catalogo. Il report JSON è aggiornato progressivamente: `complete` indica che il blocco pianificato è elaborato; `scope_complete` indica che tutto lo scope è stato elaborato in una singola run, incluse voci sensibili saltate. Se interrompi o dividi il lavoro, conserva tutti i report e verifica copertura e assenza di sovrapposizioni con `python tools/merge_audits.py --scope all --output reports/merged.json reports/all-0.json reports/all-50.json` (elenca i report effettivamente scaricati della stessa versione); `coverage_complete` include anche esclusioni ed errori, non è disponibilità funzionale; non equivale a verifica funzionale. Registra `selected`, `planned`, `offset`, hash, HTTP, redirect, errori distinti DNS/TLS/timeout/redirect, indizi anti-bot euristici e incertezza; non dimostra funzionamento, compatibilità No-JS, peso reale o affidabilità. Nessun aggiornamento automatico del catalogo. Non effettuare audit all'insaputa di chi gestisce il repository. Per un ciclo editoriale leggere CATALOG_AUDIT.md e MASTER.md.

## Sviluppo locale (non distribuzione ufficiale)

Dalla radice, con Python 3 e Node opzionale:

```sh
python -m unittest discover -s tests -v
python build.py
node --check assets/app.js
```

Su Windows eseguire da CMD; se necessario `py` invece di `python`. Il generatore usa la libreria standard. Per collaudare Chromium: `python -m pip install playwright==1.57.0`, `python -m playwright install chromium`, `python tests/browser_check.py dist`. La CI richiede Chromium file/HTTP e Firefox/WebKit HTTP; per gli altri motori installarli via Playwright e usare `--engine firefox` o `--engine webkit`. fixture `--embedded` solo per ambienti che bloccano la navigazione. Non distribuire gli output locali come artifact ufficiali. Modifica `bookmarks.json` e il sorgente, non i file dist. Il checker è opt-in: `python tools/check_links.py --scope priority`. Il comando richiede rete e invia richieste ai servizi. Esempio a blocchi: `python tools/check_links.py --scope all --offset 0 --limit 50 --output reports/all-0.json`; ripetere con il `next_offset` e un nome report distinto.

## Prima prova sul proprio dispositivo

Dopo CI riuscita: aprire Full, Lite e Core dall'artifact, provare ricerca e reset, unire il backup delle stelle, chiudere e riaprire, verificare la versione Lite con JS disattivato e provare almeno un servizio di ricerca e uno di notizie/mobilità usati abitualmente. Non serve ripetere tutti i test automatici. Segnalare browser/versione, percorso e problemi riscontrati.
