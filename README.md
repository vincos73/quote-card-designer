# Quote Card Designer

Una *quote card* è un’immagine che mette in risalto una frase o un brano. Puoi condividerla sui social, inserirla in una newsletter o usarla in una presentazione.

**Quote Card Designer** è una skill che puoi installare in Codex o ChatGPT per creare queste immagini direttamente in chat. Incolla una frase, un testo più lungo o il link a un articolo. La skill ti aiuta a scegliere lo stile, compone il testo e genera l’immagine.

**[Scarica la skill in formato ZIP](https://github.com/vincos73/quote-card-designer/releases/download/v0.5.17/quote-card-designer-0.5.17.zip)** · [Come installarla](#installa-la-skill) · [Sfoglia il catalogo degli stili](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/)

## Una frase, due immagini

«La curiosità cambia il colore delle cose» può diventare un tuffo tra i coralli o uno sguardo attraverso una veneziana. Queste due card mostrano come cambia il racconto quando scegli uno stile diverso.

| Gouache | Drawn Into Reality |
| :---: | :---: |
| <img src="gallery/catalogo-v1/assets/gouache.jpg" width="300" alt="Una persona si tuffa tra i coralli. La frase è dipinta a guazzo nel blu del mare."> | <img src="gallery/catalogo-v1/assets/drawn-into-reality.jpg" width="281" alt="Una figura a matita blu solleva una lamella di una veneziana fotografata in bianco e nero. Nella fessura appare un paesaggio a colori."> |

Puoi esplorare il catalogo anche prima di installare la skill. Se trovi uno stile che ti piace, copia il nome e usalo nella chat insieme alla tua frase. [Confronta tre esempi nel catalogo](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?confronta=gouache,drawn-into-reality,color-field)

## Crea la tua prima card

Dopo l’installazione, apri una chat e prova a scrivere questo messaggio.

```text
Usa Quote Card Designer per trasformare in un’immagine la frase
«La curiosità cambia il colore delle cose». Proponimi tre stili.
```

1. **Guarda gli esempi.** La skill spiega come renderebbe la tua frase in ciascuno stile e ti dà un link per confrontare le proposte.
2. **Scegli in chat.** Rispondi con il nome dello stile oppure scrivi «scegli tu». Puoi aggiungere indicazioni sui colori, sul formato o sulla firma.
3. **Rifinisci l’immagine.** Quando ricevi la card, puoi chiedere modifiche nella stessa chat. Per esempio, «Mantieni il disegno, ingrandisci la frase e sposta la firma più in basso».

Il formato di partenza è verticale 4:5. La skill conserva le parole e la punteggiatura, adatta gli a capo allo spazio disponibile e allinea a destra il nome dell’autore, se presente. Se vuoi che le virgolette compaiano nell’immagine, chiedilo esplicitamente.

## Altri modi per usarla

- **Hai già scelto lo stile.** «Crea una card quadrata in stile Tape Type con la frase “Cambia rotta.” Usa nastro nero su carta chiara».
- **Parti da un articolo.** Incolla il link e chiedi «Trova una citazione che riassuma il punto di vista dell’autore. Prima di creare la card, mostrami il passaggio esatto e a chi attribuirlo». Se la pagina è inaccessibile, puoi incollare il testo.
- **Vuoi riportare un brano per intero.** Incollalo e specifica «Mantieni tutto il testo e proponimi stili leggibili sul telefono». Puoi anche consultare gli [stili adatti ai testi lunghi](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1).
- **Vuoi aggiungere un logo.** Quando la card ti soddisfa, allega il logo originale in PNG e indica dove posizionarlo. Per questa operazione la skill usa uno script incluso che richiede Python e Pillow. [Esempio di applicazione del logo](releases/0.5.5.md)

## Installa la skill

Per creare e modificare le immagini serve un ambiente con la generazione di immagini di OpenAI (ImageGen) e il supporto alle skill personalizzate.

Scarica lo ZIP dal link in cima alla pagina. Lo trovi anche nella sezione **Assets** dell’[ultima versione](https://github.com/vincos73/quote-card-designer/releases/latest), con il nome `quote-card-designer-<versione>.zip`.

### Codex

1. Estrai lo ZIP. All’interno trovi la cartella `quote-card-designer`, che contiene `SKILL.md` e le risorse della skill.
2. Copia l’intera cartella in `~/.agents/skills/` per usarla in tutti i progetti. Per usarla in un solo progetto, copiala in `.agents/skills/` nella cartella del progetto. Se stai aggiornando una copia esistente, salvala prima di sostituirla.
3. Apri una nuova chat e digita `$quote-card-designer` seguito dalla tua richiesta. Se la skill non compare, riavvia Codex.

[Guida alle skill di Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

### ChatGPT

Se il tuo spazio di lavoro consente di caricare skill personalizzate, apri **Plugin → Skills → Add → Upload from your computer** e seleziona lo ZIP. Una volta completata l’installazione, chiedi in chat di usare Quote Card Designer. Se configuri un agente, puoi aggiungere la skill dalle sue impostazioni con **Add skill**.

[Guida alle skill di ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Versioni e sviluppo

Le [note delle versioni](https://github.com/vincos73/quote-card-designer/releases) raccolgono gli aggiornamenti e i pacchetti da scaricare. Accanto allo ZIP trovi il file `.sha256` per verificarne l’integrità.

Per esplorare il progetto puoi leggere le [istruzioni della skill](SKILL.md), consultare gli [stili inclusi](references/catalogo-v1.yaml) o seguire la [guida allo sviluppo degli stili](docs/SVILUPPO-STILI.md).

I [sorgenti del catalogo visivo](gallery/catalogo-v1/README.md) contengono le anteprime pubbliche. La [libreria di sviluppo](references/catalogo-stili.yaml) comprende anche gli esperimenti. Per rigenerare la libreria e preparare il pacchetto, segui le [istruzioni di verifica e distribuzione](docs/SVILUPPO-STILI.md#verifiche-e-release).
