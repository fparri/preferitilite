# Risultati delle verifiche — candidata 13 dicembre 2026 r11

Baseline r10: 39 unittest PASS, riprodotti i tre hash originali (Full 90.191, Lite 60.605, Netscape 17.799 byte). Linux, Python 3.13.5, Node 22.16.0, Chromium 144.0.7559.96. 251 attivi, +10/−9, 2 URL aggiornati; originali preservati, 33 record archiviati. 23 Core provvisori. Nessuna release stabile.

| File | Raw byte | Gzip (mtime=0) | SHA256 |
|---|---:|---:|---|
| preferiti-browser.html | 17881 | 5208 | `aadb8eae920da33098d355ff566e85b0cad2cbf7ae739fd74b5ef1eb68ffb4f1` |
| preferiti-core.html | 8298 | 2628 | `dc766a773c3b8343f164c468407d77ccec4b365ca2559edf93ba75fce00bb282` |
| preferiti-lite.html | 55243 | 13620 | `a3016c7c1f3c0c0f3ed8ccc440f204e5b1aa4a0042ea086193a7c2b825be93aa` |
| preferiti.html | 85013 | 22089 | `8a73dabbfad1ecde9a8ec5994c4a9ffdda822e1172bdd81917f27392729e45ed` |

Full 83,02 KiB (−5.178 byte, −5,74% vs r10; +3.093 byte rispetto a 80 KiB orientativi). Gzip 22.089 vs 21.358 (+731 byte). Elementi HTML statici contati con HTMLParser (start tag): 1341→1181 (−160; non misura DOM runtime né tempo di rendering). Catalogo SHA256 `fb1f7d2a9d6c58a1b6954a34cab18c137c1f1bd1306f29fbb8d20e36ed2ba1c2`.

- `python -m unittest discover -s tests -q`: 47 PASS. Nuovi test Core subset e assenza CSS/JS, macroaree, inclusioni/esclusioni/alias, stati evidenza, archivio legacy, diagnostica errori/challenge/sensibili. Aggiornate aspettative delle due destinazioni esplicitamente autorizzate Normattiva e FamilySearch, e della migrazione Farside home (ora ID inattivo).
- `python build.py --out /tmp/r11-after`, `python build.py --out /tmp/r11-again`, `diff -rq`: identici. `node --check assets/app.js`: PASS. YAML BaseLoader: entrambi workflow parsati (non CI). Originali invariati rispetto alla r10.
- `python tests/browser_check.py /tmp/r11-after --chromium /usr/bin/chromium --embedded`: PASS, 251 link, ricerca, filtri, macroaree, Core, documentati/collaudati, Compatta da tastiera e note ripristinate in stampa, reset, stelle e reload simulato, archivio legacy, import/export, No-JS e CSS-less, storage negato, reflow 320px/200%, dark/print, zero richieste remote automatiche. Storage simulato, non prova navigazione reale.
- `python tests/browser_check.py /tmp/r11-after --chromium /usr/bin/chromium`: BLOCCATO `ERR_BLOCKED_BY_ADMINISTRATOR` su file://. Firefox e WebKit Playwright non installati nell’ambiente (path binari assenti); configurati per HTTP in GitHub Actions, non eseguiti. Nessun test vintage, nessuna certificazione accessibilità.
- `python tools/check_links.py --scope priority --limit 1 --budget-seconds 10 --output /tmp/r11-audit.json`: blocco di 1/11 elaborato, risultato b005 inconclusive, error_kind dns, nessuna risposta HTTP. Non è guasto attribuibile a DuckDuckGo. 56 servizi esclusi automaticamente, scope all/review 251 prima delle esclusioni.
- Verifica documentale pubblica dei 10 nuovi e degli interventi sui servizi: fonti in CATALOG_AUDIT; nessun login, transazione, ricerca nominativa o invio dati. Tutti 251 unchecked. Nessuna misura dei siti esterni. Nessun GitHub Actions realmente eseguito. ZIP sorgente, non include output generati o archivio personale.
