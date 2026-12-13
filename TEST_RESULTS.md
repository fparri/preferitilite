# Risultati delle verifiche — candidata 13 dicembre 2026 r10

Baseline r9: 38 unittest PASS; riprodotti tutti e tre gli hash. Ambiente Linux, Python 3.13.5, Node 22.16.0, Chromium 144.0.7559.96. 230 record r9 immutati, 20 aggiunte; originali, archivi, generatore, CSS/JS, template e workflow immutati.

| File | Raw byte | Gzip (mtime=0) | SHA256 |
|---|---:|---:|---|
| preferiti-browser.html | 17799 | 5206 | `92a442b97f863c4fb8a18764cc011d3c964ef8e2ef081b5abab7fa8a256300cf` |
| preferiti-lite.html | 60605 | 13607 | `d0c3b95489bfab139fb87feeb4abbcb69ff3df3088e08410b7d11c630eb8f982` |
| preferiti.html | 90191 | 21358 | `6f41ae2727fb811a32216d3f136315bfef4f71f4f0c138c1859226e063be94a5` |

250 voci, 235 diretti, 15 indici; 88,08 KiB completo (+8.271 byte rispetto a 80 KiB orientativi, non gate). Catalogo SHA256 `de934366b2766a14d223f3b36624e1067f568c9d4cb88e96d2e0ba3ddfc12305`.

- `python -m unittest discover -s tests -q`: 39 PASS (38 baseline, nuovo test per 20 URL esattamente una volta nei tre export, stato ed evidenze).
- `python build.py --out /tmp/lowband-r10-preview` e seconda build in `/tmp/lowband-r10-repeat`, `diff -r`: identici. `node --check assets/app.js`: PASS. YAML BaseLoader: entrambi workflow parsati (non CI).
- `python tests/browser_check.py /tmp/lowband-r10-preview --chromium /usr/bin/chromium --embedded`: PASS, 250 link, ricerca, filtri, reset, stelle, import/export, No-JS, storage negato, reflow 320px/200%, print e CSS-less, nessuna richiesta remota; storage simulato.
- Tutti i 20 selezionati erano nell’archivio personale e non nel catalogo r9. Consultazione web documentale, risultati individuali in CATALOG_AUDIT e JSON; accesso inconcludente o sola documentazione per alcuni (es. MLOL, Feedly). Nessun login, invio file, prompt, dati personali o transazione.
- Non ripetuti audit HTTP diretto e file locale: nelle revisioni precedenti bloccati da DNS e policy browser. GitHub Actions non eseguito. Nessun benchmark sui siti esterni, test hardware o certificazione accessibilità. 50 voci in categorie sensibili escluse dal checker; 11 prioritari, scope all/review 250 prima delle esclusioni.

Gate aperti come r9. ZIP solo sorgenti e documentazione; nessuna release stabile. Archivio personale non incluso.
