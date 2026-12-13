# Risultati delle verifiche — candidata 13 dicembre 2026

## Ambiente e stato

Python 3.13.5, Node 22.16.0, Chromium 144.0.7559.96 su Linux, Playwright. Sorgente precedente `preferiti-lowband-candidate-20261211-source.zip`; gli originali nella baseline sono immutati. Nessuna run GitHub Actions, repository o release attestati. Build ufficiale esclusivamente in CI. Le verifiche dirette di rete sono bloccate dal DNS; `file://` nel browser bloccato da policy. La fixture usa `page.set_content` e storage simulato, non è prova reale di persistenza locale. HTTP loopback non riprovato (bloccato nel ciclo precedente).

## Misure riproducibili

| File | Byte raw | Byte gzip (mtime=0) |
|---|---:|---:|
| originale 1.0 | 11.185 | 3.153 |
| originale 2.0 | 179.551 | 21.785 |
| candidata 11 dicembre completa | 74.332 | 17.101 |
| candidata 13 dicembre completa | 79.147 | 18.664 |
| candidata 13 dicembre lite | 53.025 | 11.821 |
| candidata 13 dicembre export browser | 16.089 | 4.756 |

Completo: -55,9% raw rispetto alla 2.0, +6,47% rispetto alla candidata precedente, con 223 vs 213 voci. 77,3 KiB: entro il budget orientativo 60–80 KiB. Gzip non è misura del file locale o dei siti; nessun benchmark hardware. Hash SHA256 delle preview locali (non distribuite):

- completa `39d32d680075f746b738495115c68658937b0e57090709b2ef618de94a8ef784`
- lite `5165936dc83c13237ceef855674fedde05f3606b1afa7490b612132c56be4449`
- export `113032e69e70b07374f332e237ee6f9a357ade87c50294da64ecc3dc0143c284`

## Esecuzioni

- `python -m unittest discover -s tests -v`: **17 PASS** (10 generazione/catalogo, 7 checker). Il primo tentativo del ciclo ha intercettato Lobsters duplicato, poi corretto mantenendo l'ID b157; nessun test indebolito. Nuove regressioni: riserva ID archiviati, XCancel non attivo, selezione review, checkpoint report. Gli otto test originali di build e cinque del checker restano. Riconciliazione integrale dei due HTML originari e parità degli output.
- `node --check assets/app.js`: PASS. Parsing YAML via PyYAML BaseLoader: PASS, non equivale a validazione/esecuzione GitHub. `python build.py --out /tmp/pref-preview` e seconda generazione, `diff -r`: identiche.
- `python tests/browser_check.py /tmp/pref-preview --chromium /usr/bin/chromium --embedded`: PASS, 223 link; ricerca multiparola/ordine inverso/accenti, filtri, zero risultati, reset, stelle/ripristino con storage simulato, import/export v3 e legacy, backup malformato, ID XCancel inattivo conservato anche dopo ricarica e nuovo export, No-JS, Lite priva di script, storage negato, migrazione legacy, viewport 320 senza overflow, nessuna richiesta remota osservata.
- Stesso browser test senza `--embedded`: FAIL per `ERR_BLOCKED_BY_ADMINISTRATOR` su `file://`, non errore dimostrato dell'HTML. Non aggirare policy. HTTP loopback resta gate CI, non riprovato.
- `python tools/check_links.py --limit 2 ...`: DuckDuckGo e Marginalia, inconclusive DNS. `python tools/check_links.py --scope review --limit 2 ...`: 4get e DuckDuckGo, inconclusive DNS. Report `planned=2`, `complete=true`, non significa successo HTTP. Nessun sito dichiarato guasto per questi risultati. Scope priority 13, review 56, all 223 prima delle esclusioni.

## Gate aperti

1. Prima run ufficiale su commit esatto, test reali file/HTTP, download artifact e checksum. Nessuna modifica delle dipendenze/stack del workflow di build; il workflow audit ora offre review e scrive checkpoint progressivi.
2. Audit tecnico da rete reale e verifiche funzionali manuali. 47 voci con osservazioni documentali, 42 aggiornate/inserite in questo ciclo; non sono 47 servizi verificati operativamente. Tutti i 223 status attivi unchecked. Nessuna prova di No-JS, peso, privacy completa, login o playback dei siti.
3. Migrazione e persistenza effettiva sul browser dell'autore; accessibilità, dark/print, zoom e tastiera, Firefox/Safari, browser vintage e benchmark hardware non collaudati.

Pacchetto sorgente soltanto, nessun HTML nuovo distribuito localmente, nessun tag, licenza o repository assegnato. Gli originali sono conservati.
