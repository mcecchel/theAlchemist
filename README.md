# theAlchemist — portfolio di Marianna Cecchelli

Sito statico in HTML, CSS e JavaScript vanilla, senza dipendenze.

## Struttura

- `templates/` — sorgenti delle pagine: `base.html` (header, footer, gate di scelta profilo) e un `*_content.html` per ogni pagina.
- `index.html`, `about.html`, `portfolio.html`, `contatti.html` — pagine **generate** da `scripts/generate_pages.py`. Non modificarle a mano: modifica i file in `templates/`.
- `portfolio-teaser.html` — pagina scritta a mano, non generata (nella nav il link Portfolio punta qui).
- `css/` — `style.css` (stile condiviso) e `fonts.css` (Urban Spray incorporato in base64).
- `js/script.js` — logica del sito (profili design/dev, particelle, filtri portfolio, navigazione).
- `assets/img/` — immagini in uso. `assets/unused/` — file presenti nel repo ma non referenziati da nessuna pagina.
- `scripts/` — script di build.

## Comandi (da eseguire dalla radice del repo)

- Rigenerare le pagine HTML dai template: `python3 scripts/generate_pages.py`
- Creare l'anteprima in singolo file (CSS, JS, font e immagini inlinati) in `anteprima-singolo-file/`: `python3 scripts/build_standalone.py`

## Deploy

Il sito è ospitato su Netsons (cPanel) e i file si caricano a mano con il File Manager nella cartella `public_html`.

Da caricare: le pagine `.html` nella radice del repo, `css/`, `js/`, `assets/img/`.
Non servono sul server: `templates/`, `scripts/`, `assets/unused/`, `anteprima-singolo-file/`, `README.md`, `.git`.

Dopo aver modificato un template, rigenera le pagine (`python3 scripts/generate_pages.py`) prima di caricarle.
