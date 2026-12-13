# Audit e curatela — 13 dicembre 2026, revisione r4

## Esito attuale

Baseline r2: 226 record; r3 solo regola normativa. L’autore ha poi autorizzato gli indici e richiesto di rimuovere Debian Manpages. Riesaminati tutti i 226 record per la funzione dichiarata (nome, URL, descrizione, tipo ed evidenze pregresse), non per funzionamento effettivo. 221 attivi = 226 − 6 + 1, di cui 13 indici e 208 destinati a servizi diretti. 85 con osservazioni documentali (anche inconcludenti), 136 senza. Stato operativo unchecked per tutti. 10 record archiviati complessivi, 4 pregressi e 6 nuovi. Tutti gli ID e gli URL storici sono riconciliati. Il campo admission è distinto da evidence e last_checked. Nessuna prova di No-JS o peso dei siti esterni. Le fonti sono snapshot recuperati il 13 dicembre, anche vecchi di mesi; non costituiscono accessi HTTP live da questa macchina.

### Archiviazioni r4

| ID | Voce | Motivo |
|---|---|---|
| b230 | Debian Manpages | Rimozione esplicita dell’autore; non è un giudizio di qualità. |
| b225 | Organic Maps | Richiede app e download delle mappe. |
| b226 | Dillo | Browser da installare. |
| b216 | Kiwix – homepage | Lettore da installare; biblioteca online https://library.kiwix.org/ nello snapshot bloccata da Anubis, non dedurre cessazione. |
| b073 | RSS-Bridge Twitter/X V2 | Guida di configurazione, non viewer né indice di servizi. Resta il bridge web b017. |
| b192 | Wttr Help | Guida alle opzioni, non previsione né indice di servizi. Restano endpoint testo e PNG per Rimini. |

I record interi sono conservati in baseline/retired-v2.json; il nome del file è storico. Lo stato retired qui significa esclusione editoriale, non guasto. Per b192 aggiornato anche il ledger 1.0. Debian Manpages non va riproposto senza riapertura esplicita.

### Quattro aggiornamenti di endpoint (ID preservati, URL precedenti come alias)

| Voce | Destinazione / evidenza | Limiti |
|---|---|---|
| Piped b066 | https://github.com/TeamPiped/documentation/blob/main/content/docs/public-instances/index.md — wiki https://github.com/TeamPiped/Piped/wiki/Instances rinvia a questa lista | Indice di API, non frontend; il progetto raccomanda https://piped.video/ (pagina JS-only nello snapshot), riproduzione non collaudata. |
| FreshRSS b125 | https://freshrss.org/cloud-providers.html — elenco ufficiale di istanze e hosting | https://rss.cheredeprince.net/ e https://freshrss.prodottoinrete.com/ negli snapshot non accettano registrazioni; https://rss.hostux.net/ restituisce contenuto incongruente (non dedurre compromissione). Nessuna istanza promossa né iscrizione. |
| Miniflux b131 | https://reader.miniflux.app/ — login estratto; https://miniflux.app/hosting.html | Hosting a pagamento; niente installazione, nessun accesso autenticato. |
| SourceHut b158 | https://sr.ht/projects — elenco e paginazione estratti, link dalla homepage https://sourcehut.org/ | Indice dei progetti direttamente consultabile, snapshot datato. |

Gli indici 4get, SearXNG, LibreTranslate, Alternative Front-Ends, Invidious, Redlib, LibRedirect, Kagi Small Web, ANSA RSS e Televideo RSS restano ammessi. Consultati https://4get.ca/instances, https://searx.space/, https://docs.libretranslate.com/community/mirrors/, https://docs.invidious.io/instances/, https://github.com/redlib-org/redlib-instances, https://github.com/libredirect/instances e https://www.televideo.rai.it/televideo/pub/rsslista.jsp. Non sono prove di funzionamento dei servizi collegati. 4get diretto https://4get.ca/ mostra il modulo ma query rappresentativa non recuperabile: non aggiunto. Peso/JS di alcuni indici riclassificato ignoto anziché dedotto.

### Nuovo inserimento

**Low-tech Magazine – italiano** b232 — https://solar.lowtechmagazine.com/it/ : indice e articolo https://solar.lowtechmagazine.com/it/2024/02/how-to-build-a-small-solar-power-system/ estratti in italiano. Lettura documentale riuscita; contenuti originali su tecnologie a basso consumo, longevità e risorse; complementare alla sezione Tecnologia. Il sito avvisa che può essere offline (server solare): flag rischio, non essenziale. Non attestati peso attuale e No-JS. Non copiare contenuti nel catalogo.

### Altre osservazioni e candidati

- Bird.makeup https://bird.makeup/ : form per handle e profilo, non soltanto progetto; profilo non richiesto, dipendenza X. FacilMap https://facilmap.org/ dichiara JS necessario. Transitous https://transitous.org/ elenca client, https://transitous.org/privacy/ descrive widget incorporato; routing non provato, conservazione provvisoria. OpenWeather https://openweathermap.org/ mostra ricerca città e sezione previsioni, dati non disponibili nello snapshot; conservazione provvisoria. Nessuna promozione di stato.
- HRW text https://text.hrw.org/ : indice testuale recuperato, apertura articolo non riuscita; candidato, non aggiunto. CBC Lite https://lite.cbc.ca/ e International Headlines https://intlheadlines.com/ : recupero inconcludente, non aggiunti. Cartes https://cartes.app/ : interstitial anti-bot, non aggirato. Kiwix Library resta candidata, non aggiunta. Inoreader https://www.inoreader.com/ documenta login e funzioni RSS, ma non necessario affiancarlo ora a Miniflux e TheOldReader. Feedly https://feedly.com/i/welcome rinvia a portale threat intelligence, non aggiunto. Nessuna nuova alternativa video o traduzione verificata in modo adeguato. Ricerca mirata in fonti di progetto, inglese/italiano e directory specialistiche; non audit operativo dei 221 URL.
- Checker locale: DDG Lite, Marginalia e Wiby tutti inconcludenti per DNS, non dichiarati guasti. GitHub Actions resta gate aperto.

## Storico delle evidenze precedenti (r2 e cicli precedenti)

Le sezioni seguenti documentano decisioni al tempo del ciclo indicato; lo stato attivo corrente è quello sopra e nel JSON. In particolare Debian Manpages, Kiwix, Organic Maps, Dillo, guida RSS-Bridge e Wttr Help sono ora archiviati.

## Nuove voci r2 (3)

| Voce / fonte | Valore | Limite |
|---|---|---|
| Televideo RSS — https://www.televideo.rai.it/televideo/pub/rsslista.jsp | Fonte pubblica italiana complementare ad ANSA RSS e Televideo solo testo; indice con sezioni economia, ultima ora, Italia, mondo | Feed individuali non provati; aggregatore necessario; peso e JS ignoti |
| Debian Manpages — https://manpages.debian.org/ | Manuali Linux dei pacchetti in HTML, selezione per versione/comando; copre documentazione operativa assente | Snapshot 10 agosto; query e peso non provati; non aggiunto anche man7 per limitare sovrapposizione |
| LibRedirect instances — https://github.com/libredirect/instances | Indice multi-progetto con elenco JSON per individuare alternative a frontend caduti; complemento agli indici specifici Redlib/Invidious | Non è un viewer né certifica istanze. Fallback, rischio, peso/JS ignoti; non richiede installazione per consultare il repository |

## Correzioni e controesempi r2

- Search My Site: il gestore descrive indice moderato di siti personali e software aperto (https://searchmysite.net/). DDG HTML dichiara ricerca senza JS (https://html.duckduckgo.com/html/); Mojeek dichiara indice indipendente e non tracking (https://www.mojeek.com/). Nessuna query collaudata o audit privacy. SearXNG https://searx.space/ è indice con metriche dichiarate, non motore diretto: peso riclassificato ignoto.
- BreezeWiki https://breezewiki.com/ documenta i mirror e rimozione di risorse; mantenuto come proxy/fallback. RSS-Bridge https://github.com/RSS-Bridge/rss-bridge è progetto attivo nello snapshot, non prova dell'istanza bridge01; TwitterV2 https://github.com/RSS-Bridge/rss-bridge/blob/master/docs/10_Bridge_Specific/TwitterV2.md chiarisce dipendenze e token per certi contenuti, non viewer pronto. Mozhi https://github.com/searxng/searxng/blob/master/searx/settings.yml elenca più endpoint ma l'istanza salvata non era estraibile; Wikimore https://wp.dc09.ru/ inconcludente. Mantenuti come fallback, non dichiarati guasti. Textise https://www.textise.net/ ribadisce limiti anti-bot e cookie wall. CNN Lite e 68k ancora inconcludenti, non promossi né eliminati.
- Legible News https://legiblenews.com/ (snapshot 9 agosto) e Alterslash https://alterslash.org/ documentano notizie e digest; The Brutalist Report https://brutalist.report/ mostra numerose sezioni (1776 righe estratte), non equivale a pagina leggera. Peso ignoto. Apertium https://wiki.apertium.org/wiki/Interfaces documenta app React; Wiktionary https://www.wiktionary.org/ offre più lingue, non provata ricerca No-JS. Non emersa traduzione web No-JS affidabile da promuovere.
- Nominatim https://nominatim.openstreetmap.org/ui/search.html titolo demo senza testo nello strumento, e StartRomagna https://infobus.startromagna.it/ con ricerca fermate e geolocalizzazione opzionale: peso ignoto, mantenuti. OSM https://www.openstreetmap.org/ e RaiNews https://www.rainews.it/ confermati come fonti dirette, funzionalità non provate.
- I restanti 15 recuperi storici sono ora documentati singolarmente nel JSON. In particolare OpenWeather https://openweathermap.org/ è orientato alle API, non una previsione diretta; Yahoo Search https://it.search.yahoo.com/ ha mostrato una schermata di consenso, TripIt https://www.tripit.com/ analoga frizione; TicketOne https://www.ticketone.it/ dichiara gran parte delle funzioni dipendente da JS. Wttr help https://wttr.in/:help documenta formati, ma PNG Rimini non estraibile. MSN Meteo inconcludente. AccuWeather, ilMeteo, Weather Underground, BlaBlaCar, Europcar, Hotels.com, Wired, MondoInTasca hanno pagine estratte, non prove di funzionalità; fonti esatte nelle rispettive evidence. Non rimuovere standard utili senza consenso/motivo.

## Candidati r2 non promossi

- https://www.plainews.com/about, https://intlheadlines.com/about/, https://plaintext.today/about e https://urgent.news/about: aggregatori testuali/riassunti; utilità aggiuntiva rispetto a Legible News e Brutalist non sufficientemente dimostrata; priorità alle fonti dirette e alla verifica editoriale, non moltiplicare riassunti. Ricerca esplorativa https://greycoder.com/a-list-of-text-only-new-sites/ e https://github.com/localjo/awesome-text-only-news; nessuna raccolta copiata.
- https://man7.org/linux/man-pages/: fonte utile, ma scelta Debian Manpages per ampiezza pacchetti/versioni; https://www.rfc-editor.org/ e https://www.iana.org/domains/root/db: risorse tecniche attendibili, troppo specialistiche per questa raccolta personale generalista; https://open-meteo.com/en/docs è API interessante ma non portale leggero già pronto per uso quotidiano. Gutenberg indice italiano ancora raggiungibile dal sito principale, nessuna nuova duplicazione. MyMemory non estraibile, non reintegrato; CBC Lite e libreria Kiwix ancora da verificare. Nessun nuovo mirror Nitter, nessuna nuova estensione obbligatoria.

## Stato delle decisioni precedenti (storico)

### Nuove voci del primo ciclo del 13 dicembre (11)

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

### Correzioni e monitoraggio del primo ciclo del 13 dicembre

- **XCancel**: https://xcancel.com/ restituisce nello snapshot un avviso del gestore di sospensione fino a nuovo avviso. Il repository originale Nitter https://github.com/zedeus/nitter risulta archiviato il 9 ottobre 2026; README documenta contestazione del 24 agosto. Archiviato b074, non promossa alcuna istanza alternativa senza nuova prova. Non si può escludere una futura riapertura. ID riservato e stelle v3 inattive conservate.
- **68k.news**, CNN Lite, CloudTube: accesso documentale inconcludente, non prova di cessazione. 68k declassato da essenziale/rete debole, peso e JS ignoti; CNN segnalato fragile. Non sostituire automaticamente con mirror. CBC Lite citato da Perkins e directory, ma endpoint bloccato allo strumento; resta candidato.
- **Textise**: https://www.textise.net/ documenta limiti anti-bot e cookie wall. Tolto dai prioritari, JS ignoto, resta proxy pubblico. **gdir** https://gdir.telae.net/ dichiara No-JS, percorso non testato; chiarito che non è ufficiale Google, tolta etichetta essenziale. **Invidious** indice non è playback, tolta etichetta rete debole. **Foreca** https://foreca.mobi/ include icone e iframe di tracking nello snapshot, JS ignoto. Queste correzioni non derivano da misure di peso.
- **FrogFind** dichiara DuckDuckGo come motore sottostante, non indice indipendente; Marginalia consiglia Old Search ai browser testuali. Wiby, DDG Lite, NPR, Televideo, Gutenberg, Hacker News e Old Reddit: pagine/indici recuperati, non prove funzionali. Wttr e Viaggiatreno ancora inconcludenti, restano da verificare su rete reale. Link a Quora non testato.
- **Bird.makeup e LibMedium**: home/form recuperati (https://bird.makeup/ e https://libmedium.batsense.net/), non provati accesso upstream o conversione; fallback, niente dati privati. CCISS https://www.cciss.it/ non accessibile, ma MIT https://www.mit.gov.it/ ne documenta lo scopo stradale. Corretto nome nella candidata precedente; ora aggiunta fonte distinta della Farnesina.
- **Recuperi 1.0**: HotelAlerts (avvisi email/SMS, eventuale piano a pagamento), FileTransfer (invio file, non testato), FlightStats (funzioni gratuite/premium), Edenred4You (account), Postal Ninja (aggregatore con JS richiesto per molte funzioni, preferire sito corriere per dati privati), forum Telefonino.net (inconcludente). Sei riesaminati nel primo ciclo; i restanti 15 hanno ricevuto osservazioni in r2 (non prove operative). Non rimossi servizi personali standard senza motivazione.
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

Nel ciclo precedente sono stati ripristinati 21 servizi distinti presenti solo nella 1.0 (tra cui Wired, MondoInTasca, BlaBlaCar, Europcar, Ticketone, Hotels.com, TripIt, servizi meteo, tracking, Wttr immagine/guida, FileTransfer). Si tratta di recuperi editoriali prudenti per evitare perdite di utilità, **non verificati operativamente**. Il forum con indirizzo telefonino.net viene chiamato Telefonino.net, non HDBlog. Nove URL ricondotti a endpoint equivalenti già nel catalogo (mappa completa in JSON). Gli altri 39 restano in archivio; non riaggiungere vecchi proxy/servizi account senza prova concreta. Tutti i 21 recuperi hanno ora osservazioni documentali; restano da collaudare operativamente, incluso HotelAlerts.

CBC Lite: fonte di scoperta https://www.perkins.org/resource/5-free-accessible-news-apps-low-vision/ e https://github.com/localjo/awesome-text-only-news ; https://www.cbc.ca/lite/ non accessibile allo strumento. Candidato, non aggiunto. La libreria web Kiwix https://browse.library.kiwix.org/ ha restituito un blocco Anubis allo strumento: non classificare come guasto, non promuovere come No-JS; aggiunto invece il progetto/documentazione. Wikipedia mobile: link presente sul sito principale ma accesso allo strumento inconcludente; nessuna duplicazione del sito ufficiale per principio. Nitter/XCancel: non aggiungere una serie di mirror solo sulla base di liste non verificate.

Lacune: notizie italiane realmente testuali (Televideo è un buon riferimento), lettura di contenuti social senza dipendere da un unico redirector, navigazione su browser vintage, servizi di traduzione senza JS effettivi. Da approfondire con prove riproducibili, non con una lista indiscriminata. Nessuna alternativa emersa che meriti l'aggiunta di decine di voci. Non riproporre Farside o Whoogle come attivi senza evidenze nuove e specifiche.

## Fonti metodologiche

WCAG 2.2 https://www.w3.org/TR/WCAG22/ (reflow e target size come riferimento, non certificazione); MDN https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage (comportamento file URL non definito); documentazione Actions https://docs.github.com/en/actions/tutorials/build-and-test-code/python e https://docs.github.com/en/actions/tutorials/store-and-share-data . Fonti consultate tramite ricerca web, con snapshot variabili; non copiate codebase o cataloghi.
