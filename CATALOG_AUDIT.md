# Audit e curatela del catalogo — candidata 3.0 r11, 13 dicembre 2026

## Esito corrente r11

Proposta r11 approvata dall’autore con eccezioni: **non inserire MIT OpenCourseWare To Go né iNaturalist; conservare Textise e Plaintext Today**. Da 250 a 251 attivi (+10, −9), 237 diretti e 14 indici. Nessun URL privato importato. Tutti gli attivi hanno almeno un’osservazione, anche inconcludente, e stato unchecked. Due URL aggiornati con alias e ID conservati.

### Inserimenti approvati

| ID | Destinazione | Evidenza documentale, non prova funzionale |
|---|---|---|
| b276 | https://commons.wikimedia.org/wiki/Pagina_principale | Pagina italiana e ricerca recuperate; licenze per singolo file. |
| b277 | https://archive.org/ | Homepage dichiara JS necessario; distinto da Wayback Machine. |
| b278 | https://time.is/ | Orologio e città recuperati, precisione non misurata. |
| b279 | https://www.timeanddate.com/ | Menu strumenti calendario/fusi/astronomia recuperato. |
| b280 | https://www.gazzettaufficiale.it/ | Indice con pubblicazione del 12 dicembre 2026, consultazione testo/PDF documentata. |
| b281 | https://www.ilportaleofferte.it/portaleOfferte/ | Redirect ufficiale e funzione Confronta recuperati. |
| b282 | https://www.consumienergia.it/portaleConsumi/ | Redirect ufficiale e menu consumi recuperati, nessun accesso. |
| b283 | https://www.raiplaysound.it/ | Catalogo e radio elencate, nessuna riproduzione provata. |
| b284 | https://radio.garden/ | Avviso JS obbligatorio, audio non provato. |
| b285 | https://www.rfc-editor.org/search/ | Dichiarazione del gestore: gran parte del sito senza JS, alcune funzioni lo richiedono. Ricerca non provata. |

I dieci hanno peso unknown; JS required solo b277/b284, optional b285, gli altri unknown. Gli indirizzi sono anche le fonti pubbliche del riesame. Non attribuire licenze o risultati del test del catalogo ai siti esterni. Non aggiungere ocwtogo.mit.edu e inaturalist.org senza nuova esplicita decisione.

### Archiviazioni editoriali (non dichiarazioni di cessazione)

| ID | Servizio | Ragione |
|---|---|---|
| b199 | Yahoo Search | Ridondanza, consenso cookie documentato. |
| b197 | MSN Meteo | Ridondanza, utilità aggiuntiva non documentata. |
| b203 | FlightStats | Sovrapposizione FlightAware, ricerca non provata. |
| b204 | HotelAlerts | Funzione specialistica, utilità marginale per raccolta e prova mancante. |
| b144 | Google Travel | Sovrapposizione, avviso browser incompatibile. |
| b016 | LibMedium | Proxy fragile non collaudato. |
| b075 | CloudTube | Riproduzione e No-JS non confermati; classificazione archiviata JS unknown. |
| b022 | Google News – 68k | Aggregatore storico fragile, prova mancante. |
| b211 | Postal Ninja | Ridondanza con 17Track/ParcelsApp, tracking di terzi. |

Record interi in `baseline/retired-v2.json`, ora 33; ledger v1 riconciliato. Nessun trasferimento automatico delle stelle a servizi diversi. Le nove rimozioni sono scelte editoriali attuative della proposta approvata, reversibili dietro revisione motivata, non nuove esclusioni esplicite dell'autore. Textise e Plaintext Today sono protetti da rimozioni editoriali non autorizzate.

### Riesame di tutti i dieci interventi proposti sui servizi

- Normattiva b249: da indice codici alla homepage con ricerca generale, https://www.normattiva.it/ (snapshot del 9 dicembre circa, menu codici ancora presente). Riclassificato direct/official, vecchio URL alias.
- FamilySearch b262: https://www.familysearch.org/it/search/ modulo italiano recuperato; alias inglese preservato, nessuna ricerca nominativa o autenticazione.
- Transitous b059: https://transitous.org/ e https://github.com/public-transport/transitous/wiki/Transitous-Widget documentano widget e ricerca sul sito, e Vahrplan è un client; nessun percorso collaudato. Conservato, non aggiunto duplicato. Privacy: https://transitous.org/privacy/ .
- OpenWeatherMap b193: https://openweathermap.org/weathermap e https://m.openweathermap.org/ mostrano impostazione API/aziendale; quest'ultimo ha campo ricerca città ma dati non disponibili nello snapshot; https://openweathermap.org/city/3169361 non recuperato. Non trovato endpoint previsioni diretto verificato. Mantenuto provvisoriamente come fragile, da confermare o archiviare; alternative esistenti wttr/Foreca.
- Piped b066: https://piped.video/ dichiara JS; nessuna riproduzione provata. Conservato indice, non aggiunto endpoint non collaudato.
- Facebook Mobile b086: https://m.facebook.com/ avviso browser non supportato; fragile, nessun vantaggio Lite verificato. Mantenuto per controllo manuale.
- LibreTranslate b037: https://libretranslate.com/ recupera interfaccia ma con placeholder JS; classificato required; traduzione senza API key non dimostrata. Conservato.
- Feedly b275: https://feedly.com/i/ messaggio failed to load; mantenuto come chiesto, nessun login.
- CloudTube b075: archiviato, No-JS non confermato (vedi sopra).
- Plaintext Today b252: lo snapshot diretto mostra 5 aprile 2026, ma risultato indicizzato più recente della homepage datato **7 dicembre 2026**, oltre alle pagine https://plaintext.today/2026/11/19 e https://plaintext.today/2026/11/22 . Continuità giornaliera ancora non provata; mantenuto. Non interpretare snapshot vecchio come abbandono.
- Textise b018: https://www.textise.net/ interfaccia e istruzioni recuperate, dichiarati problemi con cookie wall e anti-bot. Mantenerlo; nessuna conversione provata e non inviare URL privati.

### Core e ricerca

Core provvisorio: 23 voci candidate sulla base di Lite/Ultra-lite oppure No-JS storico/editoriale, esclusi fragili, JS required, stato degraded/unreachable e categorie sensibili. Non certifica prestazioni né operatività; selezione da migliorare con prove. Tutte le 251 voci restano in Full, Lite e Netscape. Rimossi 960 tag duplicati o non semantici dai record attivi conservando lista precedente in legacy.tags_before_r11, etichette funzionali generate dai campi correnti. Nessuna rimozione di note di sicurezza per risparmiare byte. Indice macroaree senza riordinare sottosezioni; archivi recuperabili da mappa URL→ID inattivo incorporata, prevalenza degli alias attivi espliciti.

### Gate

DNS ancora bloccato nel tentativo su DuckDuckGo Lite; file Chromium bloccato da policy. Test Firefox/WebKit predisposti in CI, eseguibili non disponibili localmente. Tutti i 47 unittest e fixture Chromium PASS. Nessuna verifica funzionale remota, nessun login, nessun trasferimento di documenti. Le nuove esclusioni per audit (MLOL, VirusTotal, FamilySearch, DoveSiamoNelMondo, Portale Consumi) sono precauzionali; non escludono uso manuale. Vedi TEST_RESULTS e SVILUPPO.

## Decisioni storiche r5–r10 (estratto del master r10, superato ove modificato da r11)

### 7.1 Decisioni vincolanti r5 e residui della coda autore

Esclusioni esplicite permanenti salvo riapertura: Kagi Small Web b218, RSS-Bridge bridge01 b017, Televideo RSS b229 (mantenere Televideo solo testo b027), LibreTranslate mirror b036 (mantenere diretto b037), The Old Reader b134, ANSA RSS b222 (mantenere ANSA b122), Edenred4You b201 (mantenere EdenRed beneficiari b181), Forum Telefonino.net b209, Seat 61 b152, Wired b210 sostituito da SyncMedia b233. Debian Manpages b230 rimane escluso. DuckDuckGo Lite b005 unico URL Lite generico, Quora b014 archiviato perché riproducibile con `site:quora.com`; mantenere variante HTML b004 distinta. Ordinamento alfabetico permanente per nome nelle sottosezioni, casefold/NFD/rimozione segni combinanti/ID, stesso in tutti gli export e filtri, senza JS o cambio ID. Aggiornamenti URL: Cycle Travel b050 → https://cycle.travel/map ; Alternative Front-Ends b063 → https://github.com/ParniDEO/alternative-front-ends-unofficial ; Autostrade b139 → https://www.autostrade.it/ ; OpenRouteService b056 → https://routing.heigit.org/ (dismissione vecchi client 16 novembre 2026 documentata). Nuovo SyncMedia richiesto, prova diretta inconcludente. Nuove fonti permanenti di ricerca: https://eink.link/ e https://alex.envs.net/ ; mantenere selezione motivata, non copiare raccolte. Nuovi MYmovies, Plain Text Sports, eink.link, UnScripted, Curlie, e-ink CLUB, ifconfig.io e SyncMedia documentati in CATALOG_AUDIT, non dichiarare collaudati live.

**Decisioni r6:** l’autore conferma https://wikimore.private.coffee/ funzionante: riattivare b020, vecchio https://wp.dc09.ru/ come alias e storico preservato; non confondere conferma dell’autore con test autonomo. Importare tutti i sette richiesti: Wayback Classic b241, eTools b242, Dotnom b243, CBC Lite b244, HackerWeb b245 (mantenere anche HN ufficiale), Skimfeed b246 e jsfree b247 (indice). Conservare queste scelte anche se parzialmente ridondanti; verifica funzionale aperta, nessuna attribuzione No-JS/peso non misurata. Non riproporli come candidati da inserire. jsfree è anche fonte di ricerca.

**Residui (riesame r8):** RetroGateway ora ammesso per richiesta r9 (vedi decisioni sotto); conversione da verificare. Skyview è principalmente strumento per thread, non equivalente generale; BskyViewer documenta visualizzazione pubblica, ma privacy/risultato non provati. Due istanze LibremDB documentate nuovamente non recuperabili. FrogFind.au e Scribe esaminati: il primo solo modulo indicizzato, il secondo espone avviso offline. Nessun equivalente ammesso senza prova. FrogFind b015, Anartia b068, LibremDB b077 archiviati prudenzialmente; non cessazione dimostrata. FrogFind.de: modulo recuperato, ricerca e conversione non provate; mantenere Wiby/DDG. Anartia: nessun equivalente Bluesky No-JS verificato; mantenere ufficiale b085. LibremDB: nessun proxy equivalente verificato; IMDb e MYmovies restano. Nuovo HeiGIT Routing, SyncMedia e Cycle Travel richiedono prova funzionale. Dettagli precedenti in CATALOG_AUDIT; non ripetere compiti chiusi come da fare.

**Decisioni r8:** mantenere tutte le voci r7; URL aggiornati con ID/alias: DeepL b034 traduttore italiano, Tuta b083 client browser ufficiale, JustWatch b166 Italia, Eurospin b182 redirect ufficiale, Wikisource b032 edizione italiana. Aggiunti TVmaze b248 (scheda serie recuperata) e Normattiva b249 (indice Costituzione e Codici, singolo atto inconcludente); classificazioni peso/JS unknown. Avvisi su Arena AI, ANSA, browser incompatibili e JS aggiornati. Non dichiarare i candidati r7 operativi: elenco e limiti in CATALOG_AUDIT. Le esclusioni e le autorizzazioni dell’autore restano intatte.

**Decisioni r9:** inserire e conservare RetroGateway b250 (https://www.retrogateway.net/), TrexFind b251 (https://www.trexfind.com/), Plaintext Today b252 (https://plaintext.today/), Plainews b253 (https://www.plainews.com/), International Headlines b254 (https://intlheadlines.com/) e Vahrplan b255 (https://vahrplan.de/). Tutti richiesti esplicitamente; peso/JS unknown, stato unchecked, nessuna conferma di funzionamento dell’autore implicita. Esclusioni nominative permanenti salvo riapertura: rssrdr (https://rssrdr.com/) e POST Online Media Lite (https://lite.poandpo.com/), mai attivati; non riproporre. Conservare tutti i 224 record r8; prova funzionale dei sei nuovi aperta, in particolare conversione RetroGateway, freschezza delle notizie e percorsi Vahrplan. Non riproporre i sei come candidati da inserire.

**Decisioni r10:** importare e mantenere WebDave, Lumo, Eurotopics, MLOL (portale Biblioteche di Romagna), Portale Antenati, VirusTotal, FamilySearch, PressReader, ScopriRete, CheckMyBus, FlixBus, Itabus, DoveSiamoNelMondo, Emilia-Romagna Turismo, Visit Romagna, Adriabus, Emilia-Romagna Cultura, Google Alerts, San Marino RTV e Feedly (b256–b275). Tutti richiesti esplicitamente; non importare altri servizi dall’archivio personale senza selezione o curatela motivata. Non includere l’archivio personale nei sorgenti. MLOL: portale locale collegato da ScopriRete; alcuni contenuti richiedono app. FamilySearch: pagina ricerca in inglese. Feedly: client /i/ con caricamento inconcludente. WebDave: elaborazioni locali dichiarate, non assenza di telemetria, vedere privacy policy. Prove funzionali ancora aperte. Conservare le categorie esistenti, esclusioni, ID e ordinamento.


## Esito storico r10

230 → 250 attivi; 20 inserimenti espliciti da selezione numerata dell'autore. Nessuna rimozione o modifica dei 230 record r9; 235 diretti, 15 indici. Nessun nuovo preferito non autorizzato. L'archivio personale originale non è incluso nel repository: importati solo i servizi selezionati, nessun URL privato, metadato personale o favicon. Tutti i 20 hanno evidenza documentale, non test funzionale; peso unknown, JS unknown salvo quattro con dipendenza documentata o tecnica evidente. Mantenute le 21 categorie.

| ID | Servizio e destinazione | Evidenza e limite |
|---|---|---|
| b256 | WebDave — https://webdave.app/ | Homepage indicizzata; privacy policy dichiara contatori aggregati first-party e funzioni locali WASM/WebGPU, non testate. Accesso diretto inconcludente. Fonte: https://webdave.app/privacy |
| b257 | Lumo – Proton — https://lumo.proton.me/ | Pagina recuperata, dichiara JavaScript obbligatorio; nessun prompt inviato, privacy non verificata autonomamente. Fonte: https://lumo.proton.me/ |
| b258 | Eurotopics — https://www.eurotopics.net/en/ | Snapshot del 10 agosto 2026 con rassegne e fonti; freschezza attuale e No-JS non collaudati. Fonte: https://www.eurotopics.net/en/ |
| b259 | MLOL – Biblioteche di Romagna — https://bibliotecheromagna.medialibrary.it/ | Il catalogo ufficiale ScopriRete collega questo portale locale MLOL; accesso diretto inconcludente. Documentazione https://medialibrary.it/solution/library; nessun prestito provato. Fonte: https://scoprirete.bibliotecheromagna.it/opac/.do |
| b260 | Portale Antenati — https://antenati.cultura.gov.it/ | Funzionalità documentata dal Ministero della Cultura; endpoint diretto inconcludente, nessuna ricerca nominativa. Fonte: https://archivi.cultura.gov.it/strumenti-di-ricerca-online/i-portali-tematici/portale-antenati |
| b261 | VirusTotal — https://www.virustotal.com/gui/ | Redirect ufficiale dal dominio base; pagina richiede JavaScript, nessun invio di file o URL. Fonte: https://www.virustotal.com/gui/ |
| b262 | FamilySearch — https://www.familysearch.org/en/search/ | Pagina di ricerca indicizzata e account gratuito documentato (https://articles.familysearch.org/hc/en-us/articles/41173396377115-Is-FamilySearch-free-to-use); nessuna ricerca personale o login. Fonte: https://www.familysearch.org/en/search/ |
| b263 | PressReader — https://www.pressreader.com/ | Guida istituzionale documenta uso via browser; accesso diretto inconcludente, nessuna autenticazione. Fonte: https://libraryguides.itu.int/pressreader/browser |
| b264 | ScopriRete — https://scoprirete.bibliotecheromagna.it/opac/.do | Catalogo, login e modulo recuperati; avviso JavaScript non abilitato. Nessuna ricerca o login. Fonte: https://scoprirete.bibliotecheromagna.it/opac/.do |
| b265 | CheckMyBus — https://www.checkmybus.it/ | Indice di tratte e descrizione del comparatore recuperati; nessuna ricerca o prenotazione. Fonte: https://www.checkmybus.it/ |
| b266 | FlixBus — https://www.flixbus.it/ | Navigazione e servizi recuperati; nessuna ricerca o prenotazione. Fonte: https://www.flixbus.it/ |
| b267 | Itabus — https://www.itabus.it/ | Navigazione, tratte e servizi recuperati; nessuna ricerca o prenotazione. Fonte: https://www.itabus.it/ |
| b268 | DoveSiamoNelMondo – Farnesina — https://www.dovesiamonelmondo.it/ | Pagina di accesso per privati e organizzazioni recuperata; nessun dato di viaggio inviato. Fonte: https://www.dovesiamonelmondo.it/ |
| b269 | Emilia-Romagna Turismo — https://emiliaromagnaturismo.it/it | Edizione italiana recuperata; homepage generica nello strumento rinviava alla versione inglese. Snapshot storico. Fonte: https://emiliaromagnaturismo.it/it |
| b270 | Visit Romagna — https://www.visitromagna.it/ | Homepage rinvia nello snapshot alla versione inglese, contenuti recuperati; percorso /it inconcludente, mantenuto URL originale. Fonte: https://www.visitromagna.it/ |
| b271 | Adriabus — https://www.adriabus.eu/ | Avvisi e collegamento alla ricerca orari recuperati; nessuna ricerca effettuata. Fonte: https://www.adriabus.eu/ |
| b272 | Emilia-Romagna Cultura — https://www.emiliaromagnacultura.it/ | Indice di contenuti culturali recuperato, snapshot agosto 2026. Fonte: https://www.emiliaromagnacultura.it/ |
| b273 | Google Alerts — https://www.google.com/alerts | Modulo impostazioni e login recuperati; nessun avviso creato. Fonte: https://www.google.com/alerts |
| b274 | San Marino RTV — https://www.sanmarinortv.sm/ | Indice di notizie recuperato; snapshot storico, nessuna prova di riproduzione. Fonte: https://www.sanmarinortv.sm/ |
| b275 | Feedly — https://feedly.com/i/ | Client ha restituito messaggio failed to load; documentazione RSS https://help.feedly.com/article/288-how-to-follow-a-feed-in-your-feedly-account. Non implica cessazione. Fonte: https://feedly.com/i/ |

Scelte editoriali: MLOL punta al portale Romagna ufficialmente collegato da ScopriRete, non alla homepage commerciale; non è garanzia di accesso. FamilySearch punta alla ricerca in inglese indicizzata, VirusTotal al redirect /gui/, Feedly al client /i/ (errore di caricamento), Emilia-Romagna Turismo all’edizione /it. Visit Romagna conserva la root. WebDave: distinguere elaborazione locale dichiarata da assenza di telemetria, non garantita (privacy policy menziona contatori). Nessun login, invio file, prompt, dati personali, creazione avvisi o acquisto. Non riclassificare come Lite/No-JS senza prova. Non confondere report r9 e r10.

## Esito storico r9 (non stato corrente)

224 → 230 attivi; sei inserimenti richiesti esplicitamente, zero rimozioni o modifiche ai record preesistenti. 215 diretti e 15 indici; 230 osservazioni individuali (anche inconcludenti), nessuna prova operativa nuova. Esclusi definitivamente salvo riapertura rssrdr e POST Online Media Lite; erano solo candidati, nessun record da archiviare.

| Servizio / ID | Osservazione web | Decisione |
|---|---|---|
| RetroGateway b250 | https://www.retrogateway.net/ — modulo di ricerca e URL, snapshot di quattro mesi fa | Inserito; proxy, non inviare dati sensibili; conversione non provata |
| TrexFind b251 | https://www.trexfind.com/ — recupero inconcludente | Inserito; ricerca da verificare |
| Plaintext Today b252 | https://plaintext.today/ — edizione 5 aprile 2026 recuperata | Inserito; continuità non attestata |
| Plainews b253 | https://www.plainews.com/ — interfaccia recuperata, contenuti dinamici non caricati | Inserito; lettura da provare |
| International Headlines b254 | https://intlheadlines.com/ — recupero inconcludente | Inserito; accesso da verificare |
| Vahrplan b255 | https://vahrplan.de/ — recupero inconcludente | Inserito; itinerari e copertura da verificare |

Tutti i sei: peso e JS unknown, unchecked, last_checked null. Le decisioni r9 prevalgono sulle valutazioni storiche riportate sotto. `all`/`review` 230, `priority` 11; 47 sensibili esclusi. Non mescolare report r8 e r9.

## Esito storico r8 (non stato corrente)

Baseline r7: 222 attivi, 103 con osservazioni. Riesame dell'intero inventario: lette le evidenze dei 103 già documentati e recuperate nuove osservazioni per tutte le 119 voci rimanenti. Non si tratta di 222 nuove prove live. Nessuna rimozione; 2 ingressi, 5 aggiornamenti URL con ID e alias preservati. Totale 224, 15 indici, 209 diretti. Tutti hanno almeno una osservazione, tutti restano `unchecked` e `last_checked=null`. Nessun login, invio prompt/file, codice spedizione, acquisto, riproduzione o operazione finanziaria effettuati. Gli snapshot possono essere datati. I campi `evidence` contengono le singole fonti e gli esiti, anche inconcludenti; esportazione CSV completa separata. Il checker diretto sulla baseline ha tentato 18 su 222 (tutti errori DNS, budget 45 secondi); il report JSON è consegnato separatamente, legato all'hash r7 e non confondibile con r8.

| Esito del riesame delle 119 voci non documentate | Numero |
|---|---:|
| Interfaccia o contenuti recuperati | 54 |
| Documentazione pubblica del fornitore (non prova account/endpoint) | 22 |
| Limitazione osservata (JS, anti-bot, browser, ecc.) | 12 |
| Inconcludente | 31 |

## Cinque URL migliorati

| ID | Destinazione | Evidenza e limite |
|---|---|---|
| b034 DeepL | https://www.deepl.com/it/translator | Editor e selettori nella pagina italiana; home precedente aziendale; non provata traduzione |
| b083 Tuta | https://app.tuta.com/ | Link Browser/Login ufficiale da https://tuta.com/; pagina Login recuperata, nessun accesso |
| b166 JustWatch | https://www.justwatch.com/it | Indice e provider Italia, home precedente localizzata in tedesco nello snapshot |
| b182 Eurospin | https://www.eurospin.com/it-it/ | Redirect ufficiale da https://www.eurospin.it/, offerte e ricette |
| b032 Wikisource | https://it.wikisource.org/wiki/Pagina_principale | Scelta editoriale della lingua italiana; https://it.wikisource.org/wiki/Divina_Commedia contiene indice dell’opera, esportazione non testata |

## Nuove voci selezionate

- b248 **TVmaze** https://www.tvmaze.com/ : calendario di episodi e schede serie, complementare a MYmovies/IMDb (schede generali) e JustWatch (disponibilità streaming). https://www.tvmaze.com/shows/82/game-of-thrones recuperata con informazioni e episodi. Nessuna misura No-JS, peso, privacy o aggiornamento live. Categoria Intrattenimento.
- b249 **Normattiva – Costituzione e Codici** https://www.normattiva.it/staticPage/codici : indice ufficiale dei testi legislativi multivigenti, lacuna del catalogo informativo. Indice con collegamenti recuperato, apertura del singolo atto Costituzione inconcludente; ammesso come indice consultabile, non certificazione dell'accesso ai testi. Categoria Reader, wiki e archivi. Non aggiunta una seconda homepage duplicata.

## Candidati della r7 e nuove scoperte: esito individuale

| Candidato | Fonte osservata | Decisione / limiti |
|---|---|---|
| RetroGateway | https://www.retrogateway.net/ | Modulo e conversione URL documentati; query esplorativa non recuperata, non collaudato. Monitorare. |
| FrogFind.de | https://frogfind.de/ | Modulo e quote Google/Brave; query non recuperata. Non promuovere solo per la home. |
| FrogFind.au | https://www.frogfind.au/ | Modulo indicizzato, apertura diretta e query inconcludenti. Candidato nuovo, non promosso. |
| TrexFind | https://www.trexfind.com/links.php | Directory indicizzata, home non recuperabile; nessuna ricerca testata. |
| BoingSearch | https://boingsearch.com/ | HTTPS non recuperato; non passare a HTTP. |
| Plaintext Today | https://plaintext.today/ | Edizione completa del 5 aprile 2026; continuità non attestata. Monitorare. |
| POST Online Media Lite | https://lite.poandpo.com/ | Indice ed estratti recuperati; articolo campione non accessibile, snapshot vecchio. Monitorare. |
| BskyViewer | https://bskyviewer.app/ | Accesso inconcludente; non prova cessazione, non sostituto verificato di Anartia. |
| Skyview | https://skyview.social/ | Titolo, nessun testo; uso per thread, non equivalente completo. |
| Plainews | https://www.plainews.com/ | Interfaccia e comandi di lettura recuperati, notizie non caricate; non promuovere. |
| International Headlines | https://intlheadlines.com/ | Accesso inconcludente. |
| rssrdr | https://rssrdr.com/ | Accesso inconcludente. |
| Kiwix Online Library | https://browse.library.kiwix.org/ | Blocco Anubis, non aggirato; nessun libro recuperato. |
| Vahrplan | https://vahrplan.de/ | Accesso inconcludente. |
| LibremDB | https://github.com/zyachel/libremdb ; https://libremdb.pussthecat.org/ ; https://libremdb.privacydev.net/ | Le due istanze non recuperabili; riscontro secondario del 9 novembre https://conscryption.com/blog/privacy-frontends-29/imdb-without-tracking-a-guide-to-libremdb-5139 ; nessun proxy equivalente dimostrato. |
| Scribe | https://scribe.rip/ | Il gestore espone avviso Offline, cita blocchi Medium; non inserire. LibMedium già presente, funzione da provare. |
| Wikisource italiano | https://it.wikisource.org/wiki/Pagina_principale | Integrato mediante sostituzione localizzata b032, non duplicato. |
| TVmaze | https://www.tvmaze.com/ | Inserito b248 per funzione concreta distinta; vedi sopra. |
| Normattiva | https://www.normattiva.it/staticPage/codici | Inserito b249 come indice, non come prova di lettura dei singoli atti. |

Restano valide le decisioni r6: Wikimore confermato dall'autore, Wayback Classic, eTools, Dotnom, CBC Lite, HackerWeb, Skimfeed, jsfree ammessi esplicitamente; non rimuovere per assenza di prova locale. Restano aperti HeiGIT Routing, Cycle Travel, SyncMedia e i fallback. Non riproporre servizi esclusi dall'autore. Le pagine delle raccolte e le fonti già documentate nelle revisioni precedenti sono state utilizzate come base; non copiate indiscriminatamente.

## Correzioni qualitative del catalogo

- MeteoAM Rimini, Bluesky, Fosstodon, Pixelfed, WeTransfer, Google Maps e Pluto TV: dichiarazione esplicita di necessità di JS nello snapshot; 1 riclassificazione effettiva (gli altri già required).
- Arena AI: il gestore espone avvertenza sulla possibile condivisione/pubblicazione delle conversazioni, ora nota visibile. Duck.ai: non equiparare dichiarazioni di privacy a zero trattamento; note e fonte dei termini aggiornate.
- ANSA: osservata scelta tra profilazione e abbonamento senza consenso; nota, mantenere sito principale come richiesto, non reintrodurre feed escluso. Facebook Mobile e Google Travel: avvisi browser non supportato, non prova guasto globale; mantenere servizi standard. OpenRunner: planner rinvia al login, ammesso dal master. Metacritic: snapshot vecchio, non prova calendario aggiornato.
- Tutti i link sensibili rimangono diretti/ufficiali, nessun proxy login; il checker ora considera anche gli host degli alias sensibili. Nessun cambio automatico dello stato operativo.

## Audit successivo con dati reali

`priority` 11; `review` e `all` 224, coincidono perché tutte le voci hanno osservazioni; 47 voci di categorie sensibili escluse dal checker, 177 altre prima di eventuali redirect esclusi. Unire i report della stessa versione con `tools/merge_audits.py`; non mescolare r7 e r8. L'intero inventario può essere riesaminato nel CSV, ma nessun servizio è certificato funzionante dal checker. Gate reale GitHub Actions, file/HTTP, verifiche funzionali e browser vintage restano aperti. Il criterio di ammissione non diventa un semplice conteggio di fonti.

---

## Storico delle revisioni precedenti

## Esito storico r7 (non stato corrente)

222 → 222 attivi, 208 diretti e 14 indici; 24 archiviati invariati. 35 record riesaminati con osservazioni individuali (vedi JSON, metodo `riesame r7`), 9 nuovi record con osservazioni: 103/222 (46,4%), 119 senza. Tutti unchecked: nessun test funzionale remoto riuscito. Conservati tutti gli URL e gli ID r6, inclusi gli otto autorizzati. Unica modifica editoriale visibile: SepiaSearch b078, JS necessario perché dichiarato esplicitamente dal client, non misurato. Nessuna nuova voce promossa: i candidati non migliorano con evidenza sufficiente le alternative già presenti. Nessuna rimozione su errore di accesso.

| Ambito | Risultato documentale, non test live |
|---|---|
| Prioritari (11) | HN, Marginalia, NPR, Televideo, Gutenberg, Foreca e Old Reddit: pagine recuperate; snapshot per lo più agosto. DuckDuckGo Lite e Wiby: query di esempio inconcludenti; wttr e Viaggiatreno non recuperati. Nessun aggiornamento arbitrario di last_checked. |
| SepiaSearch | https://sepiasearch.org/ esplicita necessità JS; ricerca video non provata. |
| HeiGIT / Cycle Travel | https://ask.openrouteservice.org/t/route-sharing-via-url-on-routing-heigit-org/8237 (9 dicembre, condivisione percorsi); https://cycle.travel/map/ e https://cycle.travel/map/help mostrano controlli e documentazione; routing non eseguito. |
| Transitous | https://transitous.org/ mostra client/API; https://github.com/public-transport/transitous/wiki/Transitous-Widget documenta la ricerca connessioni sul sito; mantenere, funzione non provata. |
| OpenWeather | https://openweathermap.org/ mostra anche sezione previsioni/campo città, oltre alle API; mantenere, non provata query. |
| Otto inserimenti r6 | Wayback Classic, eTools, Dotnom, HackerWeb, Skimfeed, jsfree: pagine o informazioni recuperate, non interazione. CBC Lite e Wikimore inconcludenti; prevale conferma dell’autore per Wikimore. |
| CNN Lite, 68k, SyncMedia | Accesso documentale inconcludente, non prova guasto; mantenuti. |
| Biblioteche/dizionari/cartografia | Open Library, Wikisource, WordReference, Treccani, BRouter, Mapcarta: pagine recuperate; Standard Ebooks non recuperato; LibreTranslate template non risolto. Nessuna prova ricerca, percorso o download. |

## Ricerca di alternative e nuovi servizi

| Candidato | Decisione e fonte |
|---|---|
| RetroGateway | https://www.retrogateway.net/ mostra ricerca e campo URL, basato su FrogFind. Promettente ma nessuna prova della conversione; non inserito. |
| FrogFind.de / TrexFind / BoingSearch | https://frogfind.de/about.php/?lg=en-us ; https://www.trexfind.com/ ; https://hackaday.com/2025/10/31/theres-nothing-boring-about-web-search-on-retro-amigas/ . Query FrogFind inconcludente, home TrexFind non recuperata, BoingSearch documentato con HTTP: non derogare a HTTPS. |
| LibremDB | https://github.com/zyachel/libremdb elenca https://libremdb.pussthecat.org/ e https://libremdb.privacydev.net/ ; entrambi non recuperabili, nessuna prova guasto o operatività. |
| Bluesky | https://skyview.social/ strumento thread, non sostituto generale; https://bskyviewer.app/ documenta visualizzazione profili/post senza account, non testato e privacy non provata. Anartia resta archiviato. |
| Kiwix online / rssrdr | https://browse.library.kiwix.org/ blocco Anubis, https://rssrdr.com/ accesso inconcludente. Non promossi. |
| Plaintext Today | https://plaintext.today/ digest recuperato del 5 aprile 2026; archivio non recuperato. About indicizzato recentemente (https://plaintext.today/about), ma aggiornamento live non provato. |
| Plainews | https://www.plainews.com/ snapshot con sezioni vuote e caricamento; https://www.plainews.com/about documenta aggregazione e sintesi. Non prioritario, no-JS non provato. |
| POST Lite / International Headlines | https://lite.poandpo.com/ indice recuperato, articolo campione non recuperato; https://intlheadlines.com/ non recuperato. |
| Wiktionary inglese | https://en.wiktionary.org/wiki/Wiktionary:Main_Page e voce translate recuperate; già raggiungibile da Wiktionary b041, nessun doppione. |
| Bimba / Vahrplan | https://bimba.app/ richiede app, https://vahrplan.de/ non recuperato; non aggiunti. |

Audit HTTP r6 interrotto dopo 4/11 richieste (b005, b006, b012, b023), tutte errore DNS locale. R7 prova diretta b005 stesso errore. Nessuna inferenza di indisponibilità dei servizi. Rete/CI e collaudo funzionale ancora aperti. Le fonti documentali sono snapshot di date diverse, non benchmark. Non ripetere l’intero audit documentale come sostituto di un collaudo reale.

---

## Storico r6 (non stato corrente)


## Esito corrente

214 → 222 attivi: riattivato Wikimore, sette inserimenti richiesti, nessun’altra rimozione. 208 diretti e 14 indici, 24 record archiviati, 94 attivi con osservazioni, 128 senza. Tutti unchecked. Le scelte esplicite dell’autore prevalgono sulla precedente selezione prudenziale; non implicano test autonomi. Ricerca mirata agli otto URL, non audit completo.

| ID | Servizio | Evidenza e limite |
|---|---|---|
| b020 | https://wikimore.private.coffee/ | Conferma di funzionamento dell’autore; strumento web inconcludente. Ripristinato ID e mantenuto alias wp.dc09.ru; storico archiviazione conservato nelle evidenze. |
| b241 | https://wayback-classic.net/ | Modulo e descrizione frontend recuperati; ricerca non collaudata. |
| b242 | https://www.etools.ch/ | Modulo e filtri recuperati; ricerca non collaudata. |
| b243 | https://dotnom.com/ | Pagina e collegamenti ricette recuperati; ricerca non collaudata. |
| b244 | https://www.cbc.ca/lite/ | Accesso inconcludente; fonte del gestore https://cbc.radio-canada.ca/en/your-public-broadcaster/blog/introducing-cbc-lite. |
| b245 | https://hackerweb.app/ | About recuperato, feed non verificato; https://github.com/cheeaun/hackerweb. HN ufficiale conservato. |
| b246 | https://skimfeed.com/ | Titoli e fonti recuperati, aggiornamento live non provato. |
| b247 | https://jsfree.btxx.org/ | Homepage e obiettivi recuperati, elenco completo non verificato; indice e fonte di ricerca. |

Peso e JS di tutti gli otto ignoti; snapshot di mesi diversi, nessuna misura o test interattivo remoto. Scelte di categoria: Dotnom in Intrattenimento (nessuna categoria cucina), HackerWeb/CBC nella sezione notizie Lite come destinazione editoriale non misura di peso, Skimfeed in notizie standard. Nessuna modifica runtime o workflow. Residui: FrogFind, Anartia, LibremDB; verificare anche gli otto richiesti e i gate precedenti. Nessuna altra aggiunta autonoma in questo intervento mirato.

---

## Storico r5 e precedenti (non stato corrente)

Le decisioni su Wikimore e sui sette candidati nelle sezioni sottostanti sono superate dalla richiesta r6; conservate come storico.

### Esito r5

Baseline r4 (221 voci, 24 test PASS riprodotti); applicata la coda normativa r5 dell’autore. 214 attivi = 221 − 15 + 8. 201 servizi diretti, 13 indici, 21 categorie invariate. 25 record archiviati complessivi, 86 attivi con osservazioni (anche inconcludenti), 128 senza; tutti gli attivi `unchecked`. Quattro aggiornamenti URL con ID e alias preservati. La ricerca web è documentale: snapshot di età variabile, motore di ricerca e pagine recuperate non equivalgono a prova HTTP live o prova interattiva. Il DNS locale impedisce le richieste dirette. Nessuna certificazione di peso o No-JS.

## Rendicontazione delle 22 indicazioni dell’autore

| N. | Indicazione | Esito e fonte |
|---:|---|---|
| 1 | Kagi Small Web | b218 archiviato, esclusione esplicita. |
| 2 | FrogFind | b015 archiviato prudenzialmente per segnalazione autore; ricerca sostituto non conclusa. Snapshot vecchio modulo presente ma ricerca non verificata. Vedi sotto. |
| 3 | RSS-Bridge bridge01 | b017 archiviato, esclusione esplicita. |
| 4 | DuckDuckGo Lite duplicato | b014 shortcut Quora archiviato; b005 unico host Lite in tutti gli export. b004 HTML distinto mantenuto, dichiarato dal gestore. |
| 5 | Wikimore | b020 archiviato prudenzialmente, nessuna istanza collaudata; sostituzione ancora aperta. |
| 6 | Televideo RSS | b229 archiviato come richiesto, b027 solo testo mantenuto. Snapshot RSS contiene anche feed, non dimostra redirect live segnalato. |
| 7 | LibreTranslate mirror | b036 archiviato; b037 traduttore diretto mantenuto. |
| 8 | Cycle Travel | b050 ora https://cycle.travel/map, campi percorso nello snapshot; calcolo non testato. |
| 9 | eink.link | Raccolta esaminata; nuovi b236, b239, b240, duplicati e candidati sotto. |
| 10 | alex.envs.net | Raccolta esaminata; nuovi b235, b237, b238, duplicati e candidati sotto. |
| 11 | OpenRouteService | b056 ora https://routing.heigit.org/ (migrazione ufficiale); prova interattiva aperta. |
| 12 | Alternative Front-Ends | b063 ora https://github.com/ParniDEO/alternative-front-ends-unofficial; indice README recuperato; istanze non testate. |
| 13 | Anartia | b068 archiviato prudenzialmente; nessun equivalente leggero collaudato. Bluesky ufficiale già presente, JS necessario. |
| 14 | LibremDB | b077 archiviato prudenzialmente; nessuna istanza collaudata; IMDb resta, aggiunto MYmovies (non proxy). |
| 15 | The Old Reader | b134 archiviato (catalogo https://theoldreader.com/, autore indicava /el/). |
| 16 | ANSA RSS | b222 archiviato; b122 ANSA mantenuta. |
| 17 | Edenred4You | b201 archiviato; b181 EdenRed beneficiari distinto mantenuto. |
| 18 | Telefonino.net forum | b209 archiviato. |
| 19 | Wired → SyncMedia | b210 archiviato, nuovo b233 https://syncmedia.it/; nessuna rimappatura stelle fra testate. Accesso diretto inconcludente, lancio documentato. |
| 20 | Autostrade | b139 ora https://www.autostrade.it/, snapshot redirect /it/home e informazioni di viabilità. |
| 21 | Seat 61 | b152 archiviato. |
| 22 | Ordine alfabetico | Implementato in tutti gli export, categorie invariate, NFD/casefold/rimozione segni combinanti/ID spareggio; test e fixture browser PASS. |

Le 9 esclusioni esplicite e Wired sono permanenti salvo richiesta dell'autore. Le 4 archiviazioni prudenziali sono decisioni editoriali reversibili, non dichiarazioni di cessazione; i record e le evidenze restano nel JSON. Il shortcut Quora si riproduce con `site:quora.com` in Lite. Nessun URL visibile di queste voci nei tre export. Alias storici dei soli aggiornamenti equivalenti preservati. Le stelle v3 degli ID archiviati rimangono nel backup; non trasferire quelle di Wired a SyncMedia o quelle di LibremDB a MYmovies. URL legacy non mappati restano nel vecchio backup, come nei cicli precedenti.

## Verifiche mirate e alternative

- **OpenRouteService:** il gestore ha annunciato che i vecchi client sarebbero stati dismessi il 16 novembre 2026: https://heigit.org/changes-in-the-openrouteservice-universe/ ; il forum conferma la sostituzione il 26 novembre: https://ask.openrouteservice.org/t/what-happened-for-sat-view/8193/2 ; annuncio https://ask.openrouteservice.org/t/new-web-client-shutting-down-old-clients/8072 . Il nuovo client è indicato ufficialmente come https://routing.heigit.org/ , accesso diretto in questo strumento inconcludente. Inserimento come migrazione ufficiale e rischio esplicito, non prova del calcolo. Alternative già presenti: BRouter Web per bici/percorsi, FacilMap, cycle.travel; https://www.openstreetmap.org/directions mostra form da/a e richiede JS (OpenStreetMap è già nel catalogo). Non aggiungere duplicato OSM.
- **FrogFind:** https://frogfind.superglobalmegacorp.com/ restituisce snapshot con modulo, non ricerca live; https://frogfind.com/ e query linux inaccessibili. https://frogfind.de/ restituisce modulo e indicazione di bot/quota, FAQ https://www.frogfind.de/about.php/?lg=en-us descrive fork e conversione HTML, ricerca linux non recuperata. Non promuovere il fork per solo modulo. Wiby e DDG Lite sono già in catalogo, ma non sostituiscono il reader/conversione di siti moderni; ricerca alternativa aperta.
- **Wikimore:** repository richiesto https://git.private.coffee/privatecoffee/wikimore inaccessibile. Il README riprodotto nella pagina ufficiale https://pypi.org/project/wikimore/ elenca wikimore.private.coffee, wm.bloat.cat, wp.dc09.ru, wikimore.privadency.com, wikimore.blitzw.in. Directory del gestore https://private.coffee/services.html conferma la principale. Tentate aperture di tutte e cinque: quattro inconcludenti, privadency mostra Access Denied/Anubis. Nessuna ricerca o articolo Wikimore verificato; non aggirare blocco. Segnalazione di nuova istanza https://r4fo.com/posts/new-instance-wikimore/ (10 novembre) non basta: anche candidato r4fo non collaudato. https://conscryption.com/blog/privacy-frontends-29/wikipedia-through-a-private-front-end-wikiless-and-wikimore-5138 segnala problemi in novembre (fonte secondaria, non prova attuale). Wikipedia italiana b212 già presente. Conservare possibilità di riattivare b020 dopo verifica di un articolo e ricerca su un'istanza documentata.
- **Anartia:** https://anartia.kelinci.net/ apertura inconcludente. Repository https://github.com/mary-ext/anartia documenta frontend JS opzionale, non istanze operative. Skylib (https://f-droid.org/it/packages/dev.bg.skylib/) richiede app/istanza, non ammesso. https://tumton.com/ mostra galleria pubblica di contenuti Bluesky, ma profilo campione non recuperato e non è equivalente testuale. https://bskyviewer.app/ inaccessibile; https://bskycheck.com/ mostra statistiche e utenti ma non sostituisce un lettore. https://bsky.app/profile/bsky.app mostra profilo e avviso JS; b085 già presente. Nessun sostituto aggiunto a questa categoria.
- **LibremDB:** https://libremdb.iket.me/ inaccessibile; https://github.com/zyachel/libremdb descrive proxy IMDb. https://libremdb.pussthecat.org/title/tt0133093 e candidato r4fo non recuperabili; report secondario https://conscryption.com/blog/privacy-frontends-29/imdb-without-tracking-a-guide-to-libremdb-5139 segnala assenza di istanza pienamente operativa il 9 novembre; non prova indisponibilità oggi. MYmovies homepage e scheda film recuperate (vedi nuovi). TMDB apertura inconcludente; TVmaze homepage con palinsesto e serie, non necessario aggiungere un ulteriore catalogo specialistico; nessuna sostituzione proxy attestata.
- **DuckDuckGo:** https://lite.duckduckgo.com/ snapshot redirect https://lite.duckduckgo.com/lite/ con form; https://html.duckduckgo.com/html/ form distinto. https://duckduckgo.com/duckduckgo-help-pages/privacy/no-tracking distingue due versioni non-JS. Non verificato il submit live. **Televideo:** https://www.televideo.rai.it/televideo/pub/rsslista.jsp snapshot comprende sezione feed; https://www.televideo.rai.it/televideo/pub/solotesto.jsp indice pagine e notizie. Rimozione RSS rispettata indipendentemente dallo snapshot.
- **SyncMedia:** https://www.ansa.it/canale_tecnologia/notizie/future_tech/2026/11/26/debutta-sync-la-nuova-testata-tech-fondata-da-ex-firme-di-wired-italia_43c6dd9e-5222-48e0-a694-09fbab7cc3a3.html documenta debutto 26 novembre; https://engage.it/media-industry/debutta-sync-la-testata-tech-fondata-da-ex-firme-di-wired-italia.aspx conferma. https://syncmedia.it/ apertura inconcludente. Inserimento richiesto espressamente, stato unchecked.

## Nuove voci: motivazione, evidenza e limiti

| ID | Destinazione | Valore e limite |
|---|---|---|
| b233 | https://syncmedia.it/ | Sostituzione Wired autorizzata; lancio documentato, accesso non verificato. |
| b234 | https://www.mymovies.it/ | Alternativa italiana per cinema e serie; homepage e https://www.mymovies.it/film/1999/matrix/ recuperate, contenuti consultabili in snapshot; sito commerciale con tracker rilevato, non proxy privacy né Lite. |
| b235 | https://plaintextsports.com/ | Da UnScripted: risultati e calendari testuali sport USA e Premier League. Homepage e https://plaintextsports.com/mlb/2026-08-10/bos-tor recuperate; dati storici, non verifica risultati attuali. |
| b236 | https://eink.link/ | Indice e-reader consultato; complementare agli indici di frontend, non garanzia dei link. |
| b237 | https://alex.envs.net/ | UnScripted, indice orientato No-JS e utilità; include anche link obsoleti Farside, dichiarato. |
| b238 | https://curlie.org/it | Da UnScripted: directory curata multilingue; categorie italiane recuperate, singola categoria non recuperata. Indice ammesso, non certifica link. |
| b239 | https://e-ink.club/ | Da eink.link: indice giochi progettati per e-ink, https://e-ink.club/index.php?gad=play&key=sudoku&pag=m_games e pagina 2048 recuperate; partita/JS non testati. |
| b240 | https://ifconfig.io/ | Da eink.link: diagnostica connessione e intestazioni, pagina mostra campi effettivi. Il gestore riceve IP e dati HTTP; non conservare valori, non attribuire privacy o anonimato. |

### Selezione dalle due fonti e confronto

**eink.link** (snapshot con categorie Search, Ebooks, News, Weather, Social, Tech, Other): DuckDuckGo Lite, Wiby, Textise, Gutenberg, Standard Ebooks, CNN Lite, 68k.news, Lobsters, Legible News, NPR, Old Reddit, Alterslash, Low-tech Magazine e gdir sono già presenti; non duplicare. FrogFind e CBC Lite: inconcludenti. POST Online Media Lite: homepage recuperata, articolo non recuperato, snapshot datato; non aggiungere. Dotnom: homepage ma ricerca non verificata. HackerWeb: mostra pagina About, feed non recuperato; HN ufficiale già presente. Skimfeed: aggregatore con titoli, sovrapposizione a HN/Lobsters/Brutalist, non prioritario. weather.lunarproject.org, f6oclock e Kindleplay inaccessibili; bustimes UK e weather.maniac USA copertura poco pertinente; istheinternetdown mostra sola risposta storica e duplica diagnostica. e-ink CLUB e ifconfig.io selezionati per funzioni assenti.

**UnScripted** (snapshot categorie Search/Tube/Social/Wiki/RSS/Translate/Music/Pastebin/Misc/Directories): DDG, Mojeek, Marginalia, Wiby, Search My Site, Mwmbl, SearXNG, 4get, Invidious, CloudTube, Redlib, Lobsters, Mozhi, Gdir, wttr e LibRedirect già presenti. Non riproporre Farside, RSS-Bridge escluso, Nitter non verificato, mirror già segnalati. Wayback Classic https://wayback-classic.net/ ha modulo e documentazione, ricerca campione non recuperata: candidato, non sostituisce Wayback già presente. eTools.ch https://www.etools.ch/ modulo presente, ricerca non verificata; non aggiunto. rssrdr.com modulo/config documentato, esempio feed inaccessibile; non aggiunto. SmolFedi inaccessibile. jsfree.btxx.org pagina progetto recuperata ma non ulteriore indice prioritario; pastebin/file host e proxy di contenuti non collaudati, nessuna aggiunta indiscriminata. Selezionati Plain Text Sports e Curlie (funzioni complementari). Le due directory consultate sono anche utili indici autonomi. Non copiare raccolte o codice. Tutte le nuove descrizioni sono originali.

## Gate aperti

Wikimore funzionante, FrogFind conversione/ricerca, alternativa Bluesky e proxy IMDb non chiusi; riaprire solo dopo prova rappresentativa. Nuovo ORS e SyncMedia da provare nel browser reale. Controllo HTTP priority limit 3 inconcludente (DNS); nessuna CI reale. 128 attivi senza osservazioni; 86 con osservazioni non certificano operatività. Nessuna misura No-JS, peso, privacy o accessibilità dei siti. Nessun nuovo progetto da installare, nessun link automaticamente rimosso da singolo errore.

---

## Storico r4 (stato al ciclo precedente; non catalogo corrente)

### Esito r4

Baseline r2: 226 record; r3 solo regola normativa. L’autore ha poi autorizzato gli indici e richiesto di rimuovere Debian Manpages. Riesaminati tutti i 226 record per la funzione dichiarata (nome, URL, descrizione, tipo ed evidenze pregresse), non per funzionamento effettivo. 221 attivi = 226 − 6 + 1, di cui 13 indici e 208 destinati a servizi diretti. 85 con osservazioni documentali (anche inconcludenti), 136 senza. Stato operativo unchecked per tutti. 10 record archiviati complessivi, 4 pregressi e 6 nuovi. Tutti gli ID e gli URL storici sono riconciliati. Il campo admission è distinto da evidence e last_checked. Nessuna prova di No-JS o peso dei siti esterni. Le fonti sono snapshot recuperati il 13 dicembre, anche vecchi di mesi; non costituiscono accessi HTTP live da questa macchina.

### Archiviazioni r4

| ID | Voce | Motivo |
|---|---|---|
| b230 | Debian Manpages | Rimozione esplicita dell’autore; non è un giudizio di qualità. |
| b225 | Organic Maps | Richiede app e download delle mappe. |
| b226 | Dillo | Browser da installare. |
| b216 | Kiwix – homepage | Lettore da installare; biblioteca online https://library.kiwix.org/ nello snapshot bloccata da Anubis, non dedurre cessazione. |
| b073 | RSS-Bridge Twitter/X V2 | Guida di configurazione, non viewer né indice di servizi. Il bridge web b017 rimase in r4; archiviato in r5. |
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

Le sezioni seguenti documentano decisioni al tempo del ciclo indicato; lo stato attivo corrente è quello del riepilogo r5 e del JSON. In particolare Debian Manpages, Kiwix, Organic Maps, Dillo, guida RSS-Bridge e Wttr Help sono ora archiviati.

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
