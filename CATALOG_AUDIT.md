# Audit e curatela del catalogo — 13 dicembre 2026

## Esito e perimetro

I due originali contengono 161 e 190 URL distinti (92 in comune, 259 nell’unione esatta). Il ciclo 11 dicembre ha prodotto 213 voci; questo ciclo ne mantiene 212, aggiunge 11 e archivia XCancel: **223 voci in 21 categorie**. Provenienza: 186 voci 2.0, 21 recuperate dalla 1.0, 5 nuove del ciclo precedente, 11 nuove del presente ciclo. La 1.0 mantiene la riconciliazione 92 esatti, 21 recuperati, 9 equivalenti, 39 archiviati; nella 2.0 quattro record archiviati, tre Farside e XCancel. Nessuna perdita di URL originari senza traccia. `baseline/reconciliation.json`, `baseline/retired-v2.json` e `bookmarks.json` sono i registri verificabili.

**Metodo:** confronto integrale di dati/URL/ID e classificazioni, ricerca pubblica mirata su motori indipendenti, small web, fonti RSS italiane, lettura offline, browser vintage, trasporti, frontend e candidati già proposti. Fonti ufficiali e documentali, comunità e directory soltanto per scoperta. 42 voci attive hanno ricevuto osservazioni nuove (11 nuove e 31 preesistenti), 47 voci attive hanno almeno un'evidenza cumulativa; altre 176 non hanno ancora osservazioni documentali registrate. Quattro richieste dirette in questo ciclo bloccate da DNS. Gli snapshot possono essere datati, quindi nessuna certificazione di operatività, JS o traffico. Tutti i 223 status attivi sono unchecked. 50 Lite, 156 Standard, 17 peso ignoto; 23 No-JS, 93 JS richiesto, 107 JS ignoto, stime editoriali/storiche. 13 prioritari, 19 rischio/fragile. La ricerca non si misura dal numero di aggiunte.

## Nuove voci del 13 dicembre (11)

| Voce / fonte | Valore aggiunto rispetto al catalogo | Limite / classificazione prudente |
|---|---|---|
| Mwmbl — https://mwmbl.org/ | Indice indipendente non profit e FOSS dichiarato AGPL, complementare a Wiby/Marginalia | Modulo recuperato; qualità ricerca e JS non provati |
| Kagi Small Web — https://kagi.com/smallweb/ e https://blog.kagi.com/small-web | Scoperta blog e feed, diversa dalla ricerca per parola chiave | Interfaccia moderna, nessuna garanzia di peso o privacy delle destinazioni |
| DICT.org — https://www.dict.org/bin/Dict | Dizionari via standard RFC 2229, modulo minimale distinto da traduttori moderni | Query non provata; prevalentemente inglese, JS/peso ignoti |
| Liber Liber — https://liberliber.it/ | Libri/EPUB/audiolibri italiani, complementare a Gutenberg e Standard Ebooks | Pagina standard; licenza da verificare per opera, download non provati |
| ANSA feed — https://www.ansa.it/sito/static/ansa_rss.html | Endpoint ufficiale RSS italiano, lettura in aggregatori invece della home | Condizioni d'uso non commerciale, consent wall osservato; feed non testati e non danno accesso integrale |
| INGV — https://terremoti.ingv.it/ | Elenco istituzionale e export Text/Atom, funzione mancante | Snapshot con tabella; non misura di aggiornamento odierno, non allerta anticipata |
| RFI — https://www.rfi.it/it/news-e-media/infomobilita.html | Avvisi rete e lavori, diverso dal singolo treno di Viaggiatreno | Pagina standard, risorsa tracking osservata; non misurata |
| Organic Maps — https://organicmaps.app/ | Preparazione reale di navigazione offline, complemento ai planner web | Progetto/app da installare e mappe da scaricare; non frontend web né prova indipendente delle dichiarazioni privacy |
| Dillo — https://dillo-browser.org/ | Browser libero per hardware modesto, utile per collaudo e accesso locale | Progetto da installare, non verificato su dispositivo; dominio dillo.org non più del progetto secondo il sito |
| Wikivoyage — https://it.wikivoyage.org/wiki/Pagina_principale | Guida collaborativa in italiano, alternativa editoriale ai portali commerciali | Pagina con indice recuperata, non misurata; non fonte ufficiale di sicurezza |
| Viaggiare Sicuri — https://www.viaggiaresicuri.it/ e https://www.esteri.it/it/unita_crisi/ | Fonte istituzionale per viaggi esteri che mancava, distinta da CCISS | Ministero conferma endpoint, pagina diretta senza testo estraibile; JS e funzionalità non verificati |

Lobsters (https://lobste.rs/) era già presente: aggiornato b157, non aggiunto due volte. Il validatore ha intercettato il tentativo di duplicazione. Fonti della ricerca Dillo FOSDEM 2025 https://dillo-browser.org/fosdem-2025/ e documentazione del progetto Mwmbl; nessuna collezione o codice copiati. Miniflux già presente: confermato progetto self-host con PostgreSQL o hosting a pagamento, non reader pubblico immediato (https://miniflux.app/).

## Correzioni e monitoraggio del 13 dicembre

- **XCancel**: https://xcancel.com/ restituisce nello snapshot un avviso del gestore di sospensione fino a nuovo avviso. Il repository originale Nitter https://github.com/zedeus/nitter risulta archiviato il 9 ottobre 2026; README documenta contestazione del 24 agosto. Archiviato b074, non promossa alcuna istanza alternativa senza nuova prova. Non si può escludere una futura riapertura. ID riservato e stelle v3 inattive conservate.
- **68k.news**, CNN Lite, CloudTube: accesso documentale inconcludente, non prova di cessazione. 68k declassato da essenziale/rete debole, peso e JS ignoti; CNN segnalato fragile. Non sostituire automaticamente con mirror. CBC Lite citato da Perkins e directory, ma endpoint bloccato allo strumento; resta candidato.
- **Textise**: https://www.textise.net/ documenta limiti anti-bot e cookie wall. Tolto dai prioritari, JS ignoto, resta proxy pubblico. **gdir** https://gdir.telae.net/ dichiara No-JS, percorso non testato; chiarito che non è ufficiale Google, tolta etichetta essenziale. **Invidious** indice non è playback, tolta etichetta rete debole. **Foreca** https://foreca.mobi/ include icone e iframe di tracking nello snapshot, JS ignoto. Queste correzioni non derivano da misure di peso.
- **FrogFind** dichiara DuckDuckGo come motore sottostante, non indice indipendente; Marginalia consiglia Old Search ai browser testuali. Wiby, DDG Lite, NPR, Televideo, Gutenberg, Hacker News e Old Reddit: pagine/indici recuperati, non prove funzionali. Wttr e Viaggiatreno ancora inconcludenti, restano da verificare su rete reale. Link a Quora non testato.
- **Bird.makeup e LibMedium**: home/form recuperati (https://bird.makeup/ e https://libmedium.batsense.net/), non provati accesso upstream o conversione; fallback, niente dati privati. CCISS https://www.cciss.it/ non accessibile, ma MIT https://www.mit.gov.it/ ne documenta lo scopo stradale. Corretto nome nella candidata precedente; ora aggiunta fonte distinta della Farnesina.
- **Recuperi 1.0**: HotelAlerts (avvisi email/SMS, eventuale piano a pagamento), FileTransfer (invio file, non testato), FlightStats (funzioni gratuite/premium), Edenred4You (account), Postal Ninja (aggregatore con JS richiesto per molte funzioni, preferire sito corriere per dati privati), forum Telefonino.net (inconcludente). Sei riesaminati documentalmente; restanti 15 da verificare. Non rimossi servizi personali standard senza motivazione.
- **Candidati non promossi**: RaiNews RSS https://www.rainews.it/rss (archivio indicizzato, elenco effettivo non visibile nello snapshot), libreria online Kiwix (blocco Anubis, non prova guasto), Gutenberg italiano (indice di oltre 3000 righe, già raggiungibile da Gutenberg), Ventusky (funzione cartografica sovrapposta a Meteoblue), Wikidata (complementare per dati strutturati ma non priorità per uso quotidiano), OpenBenches (utilità molto specialistica), altri frontend pubblici (istanze non verificate), utility generiche di testo (nessun vantaggio specifico sufficientemente provato). Nessun nuovo proxy login o mirror Nitter. Non dichiarare alternative No-JS senza prova.

## Decisioni consolidate del ciclo 11 dicembre (storia e riferimenti)

## P0: correzioni concrete

| Voce | Esito | Motivo / fonte |
|---|---|---|
| Farside (home, Redlib, Invidious) | Archiviare tre URL, non proporli come operativi | Il gestore documenta la dismissione; repo archiviato 19 agosto 2026. https://github.com/benbusby/farside/blob/main/index.html e https://github.com/benbusby/farside |
| Redlib | Nuovo elenco istanze del progetto; alias vecchio redirect per le stelle | https://github.com/redlib-org/redlib-instances ; il progetto mantiene l'elenco, non garantisce le singole istanze |
| Invidious | Preferire URL documentale diretto; vecchi URL registrati come alias | https://docs.invidious.io/instances/ ; il vecchio indice reindirizza qui nella fonte; non verificato playback |
| Marginalia | Aggiornare URL a https://marginalia-search.com/; tenere anche Old Search | La pagina https://search.marginalia.nu/ reindirizza alla nuova, raccomanda old-search per browser testuali. Funzione ricerca non provata |
| Whoogle storico | Non ripristinare | Chiusura dichiarata 24 luglio 2026, repo archiviato 14 agosto: https://github.com/benbusby/whoogle-search/blob/main/README.md |
| Gmail Basic HTML | Non ripristinare; mantenere ufficiale | Ritiro annunciato per gennaio 2024: https://support.google.com/mail/thread/234876719/basic-html-mode-is-no-longer-an-option?hl=en ; gli altri vecchi endpoint non attestati |
| XCancel / Nitter (decisione storica, superata il 13 dicembre) | XCancel allora fallback fragile, Nitter storico in archivio | Sospensioni riportate 15 settembre 2026, https://www.theregister.com/personal-tech/2026/09/15/twitter-workaround-worked-around-again-xs-lawyers-cancel-xcancel-again/5296581 ; fonti successive discordanti sulla riapertura (https://monero.observer/x-corp-demands-permanent-takedown-of-nitter/). Non certificare stato attuale; verificare direttamente |
| Mojeek/Brave/Startpage/TikTok | Rimuovere flag rischio storico incoerente dove non motivato; non assegnare ok | Distinguere rischio da ruolo, provenienza e operatività. Brave/Startpage rimangono motori principali standard; classificazioni non misurate |
| Textise/gdir | Marcare proxy pubblico e rischio | Il reader rimuove risorse da pagine recuperate; gdir dichiara interfaccia senza JS; funzione non provata. Non inviare dati privati. https://www.textise.net/ ; https://gdir.telae.net/ |

## Nuove voci dell’11 dicembre (5): valore aggiunto e limiti

| Servizio | Decisione / confronto | Fonte e limiti |
|---|---|---|
| Wikipedia italiano | Aggiungere fonte ufficiale diretta, mancava nonostante Wikimore | https://it.wikipedia.org/ ; pagina consultata, non misurato peso, non classificata Lite/No-JS |
| Arpae previsioni regionali | Aggiungere fonte regionale testuale, complementare a wttr/Foreca | https://www.arpae.it/it/temi-ambientali/meteo/previsioni-meteo/previsioni-meteo-regionali/previsioni-regionali ; pagina e descrizione istituzionale documentate, non testata compatibilità |
| Protezione Civile bollettino | Aggiungere fonte ufficiale allerte, funzione diversa dal meteo commerciale | https://mappe.protezionecivile.gov.it/it/mappe-rischi/bollettino-di-criticita/ ; bollettino datato 11 dicembre trovato; non sostituisce istruzioni autorità; non classificato Lite |
| Redlib elenco | Aggiungere sostituto indipendente da Farside | https://github.com/redlib-org/redlib-instances ; indice, non viewer, istanze da verificare |
| Kiwix progetto | Aggiungere strumento per preparare letture davvero offline, diverso da semplice proxy | https://kiwix.org/en/about/ ; https://get.kiwix.org/en/solutions/applications/kiwix-reader/ ; lettore ZIM e download anticipato, potenzialmente grande. Non chiamarlo servizio web leggero già operativo |

## Nucleo prioritario, osservazioni del ciclo precedente: osservazioni documentali, non collaudo

| Endpoint | Evidenza / limite |
|---|---|
| DuckDuckGo Lite | https://lite.duckduckgo.com/ recuperata (redirect /lite/); query non provata |
| Marginalia | Redirect e raccomandazione Old Search, vedi sopra |
| Wiby | https://wiby.me/ modulo di ricerca recuperato |
| FrogFind | https://frogfind.superglobalmegacorp.com/ modulo ricerca recuperato; non provata conversione |
| Textise | https://www.textise.net/ istruzioni recuperate; servizio di conversione non provato |
| Hacker News | https://news.ycombinator.com/ indice recuperato, crawl del giorno |
| NPR | https://text.npr.org/ indice testuale recuperato, snapshot agosto 2026 |
| 68k.news | Non accessibile allo strumento web: ricontrollare, fallback fragile, non prova guasto |
| Televideo | https://www.televideo.rai.it/televideo/pub/solotesto.jsp pagina 100 recuperata |
| Gutenberg | https://www.gutenberg.org/ catalogo e form recuperati |
| Foreca | https://foreca.mobi/ pagina mobile recuperata, località di default variabile |
| wttr Rimini | https://github.com/chubin/wttr.in documenta formati terminale/HTML/PNG; endpoint Rimini non accessibile allo strumento. Non testato |
| gdir | https://gdir.telae.net/ form, No-JS dichiarato dal gestore; percorso non provato |
| Viaggiatreno Light | Endpoint non accessibile allo strumento; ricontrollo manuale richiesto |
| Invidious | Lista ufficiale recuperata; non prova playback |
| Old Reddit | https://old.reddit.com/ indice recuperato, peso e No-JS non misurati |
| DuckDuckGo Quora | Query dedicata non accessibile allo strumento; non prova guasto |

I due tentativi HTTP diretti su DuckDuckGo e Marginalia sono falliti nella risoluzione DNS dell'ambiente; non attribuire il problema ai siti. Audit prioritario reale in CI separata, poi audit pubblico completo e verifica funzionale manuale. Le categorie sensibili sono escluse dal checker, da controllare via fonti ufficiali senza login/transazioni. Non dedurre dai risultati testuali la disponibilità in Italia o in altri Paesi.

## Recuperi storici e candidati non promossi

Nel ciclo precedente sono stati ripristinati 21 servizi distinti presenti solo nella 1.0 (tra cui Wired, MondoInTasca, BlaBlaCar, Europcar, Ticketone, Hotels.com, TripIt, servizi meteo, tracking, Wttr immagine/guida, FileTransfer). Si tratta di recuperi editoriali prudenti per evitare perdite di utilità, **non verificati operativamente**. Il forum con indirizzo telefonino.net viene chiamato Telefonino.net, non HDBlog. Nove URL ricondotti a endpoint equivalenti già nel catalogo (mappa completa in JSON). Gli altri 39 restano in archivio; non riaggiungere vecchi proxy/servizi account senza prova concreta. Recuperi da riesaminare, soprattutto HotelAlerts e servizi storici non documentati in questa ricerca.

CBC Lite: fonte di scoperta https://www.perkins.org/resource/5-free-accessible-news-apps-low-vision/ e https://github.com/localjo/awesome-text-only-news ; https://www.cbc.ca/lite/ non accessibile allo strumento. Candidato, non aggiunto. La libreria web Kiwix https://browse.library.kiwix.org/ ha restituito un blocco Anubis allo strumento: non classificare come guasto, non promuovere come No-JS; aggiunto invece il progetto/documentazione. Wikipedia mobile: link presente sul sito principale ma accesso allo strumento inconcludente; nessuna duplicazione del sito ufficiale per principio. Nitter/XCancel: non aggiungere una serie di mirror solo sulla base di liste non verificate.

Lacune: notizie italiane realmente testuali (Televideo è un buon riferimento), lettura di contenuti social senza dipendere da un unico redirector, navigazione su browser vintage, servizi di traduzione senza JS effettivi. Da approfondire con prove riproducibili, non con una lista indiscriminata. Nessuna alternativa emersa che meriti l'aggiunta di decine di voci. Non riproporre Farside o Whoogle come attivi senza evidenze nuove e specifiche.

## Fonti metodologiche

WCAG 2.2 https://www.w3.org/TR/WCAG22/ (reflow e target size come riferimento, non certificazione); MDN https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage (comportamento file URL non definito); documentazione Actions https://docs.github.com/en/actions/tutorials/build-and-test-code/python e https://docs.github.com/en/actions/tutorials/store-and-share-data . Fonti consultate tramite ricerca web, con snapshot variabili; non copiate codebase o cataloghi.
