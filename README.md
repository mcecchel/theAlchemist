# Come aggiungere o modificare un progetto

Tutti i progetti del Portfolio stanno in `data/projects.json`.
Per ogni progetto il generatore crea una card in `portfolio.html` e una pagina `progetto-<slug>.html`.

1. Copia il blocco con `"draft": true` (il modello in fondo) e incollalo nella lista, con una virgola tra un blocco e l'altro.
2. Metti `"draft": false` e compila i campi. L'ordine nella lista è l'ordine delle card.
3. Esegui `python3 scripts/generate_pages.py` e committa le pagine generate.

## Campi

| Campo | Cosa è |
|---|---|
| `slug` | nome della pagina, senza spazi (es. `novaquest` → `progetto-novaquest.html`) |
| `title` | titolo |
| `profile` | `dev` oppure `design` (decide colore e filtro Developer/Designer) |
| `origin` | `professionale`, `scolastico` oppure `personale` (filtro "Tipo") |
| `discipline` | etichetta a segnalibro sulla copertina (es. `Web app`, `Packaging`) |
| `tag` | piccola etichetta sopra il titolo (es. `Progetto di gruppo`) |
| `summary` | frase breve, sulla card e in cima alla pagina del progetto |
| `stack` | riga grigia in fondo alla card (tecnologie o discipline) |
| `credit` | crediti del team, può restare vuoto |
| `cover` | immagine 4:3 (es. `assets/img/Novaquest.png`); se vuota compare "Anteprima in arrivo" |
| `role`, `period` | opzionali, compaiono nella scheda del progetto solo se compilati |
| `links` | bottoni nella pagina del progetto: `{"label": "Vedi su GitHub", "url": "https://..."}` |
| `gallery` | elenco di immagini in più per la pagina del progetto |
| `body` | paragrafi del testo lungo (ora Lorem ipsum) |

Metti `"draft": true` su un progetto per nasconderlo senza cancellarlo.
