# Quote Card Designer

Una *quote card* è un’immagine che mette in risalto una frase o un brano. Puoi condividerla sui social, inserirla in una newsletter o usarla in una presentazione.

**Quote Card Designer** è una skill per Claude, ChatGPT, Gemini e Codex. Dopo averla installata, incolla in chat una frase, un testo più lungo o il link a un articolo. La skill ti aiuta a scegliere lo stile e a disporre le parole nell’immagine.

Se la chat ha accesso a un generatore di immagini, puoi creare la card direttamente lì. Altrimenti la skill prepara un *prompt*, cioè le istruzioni complete da copiare nel generatore che preferisci.

**[Scarica lo ZIP per Claude, ChatGPT, Gemini e Codex](https://github.com/vincos73/quote-card-designer/releases/download/v0.7.0/quote-card-designer-0.7.0.zip)** · [Come installare la skill](#installa-la-skill) · [Sfoglia il catalogo degli stili](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/)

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

1. **Confronta le idee.** Per ciascuno stile leggi cosa succederebbe nella tua immagine. In una proposta la parola «colore» potrebbe apparire fra i coralli, in un’altra una matita potrebbe disegnare la mano che solleva la veneziana. Il link al catalogo mostra esempi degli stili.
2. **Scegli in chat.** Rispondi con il nome dello stile oppure scrivi «scegli tu». Puoi aggiungere colori, formato o firma. La selezione fatta sul sito non arriva alla chat.
3. **Rifinisci la card.** Per esempio, «Mantieni il disegno, ingrandisci la frase e sposta la firma più in basso».

Il formato di partenza è verticale 4:5. La skill conserva le parole e la punteggiatura, adatta gli a capo allo spazio disponibile e allinea a destra il nome dell’autore, se presente. Se vuoi che le virgolette compaiano nell’immagine, chiedilo esplicitamente.

**Prima di pubblicare**, rileggi sempre l’immagine. I generatori possono sbagliare una parola, una cifra o un nome. Se dopo la correzione il testo resta errato o la skill non può verificarlo, ricevi una bozza con il testo corretto in chat.

## Altri modi per usarla

| Cosa vuoi fare | Cosa puoi scrivere in chat |
| --- | --- |
| Creare subito la card nello stile scelto | «Crea una card quadrata in stile Tape Type con la frase “Cambia rotta.” Usa nastro nero su carta chiara». |
| Delegare la scelta | «Crea una card con “Ci sono porte che si aprono soltanto da dentro.” Scegli tu lo stile». |
| Confrontare due idee | «Proponimi due alternative a Gouache per la mia frase. Vorrei evitare le fotografie». |
| Estrarre solo una citazione | «Da questo articolo estrai una frase e indicami chi l’ha detta». Aggiungi il link oppure incolla il testo. |
| Impaginare un brano | «Mantieni tutti i capoversi e proponimi stili leggibili sul telefono». Incolla il brano o esplora gli [stili per testi lunghi](https://quote-card-designer-catalogo-v1.vincos.chatgpt.site/?testi-lunghi=1). |
| Usare un altro generatore | «Dammi solo il prompt per una card verticale in stile Linocut con la frase “Il silenzio lascia un segno.”». |

Se chiedi consigli senza indicare un numero, ricevi tre idee con un link per confrontarle. Se hai già scelto o deleghi la scelta, la skill procede appena ha il testo e le indicazioni necessarie.

### Aggiungere un logo

Allega il file originale, per esempio un PNG trasparente. Puoi usarlo in una nuova card o su una che hai già approvato. La skill lascia libero lo spazio per il marchio e lo applica come livello separato con un editor, se disponibile. Altrimenti ricevi la card senza logo e le misure per posizionarlo a mano. [Guarda un esempio](releases/0.5.5.md)

## Installa la skill

**Usa lo stesso ZIP su tutte le piattaforme.** Claude e ChatGPT ricevono lo ZIP intero. Per Gemini e Codex devi prima estrarre la cartella.

Scarica il pacchetto dal link in cima alla pagina oppure scegli `quote-card-designer-<versione>.zip` nella sezione **Assets** dell’[ultima versione](https://github.com/vincos73/quote-card-designer/releases/latest). Gli archivi **Source code** e il comando **Code → Download ZIP** includono l’intero progetto e superano il limite di file di Claude.

### Claude

1. Apri **Plugins → Add → Upload plugin**. Se nella barra laterale vedi **Customize**, segui **Customize → Skills → + → Create skill → Upload a skill**.
2. Seleziona lo ZIP **senza estrarlo**.
3. Verifica che la skill sia attiva e prova il [primo esempio](#crea-la-tua-prima-card) in una nuova chat.

[Guida alle skill di Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### ChatGPT

1. Apri **Plugins → Skills → Add → Upload from your computer**. L’opzione è disponibile solo negli spazi di lavoro che consentono di caricare skill personalizzate.
2. Seleziona lo ZIP **senza estrarlo** e attendi il controllo di ChatGPT.
3. Quando la skill è disponibile, chiedi in chat di usare Quote Card Designer. Puoi anche aggiungerla a un agente con **Add skill** nelle sue impostazioni.

[Guida alle skill di ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Gemini

1. **Estrai lo ZIP in una cartella nuova e vuota.** Se unisci due versioni, può restare uno script che impedisce a Gemini di avviare la skill. Apri `quote-card-designer` e controlla che contenga direttamente `SKILL.md`, `references` e `agents`. Se trovi una cartella `scripts`, riparti dallo ZIP della release in una cartella vuota.
2. Nella pagina **Skill** di Gemini seleziona **Crea → Carica**. Scegli **l’intera cartella `quote-card-designer`** per includere tutti gli stili.
3. Conferma con **Carica**, controlla le istruzioni e seleziona **Crea**. Se hai già una versione precedente, seleziona la nuova skill al suo posto.
4. Apri una nuova chat e prova il [primo esempio](#crea-la-tua-prima-card).

[Guida all’importazione delle skill in Gemini](https://support.google.com/gemini/answer/18977944?hl=it)

### Codex

1. Estrai lo ZIP in una cartella vuota. All’interno trovi `quote-card-designer`, con `SKILL.md` e le risorse della skill.
2. Per una prima installazione copia l’intera cartella in `~/.agents/skills/` per tutti i progetti, oppure in `.agents/skills/` per il singolo progetto. Se aggiorni una copia esistente, per esempio in `~/.codex/skills/`, salvala fuori dalle cartelle delle skill e sostituiscila per intero nello stesso percorso. Evita di mantenere due copie attive.
3. Apri una nuova chat e digita `$quote-card-designer` seguito dalla tua richiesta. Se la skill non compare, riavvia Codex.

[Guida alle skill di Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills)

## Versioni e sviluppo

Le [note delle versioni](https://github.com/vincos73/quote-card-designer/releases) raccolgono gli aggiornamenti e i pacchetti da scaricare. Accanto allo ZIP trovi il file `.sha256` per verificarne l’integrità.

Per facilitare l’importazione in Gemini, lo ZIP è privo di script. Se usi Python e Pillow, puoi scaricare separatamente lo [strumento facoltativo per applicare il logo](scripts/apply_logo.py).

Per esplorare il progetto puoi leggere le [istruzioni della skill](SKILL.md), consultare le [schede sintetiche degli stili](references/schede-stile.md) o ripetere le [prove in chat](evals/README.md).

I [sorgenti del catalogo visivo](gallery/catalogo-v1/README.md) contengono le anteprime pubbliche. La [libreria di sviluppo](references/catalogo-stili.yaml) comprende anche gli esperimenti. Per rigenerare la libreria e preparare il pacchetto, segui le [istruzioni di verifica e distribuzione](docs/SVILUPPO-STILI.md#verifiche-e-release).
