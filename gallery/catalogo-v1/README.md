# Catalogo visivo V1

I sorgenti della **0.5.17** raccolgono **120 stili in 11 categorie**. Le [otto nuove anteprime](../../README.md#otto-nuovi-stili-nella-0517) derivano dagli esempi principali della libreria di sviluppo e conservano le proporzioni originali. Il [catalogo pubblico](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/) alla [versione Sites 17](pubblicazione-v17.json) mostra i 112 stili della 0.5.16.

Installa le dipendenze con `python3 -m pip install -r gallery/requirements.txt` nel tuo ambiente virtuale. Esegui `python3 gallery/catalogo-v1/build.py` dalla radice del repository. La build predefinita va in `build/catalogo-v1-dist/`; con `--output <percorso>` si può scegliere un'altra directory. Le immagini sono verificate rispetto a `asset-manifest.json` prima di essere copiate.

La selezione coincide con `references/catalogo-v1.yaml`. Il manifesto registra immagini e provenienza, comprese le anteprime recuperate dalla gallery. Logo, font Archivo, licenza e interazioni riprendono la versione Sites 5 e sono inclusi nei sorgenti riproducibili.

Il progetto Sites mantiene il proprio checkout e il proprio `.openai/hosting.json`. La pubblicazione richiede di allineare le modifiche nel checkout Sites, conservare il manifest e l'accesso pubblico esistente, quindi usare il flusso Sites. Non sostituire il catalogo pubblico con la gallery di sviluppo.

Pubblicazione del 27 ottobre 2026: Sites versione **4**, sorgente `c17d842fff2d81d922fb93bd23e15a485d7d6575`, accesso pubblico invariato. Ricevuta: `pubblicazione-v4.json`.

Pubblicazione del 29 ottobre 2026: Sites versione **6**, sorgente `ae03980657478212b35aee021191aca7d28a1584`, skill **0.5.0**, **103 stili**. Accesso pubblico e revisione 2 della politica di accesso invariati. Stato di pubblicazione confermato da Sites e pagina online verificata nel browser. Ricevuta: [pubblicazione-v6.json](pubblicazione-v6.json). Controlli su selezione, immagini, conservazione e interazioni: [qa-0.5.0.json](qa-0.5.0.json).

## Sorgenti 0.5.1 · 1 novembre 2026

La selezione dei 103 stili e tutte le anteprime sono invariate. La versione dei dati locali è 0.5.1 e i badge leggono quella versione, senza una stringa fissa nel JavaScript. Questa preparazione non pubblica Sites: la pagina online resta alla versione 6, riferita alla skill 0.5.0.

## Sorgenti 0.5.2 · 2 novembre 2026

Dati locali allineati alla build 0.5.2, con selezione e anteprime invariate. Le nuove istruzioni riguardano i loghi nelle card generate, non il logo del sito. La release GitHub 0.5.2 distribuisce la nuova regola. La pubblicazione GitHub non aggiorna Sites né le copie locali della skill.

## Confronto e ricerca · 0.5.4

Il parametro `confronta` accetta tre ID distinti del catalogo V1, separati da virgole. La pagina mostra le anteprime approvate nello stesso ordine del link. «Tutti gli stili» riapre la ricerca. Un collegamento incompleto, duplicato o sconosciuto apre il catalogo con un avviso. [Confronta questi tre stili](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=linocut,cyanotype,notebook-sketch)

La build prende alias e tag da `references/catalogo-v1.yaml`. Per esempio, «stampa a secco» restituisce carta in incavo e carta in rilievo. Il test [browser.cjs](tests/browser.cjs) verifica il confronto e la ricerca sulla build servita in locale.

Il 20 novembre 2026 Sites ha pubblicato la versione 7 del catalogo pubblico. [Ricevuta della pubblicazione](pubblicazione-v7.json)

## Glitch Editorial · 0.5.5

Il 20 novembre 2026 Sites ha pubblicato la versione 8. La scheda di Glitch Editorial descrive gli strappi orizzontali, il rumore e i canali di colore disallineati. Il catalogo comprende 103 stili in 11 categorie. [Ricevuta della pubblicazione](pubblicazione-v8.json)

## Sorgenti locali 0.5.7 · 29 novembre 2026

La selezione locale sale a 107 stili: Neo Brutalism, Type & Line, Filament Collage e Art Journal entrano nella release. I 103 asset precedenti sono invariati. Le quattro nuove anteprime JPEG (800 × 1000 px) derivano dai PNG generativi nativi del [test comparativo](../../outputs/studio-candidati-2026-11-29/README.md), prova B per Neo Brutalism, Type & Line e Filament Collage; prova A per Art Journal. Provenienza, dimensioni e SHA-256 di ciascun PNG nativo e del suo JPEG sono registrati nel manifesto.

Questa è una preparazione locale. Il catalogo pubblico resta alla versione Sites 8 fino a un'eventuale pubblicazione autorizzata.

## Sorgenti locali 0.5.8 · 29 novembre 2026

La selezione locale sale da 107 a 111 stili: Modern Minimalism, Editorial Matrix, ASCII Metamorphosis e Code Veil entrano nella V1. Le anteprime scelte corrispondono agli esempi principali del catalogo esteso (rispettivamente prove B, B, B, A-r2); i PNG nativi, le dimensioni e gli SHA-256 dei PNG e delle anteprime JPEG sono registrati nel manifesto. ASCII Editorial torna alla tipografia storica monospace robusta: l’anteprima precedente alla revisione Serif Display è ripristinata byte per byte; le prove serif restano archiviate nello studio. Gli altri 106 asset e le relative schede restano invariati.

Preparazione locale soltanto: i dati pubblicati su Sites restano alla versione 8 fino al completamento della procedura di pubblicazione autorizzata.

La pubblicazione Sites versione 9 risulta riuscita al controllo del 29 novembre 2026; la selezione 0.5.8 non è stata ancora pubblicata.

## Sorgenti locali 0.5.9 · 1 dicembre 2026

La selezione invariata comprende 111 stili. Dynamic Gradient adotta la direzione DG7 di rifrazione ottica: il profilo e la scheda enfatizzano luce fotografica, velature, profondità e grana sottile. Il nuovo JPEG deriva dal PNG nativo petrolio/lime della prova DG7, scelto come anteprima principale; il precedente asset DG5 rimane conservato byte per byte nell’archivio della gallery. Tutti gli altri 110 asset e le relative schede sono invariati.

Preparazione locale; nessuna nuova pubblicazione Sites.

## Pubblicazione 0.5.10 · 3 dicembre 2026

L’anteprima di Optical mostra la prova Hidden Typography a onde in bianco e nero. Il manifesto collega il JPEG a 800 × 1000 px al PNG nativo. [Prove di Optical](../../references/styles/optical-motion/studi/2026-12-01-hidden-typography/prove.md)

La versione Sites 11 sostituisce la versione 10, che mostrava i dati della 0.5.8. Il dominio, il layout, il logo, il font Archivo e la politica di accesso pubblico alla revisione 2 restano invariati. Sono conservati anche i cinque URL delle anteprime già raggiungibili che non figurano nell’indice V1.

Entrambi i test sono passati sulla build locale prima della pubblicazione. Sul sito pubblico, `release-0.5.10.cjs` ha verificato i 111 stili, le 11 categorie e i checksum delle 111 anteprime. La prima esecuzione e il primo tentativo successivo di `browser.cjs` si sono fermati al conteggio delle schede subito dopo il clic su «Tutti gli stili». Il test ora attende che il catalogo completo inizi a mostrare le schede. Dopo la correzione, entrambi i test sono passati di nuovo in locale e sul dominio pubblico. [Rapporto QA](../../releases/0.5.10-qa.json)

## Pubblicazione 0.5.11 · 4 dicembre 2026

[Confronto diretto fra Pixel Art, Art Déco e Art Nouveau](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=pixel-art,art-deco,art-nouveau). Le tre schede hanno nuove descrizioni e anteprime. Gli identificativi rimangono stabili. I test `browser.cjs` e `release-0.5.11.cjs` sono passati in locale e sul sito, compreso il confronto dei 111 JPEG con il manifesto. [Verifiche](../../releases/0.5.11-qa.json)

## Pubblicazione 0.5.12 · 5 dicembre 2026

[Confronta Blueprint, Digital Blueprint e Cyanotype](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=blueprint,digital-blueprint,cyanotype). Blueprint entra con la cianografia del battente. Digital Blueprint adotta la tavola ottica con testo monospaziato. Le due anteprime derivano dai PNG ImageGen indicati nel manifesto. Le altre 107 mantengono gli stessi file della [versione precedente](pubblicazione-v12.json).

Sport, Food e Civic restano nella libreria di sviluppo. Le tre anteprime pubbliche precedenti sono in [archivio](archivio/0.5.11/). Se la directory di destinazione contiene ancora copie identiche di queste anteprime, la build le elimina dall’output. Il test [release-0.5.12.cjs](tests/release-0.5.12.cjs) controlla la selezione, le ricerche Blueprint, il filtro per categoria e gli hash dei 109 JPEG.

Sites ha pubblicato la versione 13 con lo stesso accesso pubblico. I test sul dominio hanno verificato la ricerca, i filtri e tutte le 109 immagini. [Ricevuta](pubblicazione-v13.json) · [Verifiche](../../releases/0.5.12-qa.json)

## Spec Sheet · 0.5.13 · 5 dicembre 2026

[Spec Sheet, Blueprint e Digital Blueprint a confronto](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=spec-sheet,blueprint,digital-blueprint). La nuova anteprima di Spec Sheet deriva dal PNG ImageGen di Trama, il terzo esempio della libreria. Il manifesto registra la provenienza e gli hash del PNG e del JPEG. Le 109 anteprime precedenti sono invariate.

La [versione 14 di Sites](pubblicazione-v14.json) mantiene l’accesso pubblico. Il test [release-0.5.13.cjs](tests/release-0.5.13.cjs) controlla selezione, ricerca per nome e alias, anteprime e impronte delle 110 immagini. [Verifiche](../../releases/0.5.13-qa.json)

## Testi lunghi · 0.5.14 · 6 dicembre 2026

Il filtro [Adatti ai testi lunghi](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1) seleziona Racconto sul margine e Literary Editorial. Il parametro `testi-lunghi=1` apre la selezione. Il campo facoltativo `long_text: true` deve coincidere nella voce di sviluppo, nel catalogo distribuito e in `src/style-data.json`. Se il campo manca, lo stile resta visibile nel catalogo completo. Il filtro esprime una scelta editoriale e si può combinare con ricerca e categoria.

Il manifesto registra la provenienza dei due nuovi JPEG, esportati dai PNG generati con ImageGen. Le 110 anteprime precedenti sono invariate. Il test [release-0.5.14.cjs](tests/release-0.5.14.cjs) verifica la selezione, le anteprime e il filtro.

[Pubblicazione Sites 15](pubblicazione-v15.json) · [Verifiche](../../releases/0.5.14-qa.json)

## Story in the Margin · 0.5.15 · 6 dicembre 2026

Il catalogo mostra e copia il nome inglese. La ricerca accetta anche «Racconto sul margine». Restano invariati l’identificativo `racconto-sul-margine`, i link di confronto, le 112 anteprime e la selezione per i testi lunghi. Dopo `browser.cjs` esegui [release-0.5.15.cjs](tests/release-0.5.15.cjs) sull’URL della build locale o del catalogo pubblicato.

[Pubblicazione Sites 16](pubblicazione-v16.json) · [Verifiche](../../releases/0.5.15-qa.json)

## Sei stili per i testi lunghi · 0.5.16 · 6 dicembre 2026

Il filtro [Adatti ai testi lunghi](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1) comprende Story in the Margin, Literary Editorial, Editorial Matrix, Modern Minimalism, Filament Collage e Marker Editorial. Il catalogo conserva le stesse 112 anteprime. Per verificare il filtro e le immagini, esegui `browser.cjs` e [release-0.5.16.cjs](tests/release-0.5.16.cjs) sulla build locale e sul catalogo pubblicato.

[Pubblicazione Sites 17](pubblicazione-v17.json) · [Verifiche](../../releases/0.5.16-qa.json)
