# Risultati delle verifiche — candidata 13 dicembre 2026 r4

## Baseline e ambiente

Sorgente estratto da `preferiti-lowband-candidate-20261213-r2-source.zip`; applicata la revisione normativa r3 con la successiva eccezione degli indici e rimozione Debian Manpages. Originali confrontati byte per byte con `/mnt/data/preferiti.html` e `preferiti2.0.html`, identici. Linux, Python 3.13.5, Node 22.16.0, Chromium 144.0.7559.96, Playwright. Baseline 20 unittest PASS. Nessuna CI reale o release attestata.

## Misure della build locale (solo collaudo)

| File | Raw byte | Gzip (mtime=0) |
|---|---:|---:|
| Originale 1.0 | 11.185 | 3.153 |
| Originale 2.0 | 179.551 | 21.785 |
| Completo r2 | 81.263 | 19.320 |
| Completo r4 | 79.799 | 19.000 |
| Lite r4 | 52.878 | 11.922 |
| Export browser r4 | 16.043 | 4.722 |

221 link, 77,93 KiB completo, circa -55,6% raw rispetto alla 2.0. Nessun benchmark hardware o dei siti. Hash SHA256:

- completo `4ee692a9b03ccb27bfd707ad4cf3c7e1622724ef28bd5c3ca030893d4111c7d0`
- lite `d6c60b4d87cee9931b15ed1d0a5d96947ba4d4d3fa185795a53a0189a6055625`
- export `ce98ac18b12a64432ba10ed376bd1dc87499c725d84ebe89054afb5c9612fb7d`
- catalogo `a90180fa167632e63dca06bb81545058eecbae0aaaef8f35a6063ddd27bcd36b`

## Verifiche effettive

- `python -m unittest discover -s tests -v`: **24 PASS**, quattro nuovi rispetto a r2: ammissione obbligatoria e coerente (quattro casi negativi), conservazione degli indici, esclusione delle voci archiviate da tutti e tre gli export, blocco riutilizzo URL archiviato. Riconciliazione dei due originali, escaping, URL/ID, parità, export e checker continuano a passare. Nessun test precedente eliminato; copertura URL baseline estesa agli alias degli archiviati.
- `python build.py`, `python build.py --out /tmp/plb-r4-rebuild`, `diff -r dist /tmp/plb-r4-rebuild`: identici. `node --check assets/app.js`: PASS. YAML dei due workflow parsato con PyYAML BaseLoader: PASS, non validazione o esecuzione CI.
- `python tests/browser_check.py dist --chromium /usr/bin/chromium --embedded`: PASS, 221 link. Test pregressi su ricerca multiword/accenti, filtri, reset, indice, stelle, import/export, ID inattivi, migrazione, No-JS, nessuna richiesta remota osservata nel test principale, storage negato, backup lungo, Ultra-lite fixture, CSS-less, 320px, font radice 200%, dark/print. Aggiunto controllo che b230 sia conservabile nel backup delle stelle ma assente dal DOM. Fixture incorporata con storage simulato, non prova del file reale né certificazione WCAG.
- `python tests/browser_check.py dist --chromium /usr/bin/chromium` fallisce su apertura file con `ERR_BLOCKED_BY_ADMINISTRATOR`. HTTP locale già bloccato in r2, non ripetuto r4. Nessuna prova che il file sia difettoso; resta gate CI.
- `python tools/check_links.py --scope priority --limit 3 --output /tmp/plb-r4-check.json`: selected=13, planned=3, complete=true rispetto al piano limitato; hash uguale al catalogo r4. b005 DDG Lite, b006 Marginalia, b012 Wiby: tutti `inconclusive`, `gaierror [Errno -3] Temporary failure in name resolution`, zero hop HTTP. Nessuna prova di guasto. Scope review 88, all 221 prima delle esclusioni.
- Riesame strutturale di tutti i 226 record precedenti: 220 conservati, 6 archiviati, 1 nuovo; 4 aggiornamenti URL tra i conservati. 13 indici, 208 voci orientate a servizi diretti. 85 voci con osservazioni documentali (incluse inconcludenti), 136 senza. Tutti gli attivi unchecked: classificazioni Lite/JS non misurate. Fonti e motivazioni in CATALOG_AUDIT.md e JSON.

## Gate aperti

1. CI reale su commit esatto; file e HTTP locale, artifact e checksum. Nessuna pubblicazione o modifica workflow in r4. Audit priority/review/all da rete reale.
2. Verifica funzionale delle destinazioni, anche Transitous/OpenWeather, login ufficiali senza accesso autenticato, endpoint di istanze e nuovi servizi; nessuna prova di peso/No-JS effettivi. Gli indici non certificano la disponibilità dei servizi elencati.
3. Persistenza reale e migrazione tra file sul browser dell'autore; Firefox/Safari, browser vintage, screen reader, tastiera completa, contrasto e benchmark hardware non collaudati.

Consegna solo sorgenti e documentazione; gli HTML ufficiali devono essere prodotti da GitHub Actions. Nessuna licenza, tag o release stabile assegnati.
