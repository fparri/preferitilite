# Audit e curatela del catalogo — 11 dicembre 2026

## Esito e perimetro

I due originali hanno 161 e 190 URL distinti (92 in comune, 259 nell'unione esatta). Nessun URL storico è stato cancellato senza riconciliazione. Nella 2.0: 187 record mantenuti (due aggiornamenti di URL canonico), tre Farside archiviati perché dismessi. Dalla 1.0: 92 URL esatti mantenuti, 21 ripristinati come servizi distinti, 9 ricondotti a equivalenti/endpoint già presenti, 39 archiviati per incertezza/obsolescenza/ridondanza. Cinque nuove voci. Totale 213 link attivi in 21 categorie. `baseline/reconciliation.json` e `baseline/retired-v2.json` riportano le decisioni per URL; `bookmarks.json` conserva le evidenze per record. Le voci originali sono leggibili nei due file baseline.

**Metodo:** confronto e validazione statica integrale, consultazione di fonti web pubbliche e repository, tentativi diretti limitati del checker (DNS bloccato). La consultazione web può restituire snapshot datati (spesso agosto 2026); non è un test funzionale, non misura JS, banda o TLS reale. Tutti i 213 attivi hanno status `unchecked`; 23 hanno evidenze documentali, tre ritirati per annuncio ufficiale. Non sono state effettuate prove di tutti i servizi, login, test No-JS o misure del loro peso. Classificazioni storiche: 53 Lite, 152 Standard, 8 peso ignoto; non benchmark. 17 link attivi sono marcati essenziali o rete debole. Il valore della ricerca non si misura dal numero di nuove aggiunte.

## P0: correzioni concrete

| Voce | Esito | Motivo / fonte |
|---|---|---|
| Farside (home, Redlib, Invidious) | Archiviare tre URL, non proporli come operativi | Il gestore documenta la dismissione; repo archiviato 19 agosto 2026. https://github.com/benbusby/farside/blob/main/index.html e https://github.com/benbusby/farside |
| Redlib | Nuovo elenco istanze del progetto; alias vecchio redirect per le stelle | https://github.com/redlib-org/redlib-instances ; il progetto mantiene l'elenco, non garantisce le singole istanze |
| Invidious | Preferire URL documentale diretto; vecchi URL registrati come alias | https://docs.invidious.io/instances/ ; il vecchio indice reindirizza qui nella fonte; non verificato playback |
| Marginalia | Aggiornare URL a https://marginalia-search.com/; tenere anche Old Search | La pagina https://search.marginalia.nu/ reindirizza alla nuova, raccomanda old-search per browser testuali. Funzione ricerca non provata |
| Whoogle storico | Non ripristinare | Chiusura dichiarata 24 luglio 2026, repo archiviato 14 agosto: https://github.com/benbusby/whoogle-search/blob/main/README.md |
| Gmail Basic HTML | Non ripristinare; mantenere ufficiale | Ritiro annunciato per gennaio 2024: https://support.google.com/mail/thread/234876719/basic-html-mode-is-no-longer-an-option?hl=en ; gli altri vecchi endpoint non attestati |
| XCancel / Nitter | XCancel solo fallback fragile, Nitter storico in archivio | Sospensioni riportate 15 settembre 2026, https://www.theregister.com/personal-tech/2026/09/15/twitter-workaround-worked-around-again-xs-lawyers-cancel-xcancel-again/5296581 ; fonti successive discordanti sulla riapertura (https://monero.observer/x-corp-demands-permanent-takedown-of-nitter/). Non certificare stato attuale; verificare direttamente |
| Mojeek/Brave/Startpage/TikTok | Rimuovere flag rischio storico incoerente dove non motivato; non assegnare ok | Distinguere rischio da ruolo, provenienza e operatività. Brave/Startpage rimangono motori principali standard; classificazioni non misurate |
| Textise/gdir | Marcare proxy pubblico e rischio | Il reader rimuove risorse da pagine recuperate; gdir dichiara interfaccia senza JS; funzione non provata. Non inviare dati privati. https://www.textise.net/ ; https://gdir.telae.net/ |

## Nuove voci (5): valore aggiunto e limiti

| Servizio | Decisione / confronto | Fonte e limiti |
|---|---|---|
| Wikipedia italiano | Aggiungere fonte ufficiale diretta, mancava nonostante Wikimore | https://it.wikipedia.org/ ; pagina consultata, non misurato peso, non classificata Lite/No-JS |
| Arpae previsioni regionali | Aggiungere fonte regionale testuale, complementare a wttr/Foreca | https://www.arpae.it/it/temi-ambientali/meteo/previsioni-meteo/previsioni-meteo-regionali/previsioni-regionali ; pagina e descrizione istituzionale documentate, non testata compatibilità |
| Protezione Civile bollettino | Aggiungere fonte ufficiale allerte, funzione diversa dal meteo commerciale | https://mappe.protezionecivile.gov.it/it/mappe-rischi/bollettino-di-criticita/ ; bollettino datato 11 dicembre trovato; non sostituisce istruzioni autorità; non classificato Lite |
| Redlib elenco | Aggiungere sostituto indipendente da Farside | https://github.com/redlib-org/redlib-instances ; indice, non viewer, istanze da verificare |
| Kiwix progetto | Aggiungere strumento per preparare letture davvero offline, diverso da semplice proxy | https://kiwix.org/en/about/ ; https://get.kiwix.org/en/solutions/applications/kiwix-reader/ ; lettore ZIM e download anticipato, potenzialmente grande. Non chiamarlo servizio web leggero già operativo |

## Nucleo prioritario: osservazioni documentali, non collaudo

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

Sono ripristinati 21 servizi distinti presenti solo nella 1.0 (tra cui Wired, MondoInTasca, BlaBlaCar, Europcar, Ticketone, Hotels.com, TripIt, servizi meteo, tracking, Wttr immagine/guida, FileTransfer). Si tratta di recuperi editoriali prudenti per evitare perdite di utilità, **non verificati operativamente**. Il forum con indirizzo telefonino.net viene chiamato Telefonino.net, non HDBlog. Nove URL ricondotti a endpoint equivalenti già nel catalogo (mappa completa in JSON). Gli altri 39 restano in archivio; non riaggiungere vecchi proxy/servizi account senza prova concreta. Recuperi da riesaminare, soprattutto HotelAlerts e servizi storici non documentati in questa ricerca.

CBC Lite: fonte di scoperta https://www.perkins.org/resource/5-free-accessible-news-apps-low-vision/ e https://github.com/localjo/awesome-text-only-news ; https://www.cbc.ca/lite/ non accessibile allo strumento. Candidato, non aggiunto. La libreria web Kiwix https://browse.library.kiwix.org/ ha restituito un blocco Anubis allo strumento: non classificare come guasto, non promuovere come No-JS; aggiunto invece il progetto/documentazione. Wikipedia mobile: link presente sul sito principale ma accesso allo strumento inconcludente; nessuna duplicazione del sito ufficiale per principio. Nitter/XCancel: non aggiungere una serie di mirror solo sulla base di liste non verificate.

Lacune: notizie italiane realmente testuali (Televideo è un buon riferimento), lettura di contenuti social senza dipendere da un unico redirector, navigazione su browser vintage, servizi di traduzione senza JS effettivi. Da approfondire con prove riproducibili, non con una lista indiscriminata. Nessuna alternativa emersa che meriti l'aggiunta di decine di voci. Non riproporre Farside o Whoogle come attivi senza evidenze nuove e specifiche.

## Fonti metodologiche

WCAG 2.2 https://www.w3.org/TR/WCAG22/ (reflow e target size come riferimento, non certificazione); MDN https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage (comportamento file URL non definito); documentazione Actions https://docs.github.com/en/actions/tutorials/build-and-test-code/python e https://docs.github.com/en/actions/tutorials/store-and-share-data . Fonti consultate tramite ricerca web, con snapshot variabili; non copiate codebase o cataloghi.
