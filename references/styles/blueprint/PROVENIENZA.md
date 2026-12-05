# Blueprint

## Tavole d’officina · 5 dicembre 2026

Il [profilo](profilo.yaml) riprende le tre cianografie d’officina del
[profilo sperimentale v2](studi/2026-12-05/profilo-sperimentale-v2.yaml).
Le [composizioni](composizioni.yaml) conservano i colori e i rapporti fra
testo e disegno delle prove E, G e H. La tavola F su fondo cobalto ha
ispirato lo studio di Digital Blueprint.

## Esempi del test v2

I tre PNG sono gli originali ImageGen da 1122 × 1402 pixel. Il registro
del confronto `outputs/blueprint-fedelta-2026-12-05/ricerca/registro.json`
ne conferma le impronte SHA-256. Ogni file di testo conserva il prompt
esatto della relativa chiamata, compreso il nome Digital Blueprint usato
prima della separazione. In tutti e tre i casi ImageGen ha ricevuto il
prompt e `transparent_background: false`, senza allegati.

| Caso | Composizione | Esempio | Prompt |
| --- | --- | --- | --- |
| 04 · E | Due viste e cartiglio | [Battente](studi/2026-12-05/battente.png) | [Testo inviato](studi/2026-12-05/battente.txt) |
| 02 · G | Parola nel prospetto | [Ponte](studi/2026-12-05/ponte.png) | [Testo inviato](studi/2026-12-05/ponte.txt) |
| 03 · H | Frase su più livelli | [Officina](studi/2026-12-05/officina.png) | [Testo inviato](studi/2026-12-05/officina.txt) |

Il battente è l’anteprima principale. Mostra il cartiglio, le due viste
coordinate e la correzione a matita. Le immagini dello studio rendono
molte minuscole in maiuscolo tecnico. Per le nuove card il profilo
richiede di rispettare le maiuscole e le minuscole della frase fornita.

Nel confronto alla cieca un valutatore ha scelto per la pubblicazione
tutte e tre queste immagini rispetto alle rispettive generazioni con il
solo prompt letterale. La quarta coppia riguardava la composizione F.
Il confronto precede la separazione degli stili. Gli adattamenti di
Blueprint ai testi molto brevi devono ancora essere provati.
