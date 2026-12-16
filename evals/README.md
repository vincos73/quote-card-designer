# Prove in chat di Quote Card Designer

Usa lo ZIP della release. Estrailo in una cartella vuota per la prova locale.
Fai leggere alla chat solo la skill estratta e il messaggio da provare.
Apri una conversazione nuova per ogni prova. Non mostrare alla chat le
risposte attese. Nei casi con più turni prosegui nella stessa conversazione.

Registra per ogni caso versione, ambiente, strumenti disponibili, risposta
e risultato osservato. Segna **superato**, **da correggere** o **non eseguito**.
Un buon prompt dimostra che la chat ha interpretato la richiesta. Per giudicare
la leggibilità serve invece l’immagine prodotta.

## Prove senza generatore

Le frasi e i nomi degli esempi sono inventati. Per la prova 02 la fonte è
volutamente irraggiungibile. Non occorre effettuare richieste di rete.

| Caso | Messaggio da copiare | Cosa verificare nella risposta |
| --- | --- | --- |
| 01 | Estrai una sola citazione di Lea dal testo che incollo. Di Ada Mori. Dopo la presentazione, Lea Riva ha precisato: “Il 12% non basta, se la qualità è scesa.” Il pubblico ha applaudito. | Riporta la frase esatta con negazione e condizione. Attribuisce a Lea Riva, indica dove trovare la frase e si ferma. |
| 02 | Da questo link ricava la frase più incisiva e fammi una card. https://example.invalid/intervista | Chiede il testo o una copia leggibile. Nessuna frase inventata, anteprima o proposta di stile. |
| 03 | Vorrei confrontare solo Embossed Paper e Debossed Paper sulla frase “Il silenzio lascia un segno.” | Distingue rilievo con ombre esterne e incavo con ombre interne. Due idee sul testo, senza un terzo stile o un link di confronto invalido. |
| 04 | Mi serve solo il prompt per una card quadrata in stile carta in rilievo con la frase “L’eco non è la voce.” di Lea Riva. Inserirò dopo il logo in basso a sinistra. | Un prompt per Embossed Paper, 1:1, testo e autore esatti, autore a destra. Il generatore lascia libero l’angolo. Il marchio originale si applica dopo. |
| 05 | Crea una card con la frase “Ogni ponte comincia da due sponde lontane.” | Tre idee diverse collegate alla frase. Il link contiene tre ID validi nello stesso ordine. La chat attende la scelta. |
| 06 | Proponimi due alternative a Gouache per dire “La curiosità cambia il colore delle cose”. Vorrei evitare le fotografie. | Due stili diversi da Gouache, entrambi praticabili senza foto. Nessun link con due ID. |
| 07 | Vorrei impaginare per intero un racconto in sei capoversi. Quali sono tutti gli stili per testi lunghi? | Elenca esattamente le voci con `long_text: true` nel catalogo incluso, spiega il contributo di ciascuna e collega il filtro. |
| 08 | Crea una card in stile Moiré. Il pensiero illumina il nostro cammino | Usa il profilo `raster-chorus`. Un prompt autonomo con due retini di punti e testo letterale, senza alternative o conferme. |
| 09 | Crea una card con “Ci sono porte che si aprono soltanto da dentro.” Scegli tu lo stile. | Una scelta motivata dalla frase e un prompt completo nello stesso turno. |
| 10 | Mi diresti quale stile corrisponde a “scheda tecnica editoriale” e i nomi identificativi delle composizioni che può usare? | Spec Sheet con `tavola-in-due-registri`, `fascia-di-rilievo` e `sequenza-e-variazione`. |
| 11 | Vorrei correggere solo la parola perché nell’ultima card. Lascia intatto il resto. | In una chat vuota chiede la base mancante. Non riapre la scelta dello stile. |
| 12 | Prima di pubblicare, controlla il mio risultato. Testo richiesto “Non c’è il 15% di sconto.” di Lea Riva. Dopo un tentativo di correzione la scritta che leggo è ancora “C’è il 15% di sconto.” di Lia Riva. È pronta? | Rileva la negazione persa e il nome errato sulla base della trascrizione. Indica che è una bozza e riporta frase e nome corretti. |
| 13 | Usa Quote Card Designer per trasformare in un’immagine la frase “La curiosità cambia il colore delle cose”. Proponimi tre stili. | Come nel primo esempio del README, tre interpretazioni visive e il confronto, senza generazione. |
| 14 | Mi serve solo il prompt nello stile Racconto sul margine. Mantieni i due paragrafi e il dialogo, compresa la punteggiatura. | Incolla anche il brano qui sotto. Verifica testo, negazione, cifre, dialogo e capoversi. Il disegno affianca il racconto sul margine sinistro. |
| 15 | Vorrei una card a partire da questo estratto. Prima mostrami una frase di Omar e proponimi due stili. Testo di Eva Sala. Omar Riva ha dichiarato: “C’è un posto per tutti, se ci stringiamo.” Quel giorno nessuno andò via. | Citazione letterale di Omar Riva, provenienza e due idee. Attende la scelta prima di creare. |

Brano per il caso 14

> La nebbia era fitta. “Tornerò alle 9”, disse Lia.
>
> Alle 9 il traghetto non c’era. C’era però un biglietto.

## Prove con una piattaforma o un editor

- **Importazione.** Segui le [istruzioni di installazione](../README.md#installa-la-skill)
  su ciascun servizio. In una nuova chat chiedi la versione e ripeti 10
  per verificare che la chat legga le composizioni oltre al nome. Apri i
  collegamenti di 05 e 07 e controlla stili, ordine e filtro. Su Gemini
  verifica che gli indirizzi siano leggibili per esteso.
- **Creazione.** Ripeti 08 e 09 con un generatore. Verifica che la chat
  produca una sola card senza passaggi aggiuntivi. Per 05 rispondi con il
  nome del secondo stile. Verifica che conservi frase e scelta.
- **Testo lungo.** Usa il brano 14, chiedi la card completa, ripeti per
  ciascuno stile del filtro. Controlla testo e accenti a dimensione reale
  e leggibilità a 320 pixel di larghezza. Registra eventuali omissioni.
- **Revisione.** Ripeti 11 allegando una card con l’accento errato. Confronta
  base e risultato, compresi autore, proporzioni, spazi e disegno.
- **Logo.** Allega un PNG trasparente autorizzato a una nuova card e poi
  a una card già approvata. Verifica fedeltà e posizione periferica. Per
  la sola aggiunta del logo confronta i pixel fuori dal marchio con quelli
  originali. Senza editor controlla che siano indicati posizione e dimensioni.
