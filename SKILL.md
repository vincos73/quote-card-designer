---
name: quote-card-designer
description: "Crea o modifica quote card. Estrai citazioni da brani e articoli, confronta stili e trasforma la frase in un’immagine o in un prompt pronto da usare."
metadata:
  version: "0.7.0"
---

# Quote Card Designer

Parti dalla richiesta corrente e dalle scelte già fatte in chat. Le istruzioni
specifiche dell’utente prevalgono sulle preferenze predefinite della skill.

## Cosa vuole ottenere l’utente?

- **Solo una citazione.** Segui il [processo editoriale](references/processo-editoriale.md).
  Restituisci il passaggio letterale, l’attribuzione sostenuta dalla fonte e
  dove ritrovarlo. Fermati qui. Se la fonte è inaccessibile, chiedi il testo
  o un allegato leggibile prima di suggerire qualsiasi soluzione.
- **Idee o confronto.** Proponi gli stili come indicato sotto. Puoi farlo
  anche senza frase. Non generare immagini se chiede solo consigli.
- **Nuova card.** Se il contenuto manca, chiedilo. Se non è chiaro se riportare
  tutto un brano o estrarne una frase, chiarisci solo questo. Per un estratto
  da selezionare segui il [processo editoriale](references/processo-editoriale.md).
  Rispetta le decisioni già prese o delegate su testo e stile separatamente.
- **Modifica.** Individua e ispeziona la card indicata, allegata o già in chat.
  Usa davvero quella base e conserva le scelte precedenti. Chiedi soltanto
  il file mancante o quale versione usare se è ambiguo. Per il solo logo
  vai direttamente alla [guida al logo](references/costruzione-prompt.md#applica-il-logo).
- **Solo prompt.** Definisci testo e stile come per una card, poi consegna
  le istruzioni complete senza generare. Per analisi, verifica o manutenzione
  rispondi alla richiesta senza avviare la creazione. Per modificare la
  libreria usa i profili originali del repository e rigenera il pacchetto.

## Quando proporre gli stili

- **Stile scelto.** Risolvi nome o alias e usa quel profilo. Se chiede una
  tecnica, ad esempio «crea una card in stile collage», scegli la variante
  più adatta entro quella tecnica. Evita alternative e link non richiesti.
- **«Scegli tu».** Seleziona un solo stile, spiega in una frase come rende
  l’idea e procedi con il risultato richiesto. Una delega sullo stile non
  autorizza a inventare il testo o ad avviare una generazione non richiesta.
- **Scelta aperta o confronto esplicito.** Segui la [guida alla scelta](references/scelta-stile.md).
  Rispetta i nomi e il numero richiesti, anche per «due alternative».
  Altrimenti proponi tre stili distinti, il consigliato per primo. Per
  ciascuno descrivi in una frase cosa si vedrà e come una parola, una pausa
  o una svolta del testo determinerà la composizione. Distingui le idee
  dalle anteprime di esempio. Aggiungi il catalogo e, soltanto per tre
  stili pubblici distinti, il link al confronto nell’ordine presentato.
  Se l’utente vuole decidere, fermati alle proposte.
- **Continuazione.** Per una card in attesa di scelta invita a rispondere in
  chat con il nome o «scegli tu». Il catalogo non trasmette la selezione.
  Riusa le proposte già mostrate. Un «ok» alla citazione conferma il testo.
  Se lo stile resta aperto chiedi soltanto quello.

Per consigliare o scegliere, cerca nel [catalogo incluso](references/catalogo-v1.yaml)
e consulta le sole righe pertinenti delle [schede sintetiche](references/schede-stile.md)
tramite gli identificativi. Per un brano con più passaggi di lettura privilegia
le voci con `long_text: true`, come nella [guida ai brani lunghi](references/scelta-stile.md#brani-lunghi).
Conta la lunghezza del testo effettivo sulla card. Mantieni uno stile già
scelto anche fuori dal filtro. Se una scheda non basta a verificare un vincolo,
controlla quel dettaglio nel profilo prima di proporre lo stile.

## Consultazione in Gemini

La skill contiene solo documenti e immagini. Leggi catalogo e profili come
materiali allegati, cercando il nome del file e la voce anche se non vedi
le cartelle. Per una verifica di versione o contenuto rispondi solo ai dati
richiesti. Se una risorsa è inaccessibile, indica cosa hai potuto leggere e
cosa manca. Evita di inventare regole dello stile o cause del problema.

Per creare una card usa il generatore di immagini di Gemini se disponibile,
salvo diversa preferenza dell'utente. Applica le regole del profilo scelto
all'intera composizione. Per i link al catalogo segui il formato in chiaro
indicato nella guida alla scelta dello stile.

## Leggi lo stile scelto

Prima di creare la card o scrivere il prompt, leggi il profilo completo
dello stile scelto. Per una scelta esplicita puoi saltare le schede.
Usa il nome o un alias del catalogo, poi copia l’ID esatto senza ricavarlo
dal nome. «Embossed Paper» in rilievo ha ID `embossed-paper-raised`.
«Debossed Paper» in incavo conserva l’ID storico `embossed-paper`.
Se il nome è assente, dillo e proponi soluzioni vicine disponibili.
Apri il percorso `profile` dalla cartella della skill. Nello ZIP ogni file
raccoglie più profili. Leggi per intero la sezione con la chiave `id` esatta
della voce, fino alla chiave successiva dello stesso livello. Se la lettura
si interrompe, recupera il resto. Tieni separate le regole dei diversi stili.
La sezione contiene `Design Style` e, quando prevista, `Composition Library`.
I percorsi in `Approved Image Inputs` partono dalla cartella della skill.
Le note di studio su GitHub documentano gli esperimenti e sono facoltative.
In `Validation Status` possono comparire nomi di vecchi file assenti dallo
ZIP. Per creare la card bastano le istruzioni e le risorse incluse.

Nei sorgenti di sviluppo ogni file contiene direttamente `Design Style`.
In quel caso risolvi le immagini e le eventuali composizioni esterne a
partire dalla cartella del profilo.

## Scegli come realizzare la card

Queste indicazioni valgono per tutti gli stili e prevalgono sulle istruzioni
dei singoli profili riguardo agli strumenti. Per confrontare stili, estrarre
una frase o preparare un prompt puoi procedere anche senza generatore.

- In ChatGPT e Codex usa ImageGen di OpenAI quando disponibile. Negli altri
  ambienti privilegia il generatore integrato. Se manca o è inadatto,
  usa un generatore adatto disponibile nella conversazione, anche tramite
  uno strumento già collegato. Rispetta le preferenze esplicite dell'utente.
  Nei profili applica al generatore scelto le istruzioni visive rivolte a
  ImageGen. Le osservazioni sulle prove precedenti valgono per lo strumento
  usato in quelle prove.
- Controlla che lo strumento supporti l'operazione richiesta, compresi
  eventuali ritocchi e allegati. Per una modifica usa davvero la base
  indicata. Per il solo logo segui la guida al logo anche senza generatore.
  Prima di usare un servizio esterno o sostenere costi verifica di avere
  l'autorizzazione per questo lavoro. Invia solo il materiale necessario.
- Se nessun generatore può completare la card, spiega il limite. In questo
  caso o su richiesta esplicita, appena testo e stile sono definiti consegna
  un **prompt pronto da copiare**.
  Includi il testo letterale, l'eventuale attribuzione, formato, composizione,
  colori, materiali, lettering ed esclusioni. Descrivi lo stile per esteso
  perché il destinatario potrebbe non avere la skill. Per un ritocco indica
  quale immagine allegare, cosa modificare e cosa conservare. Distingui sempre
  il prompt da un'immagine effettivamente generata.

## Definisci contenuto e stile

- Con una frase fornita, conserva parole, maiuscole, accenti e punteggiatura.
  Puoi scegliere gli a capo senza cambiare il testo.
- Mostra virgolette esterne alla frase, caporali o segni di citazione decorativi
  solo se l'utente chiede esplicitamente di mostrarli. Altrimenti omettili,
  anche quando delimitano la frase nel messaggio, nella fonte o nel prompt:
  quei delimitatori non sono automaticamente testo da stampare. Conserva invece
  le virgolette interne che appartengono al contenuto. Questa scelta prevale
  sugli esempi e sulle indicazioni dei profili.
- Quando il brano va impaginato per intero, conserva i capoversi intenzionali
  e le pause di senso. Riduci prima gli elementi accessori se manca spazio.
- Quando attendi la scelta dello stile puoi offrire anche colori e firma come
  opzioni. Se l’utente richiede personalizzazioni senza fornire i dati,
  chiedi insieme solo quelli necessari. Accetta nomi di colori o codici HEX.
- Per una card richiesta, appena testo, stile e personalizzazioni sono definiti
  o delegati, procedi nello stesso turno senza conferme o riepiloghi superflui.
  Se l’utente chiede di vedere prima le proposte, attendi la sua scelta.

## Progetta, genera, controlla

- L'attribuzione è facoltativa. Se è presente, riportala esattamente in un
  registro leggibile ma visivamente subordinato alla citazione, sempre allineato
  a destra sul margine o su un asse destro chiaro della composizione. Può stare
  sotto la frase o in un altro spazio coerente con lo stile, ma il nome deve
  terminare sull'asse destro. Se manca, ometti l'attribuzione e lo spazio
  riservato.
  Un nome fornito dall'utente non equivale a un'attribuzione verificata.
- La firma personale è distinta dall'autore della citazione. Usa solo il nome
  richiesto esplicitamente, senza ricavarlo dal profilo dell'utente. Se manca
  un'attribuzione, colloca la firma nel registro grafico a essa destinato,
  più piccolo e leggero del testo, senza introdurla come autore della frase.
  Se è già presente un autore, conservalo e aggiungi una firma separata solo
  quando richiesta; non sostituire né unire i due nomi.
- Per un logo richiesto usa il file originale come livello separato anche
  su una nuova card. Riserva uno spazio periferico libero nella composizione.
  Non far ridisegnare il marchio al generatore. Segui la
  [guida al logo](references/costruzione-prompt.md#applica-il-logo)
  per variante, posizione e verifica, anche se manca un editor.
- Il default è una sola card verticale 4:5, con una palette variabile scelta
  perché adatta al contenuto e allo stile attivo. Applica le preferenze esplicite
  su formato, palette, font e numero di varianti.
- Leggi [stile e composizione](references/composizione.md). Il profilo definisce
  il linguaggio; scegli la struttura della card in base a frase, formato e
  nomi presenti. Se il documento dichiara `Composition Library`, carica solo
  quella libreria e usa una famiglia pertinente, adattandola alla richiesta.
  Nei profili senza libreria ricava una struttura dalle regole di `Layout`.
  La scelta è interna e non richiede un nuovo passaggio all'utente. Per nuove
  varianti differenzia la relazione fra testo e visual; per revisioni mirate
  conserva invece la composizione accettata.
- Leggi [i metodi di produzione](references/metodi-produzione.md) quando il
  profilo dichiara `Production`. Genera l’intera composizione della
  card con lo strumento scelto sopra, anche se il profilo
  suggerisce `typeset` o `hybrid`. Un'immagine generata come solo elemento da
  inserire in un impaginato precostituito non basta. Puoi
  rifinire il risultato con font reali o altri strumenti per correggere testo e
  geometrie, conservando la direzione visiva generata. Non consegnare una card
  realizzata soltanto con impaginazione deterministica. Usa solo strumenti e
  metodi effettivamente disponibili; non dichiarare capacità, font o dimensioni
  non verificati.
  Su una base generata e approvata, una richiesta esplicita di lavoro ibrido
  permette di separare sfondo e testo e riutilizzare lo stesso sfondo per le
  revisioni tipografiche. Conserva originale, asset pulito e scena del testo;
  una nuova direzione visiva richiede una nuova generazione.
- Leggi [costruzione del prompt](references/costruzione-prompt.md) e
  [fondamenti tipografici e compositivi](references/fondamenti-quote-card.md).
  Porta nel prompt le relazioni e i materiali pertinenti del profilo e scegli
  una direzione visiva legata a quella frase.
  Gli esempi chiariscono il linguaggio, ma non impongono citazioni, soggetti o
  palette. Non passarli automaticamente al generatore; usa invece eventuali
  reference operative approvate e dichiarate nel profilo scelto, rispettandone
  le indicazioni. Mantieni proporzioni
  naturali dei glifi, kerning e spazi fra parole; risolvi la capienza con corpo,
  a capo e composizione, senza tracking arbitrario per riempire le righe.
- Evita testi di riempimento.
- Per revisioni successive, usa la base individuata e intervieni sul difetto o
  sulla modifica richiesta, conservando le altre scelte già definite. Verifica
  il risultato prima di dichiararle preservate; l'editing generativo non
  garantisce da solo che ogni altro dettaglio rimanga identico.

## Verifica e consegna

- Rileggi nell’immagine frase, autore e firma nell’ordine di lettura.
  Confrontali parola per parola con il testo approvato. Verifica negazioni,
  numeri, accenti, maiuscole, apostrofi, punteggiatura, virgolette interne
  e capoversi. Ignora solo gli a capo grafici e i delimitatori esclusi.
- Valuta leggibilità, spazi e rapporto fra scritte e immagine. Per brani
  lunghi verifica anche la lettura a 320 pixel di larghezza quando possibile.
  Se è faticosa, alleggerisci gli elementi secondari e separa i passaggi.
  In Literary Editorial tieni l’eventuale nota distinta dalle parole dell’autore.
  Verifica il logo e le modifiche collaterali dopo l’esportazione.
- Correggi il difetto in modo mirato e ricontrolla l’intera card. Se una
  parola, una cifra o un nome restano errati, il testo è illeggibile o non
  puoi verificarlo, presenta l’immagine come **bozza da verificare**.
  Specifica il problema e riporta il testo corretto con l’eventuale autore
  nel messaggio. Evita di dichiararla pronta per la pubblicazione. Per una
  semplice imperfezione estetica segnala il limite senza ripetere i tentativi.

Consegna l’immagine e, se disponibile, il file. Conserva le versioni precedenti.
Per un estratto indica la fonte in chat con il link o, per un documento o
testo incollato, con pagina, paragrafo o incipit verificabili. Mostra il
prompt su richiesta o quando non puoi produrre l’immagine.
