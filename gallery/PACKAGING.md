# Un solo ZIP per Claude, ChatGPT, Codex e Gemini

Esegui i comandi dalla radice di un clone Git con la cronologia completa.
Usa una copia pulita per verificare esattamente i file che pubblicherai.

```sh
python3 -m pip install -r gallery/requirements.txt
python3 -m unittest discover -s gallery/tests -v
python3 gallery/package_skill.py
```

Il comando crea `build/quote-card-designer-<versione>.zip` e si ferma se il
file esiste già. Per una prova puoi scegliere una nuova destinazione con
`--output`. Pubblica lo ZIP e il suo SHA-256 negli allegati della release.
L'installazione locale e l'aggiornamento dei siti restano operazioni separate.

## Versioni e selezione

La versione dello ZIP viene da `metadata.version` in `SKILL.md`. Il campo
`catalog_version` identifica la selezione visiva. Deve coincidere fra
`references/catalogo-v1.yaml` e `release_selection` in
`references/catalogo-stili.yaml`. Può rimanere invariato quando cambia
soltanto la distribuzione o il modo di usare la skill.

Continua a modificare i profili indicati dal catalogo di sviluppo. Durante
la preparazione dello ZIP il programma raggruppa fino a quattro profili
della stessa categoria per file e incorpora le raccolte di composizioni.
Nel catalogo incluso, in formato 2.0, apri il percorso `profile` dalla radice
della skill e leggi la sezione identificata da `id`.

Lo ZIP ha una sola cartella `quote-card-designer/`, con `SKILL.md` al suo
interno. Include anche `agents/openai.yaml` per l'interfaccia di Codex.
In Gemini carica la cartella estratta, così il file di istruzioni si trova
al primo livello. Il pacchetto contiene solo Markdown, YAML e immagini.
Lo strumento facoltativo per il logo resta in `scripts/apply_logo.py` nel
repository. La preparazione si interrompe oltre i 100 file accettati da
Gemini, una soglia che rispetta anche il limite di 200 file di Claude.
I test estraggono lo ZIP e confrontano selezione, alias, profili, composizioni
e risorse con i sorgenti. Verificano anche il limite a 100 e 101 file.
L'importazione negli account va provata separatamente.

## Risorse e note di studio

In `package-resources.yaml` assegna un ruolo alle risorse.

- `runtime_assets` comprende le immagini approvate e
  le altre risorse necessarie. I file richiamati sono inclusi nello ZIP.
  I percorsi di `Approved Image Inputs` nello ZIP partono dalla cartella
  della skill.
- `archive_assets` comprende studi visivi, esempi e materiali storici.
  I relativi collegamenti puntano al commit indicato da `archive_revision`.
- `study_revision` indica il commit delle note di studio Markdown citate
  nei profili. Queste note si possono consultare su GitHub. Tutte le regole
  visive e le composizioni necessarie alla creazione restano nello ZIP.

Prima di creare ogni collegamento all'archivio, il programma confronta i byte
locali con quelli del file nel commit indicato. Se aggiorni una risorsa di
studio, pubblica il commit che la contiene, verifica che sia raggiungibile su
GitHub e aggiorna il relativo riferimento. Chi installa la skill può usarla
senza Git e senza scaricare queste note.
