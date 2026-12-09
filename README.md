# Quote Card Designer

Trasforma una frase, un brano o una citazione tratta da un articolo in una **quote card pronta da condividere**. Puoi scegliere fra **120 stili in 11 categorie** oppure chiedere alla skill di proporti i tre più adatti al testo.

**[Scarica la skill v0.5.17](https://github.com/vincos73/quote-card-designer/releases/download/v0.5.17/quote-card-designer-0.5.17.zip)** · [Note della release](https://github.com/vincos73/quote-card-designer/releases/tag/v0.5.17) · [Catalogo visivo](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/)

## Otto nuovi stili nella 0.5.17

«La curiosità cambia il colore delle cose» può diventare un tuffo tra i coralli o uno sguardo attraverso una veneziana. Per provare una delle due interpretazioni, indica il nome dello stile insieme alla tua frase.

Nel catalogo puoi confrontare anche gli otto nuovi stili. [Confronta Gouache, Drawn Into Reality e Color Field](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=gouache,drawn-into-reality,color-field)

| Gouache | Drawn Into Reality |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/gouache.jpg" width="300" alt="Una persona si tuffa fra i coralli. La frase è dipinta nel blu del mare."> | <img src="gallery/catalogo-v1/assets/drawn-into-reality.jpg" width="300" alt="Una figura a matita blu solleva una lamella della veneziana e scopre un paesaggio a colori."> |
| Il guazzo porta la frase dentro la scena. Qui le parole occupano la distesa blu fra i coralli. | Una figura a matita interagisce con un dettaglio della fotografia. La stessa matita scrive la frase. |

| Fracture | Tape Type |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/fracture.jpg" width="300" alt="Una frattura nel vetro verde sposta le due metà della parola ROTTA."> | <img src="gallery/catalogo-v1/assets/tape-type.jpg" width="300" alt="Strisce di nastro isolante nero formano la frase Cambia rotta. La seconda riga cambia inclinazione."> |
| La frase segue i frammenti di una lastra di vetro o di ceramica. La frattura sposta le lettere. | Strisce di nastro adesivo formano le lettere. Una piega cambia la direzione di un tratto o di una riga. |

| Copy Drag | Moiré |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/copy-drag.jpg" width="300" alt="Una scia curva di toner collega la parola domanda al resto della frase."> | <img src="gallery/catalogo-v1/assets/raster-chorus.jpg" width="300" alt="Le lettere turchesi della frase Il futuro è aperto si prolungano in onde di punti su fondo nero."> |
| Come quando si muove il foglio durante una fotocopia, il toner prolunga le lettere e disegna una curva fra le righe. | Due retini leggermente ruotati disegnano onde dentro le lettere. La scia può estendersi oltre la parola. |

| Color Field | Visual Inventory |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/color-field.jpg" width="300" alt="La tela affiora nelle lettere fra campiture rosse e blu."> | <img src="gallery/catalogo-v1/assets/visual-inventory.jpg" width="300" alt="Forbici, un disco arancione e il foglio da cui è stato ritagliato circondano la frase sul progetto."> |
| Le parole emergono nei punti in cui il pennello lascia scoperta la tela. Le campiture possono anche scandire le pause. | Una raccolta di oggetti fotografati dall’alto racconta la frase. Qui il disco e il foro nel foglio mostrano cosa è stato tolto. |

Puoi chiedere **Moiré** anche con il nome *Raster Chorus* e **Drawn Into Reality** con il nome *Second World*.

## Per i testi lunghi

Quando incolli un brano da riportare per intero, la skill tiene conto delle pause, dei passaggi di senso e dello spazio disponibile. Se il testo è lungo, per le tre proposte dà la precedenza ai sei stili del filtro **[Adatti ai testi lunghi](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1)**. Se hai già scelto uno stile, puoi chiederlo anche fuori da questa selezione.

Qui sotto trovi due possibilità. **Story in the Margin** accompagna il racconto con un disegno verticale. **Literary Editorial** lascia spazio alle pause e può affiancare al brano una breve nota di lettura.

| Story in the Margin | Literary Editorial |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/racconto-sul-margine.jpg" width="320" alt="Il viaggio serale in traghetto raccontato lungo il margine con un disegno a inchiostro blu e rosso"> | <img src="gallery/catalogo-v1/assets/literary-editorial.jpg" width="320" alt="Un racconto sulla scelta di cambiare città, con una domanda a margine e il disegno di una città in un vaso"> |

## Installa la skill

Per generare nuove card e modificare immagini con la skill serve **ImageGen** integrato nell’ambiente che usi.

### Codex

1. Estrai lo ZIP della release. Conserva l’intera cartella `quote-card-designer/` con `SKILL.md` e le sue risorse.
2. Copia la cartella in `~/.agents/skills/` per usarla in tutti i progetti, oppure in `.agents/skills/` alla radice del tuo repository. Se stai aggiornando una copia esistente, salvala prima di sostituirla.
3. In una nuova chat Codex, prova a scrivere il messaggio qui sotto. Se la skill non compare, riavvia Codex. [Guida ufficiale alle skill](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

```text
Usa $quote-card-designer. Crea una card Optical a onde, in bianco e nero, con la frase «Una buona domanda sposta il confine».
```

[Checksum SHA-256 dello ZIP](https://github.com/vincos73/quote-card-designer/releases/download/v0.5.17/quote-card-designer-0.5.17.zip.sha256)

### ChatGPT Work

Se il tuo workspace consente di aggiungere skill personalizzate agli agenti, apri il tuo agente, scegli **Add skill** e carica la skill seguendo le opzioni dell’interfaccia. [Guida agli agenti con skill](https://developers.openai.com/cookbook/articles/chatgpt-agents-sales-meeting-prep)

## Come si usa

1. **Parti dal testo.** Incolla una frase o un testo più lungo, oppure invia il link a un articolo. Da un articolo la skill propone un passaggio verificato nella fonte e l’attribuzione, quando può verificarla.
2. **Confronta tre stili.** La skill spiega perché li ha proposti e ti dà un link per vedere gli esempi nello stesso ordine. Rispondi con il nome dello stile o con «scegli tu». Se dai una frase e chiedi direttamente una card in stile collage, la skill sceglie una tecnica adatta e procede con la creazione. [Esempio di confronto](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=neo-swiss,cyanotype,linocut)
3. **Genera e rifinisci.** ImageGen crea l’intera composizione. Il formato di partenza è verticale 4:5. Puoi indicare un altro formato, colori o una firma. La skill controlla testo, accenti, punteggiatura e leggibilità. L’attribuzione, se presente, è allineata a destra. Le virgolette esterne si aggiungono su richiesta.

Per chiedere una revisione, indica la card da modificare e il dettaglio su cui intervenire. Per aggiungere un logo a una card approvata, allega il PNG originale. Lo script incluso lo posiziona vicino a un bordo e salva una nuova copia. Questa operazione usa Python e Pillow. [Esempio e verifiche del logo](releases/0.5.5.md)

## Novità della skill

- **[Otto nuovi stili nella 0.5.17](releases/0.5.17.md)** portano la raccolta a 120 stili. Puoi vedere le [otto anteprime](#otto-nuovi-stili-nella-0517) e chiedere ciascuno stile per nome.
- **[Sei stili per i brani lunghi nella 0.5.16](releases/0.5.16.md)**. Alle due proposte illustrate qui sopra si aggiungono Editorial Matrix, Modern Minimalism, Filament Collage e Marker Editorial. La skill riconosce quando serve più spazio anche se nella richiesta non scrivi «testo lungo».
- **[Story in the Margin nella 0.5.15](releases/0.5.15.md)** è il nuovo nome di Racconto sul margine. Puoi ancora cercarlo o chiederlo in italiano.
- **[Testi lunghi nella 0.5.14](releases/0.5.14.md)**. Due stili per leggere brani interi sul telefono e un filtro dedicato nel [catalogo](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1).
- **[Spec Sheet nella 0.5.13](releases/0.5.13.md)** mostra lo stesso soggetto a due scale. Nell’esempio dello strappo, il dettaglio rivela i fili che tengono ancora insieme i lembi. [Confronta le tre tavole](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=spec-sheet,blueprint,digital-blueprint)
- **[Blueprint e Digital Blueprint nella 0.5.12](releases/0.5.12.md)**. Chiedi Blueprint per una cianografia d’officina su carta, oppure Digital Blueprint per una tavola CAD con testo monospaziato bianco. Sport, Food e Civic restano nella libreria di sviluppo. [Confronta i due stili con Cyanotype](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=blueprint,digital-blueprint,cyanotype)
- **[Tre stili rinnovati nella 0.5.11](releases/0.5.11.md)**. Pixel Art diventa surreale, Art Déco adatta le lettere alla lunghezza della frase e Art Nouveau si ispira ai manifesti illustrati della Belle Époque. [Confronta le tre card](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=pixel-art,art-deco,art-nouveau)
- **Optical, v0.5.10.** Con Hidden Typography, le lettere prendono forma dove le bande diventano più dense e si spostano leggermente. Le onde in bianco e nero sono il riferimento incluso nello ZIP. Puoi chiedere archi concentrici, diagonali o una variante in avorio. [Prove visive di Optical](references/styles/optical-motion/studi/2026-12-01-hidden-typography/prove.md)
- **Dynamic Gradient, v0.5.9.** Lo sfondo riprende la luce rifratta fuori fuoco, con velature di colore, profondità fotografica e grana sottile. [Note su Dynamic Gradient](releases/0.5.9.md)

[Indice dei 120 stili](https://github.com/vincos73/quote-card-designer/blob/v0.5.17/references/catalogo-v1.yaml) · [Catalogo online della 0.5.17](gallery/catalogo-v1/pubblicazione-v18.json) · [Verifiche della versione 0.5.17](releases/0.5.17-qa.json)

## Sorgenti e sviluppo

- [Istruzioni della skill](SKILL.md) · [Libreria di sviluppo](references/catalogo-stili.yaml) · [Flusso di lavoro fra computer](docs/SVILUPPO-STILI.md)
- [Sorgenti del catalogo visivo](gallery/catalogo-v1/README.md) · [Stato della gallery di sviluppo](gallery/GALLERY-STATUS.md) · [Studio su Editorial Interlock](docs/confronto-editorial-interlock/README.md)
- [Manifesto del pacchetto v0.5.17](releases/0.5.17-manifest.json) · [Controlli qualità della release](releases/0.5.17-qa.json)

Per rigenerare la gallery, installa le dipendenze con `python3 -m pip install -r gallery/requirements.txt` ed esegui `python3 gallery/build.py`. Per assemblare lo ZIP della skill, esegui `python3 gallery/package_skill.py`.
