# Monte Analisi

Gioco di preparazione allo scritto di **Analisi Matematica 2** (Ingegneria Meccanica e Gestionale, UniFI).
L'esame è una montagna: la mappa è una carta topografica generata da una vera funzione $z=f(x,y)$, il sentiero passa per
10 rifugi (i capitoli) e arriva a **Cima Esame, 3300 m = 33/33 punti**. La curva di livello a 1600 m è la soglia 16/33.

Apri `dist/index.html` in un browser: è un unico file e funziona anche offline. Le formule sono già disegnate in SVG
dentro la pagina (nessuna libreria esterna); da Google Fonts arrivano solo i caratteri tipografici, e senza rete si usano
quelli di sistema. La pagina è scritta tutta in ASCII, quindi si legge uguale qualunque codifica assuma il browser.

## Cosa contiene

| Parte | Contenuto |
| --- | --- |
| 10 capitoli, 52 lezioni | Idea, definizioni ed enunciati esatti, metodo, esempi a livelli (base, medio, esame) con soluzione passo per passo, errori da evitare, "All'esame" |
| 237 domande di lezione | Vero/Falso e multiple nel formato dello scritto, con spiegazione |
| Pareti d'esame (221 quesiti) | Una per capitolo: a ogni attacco 13 quesiti estratti (6 V/F + 7 multipla), punteggio dello scritto (+2/−1, +3/−1, 0 se salti) |
| 184 quesiti delle prove reali | 5 appelli 2025 (fila A e B), esempio di gennaio 2026, test online di luglio 2026: risposte confrontate con le chiavi ufficiali |
| Simulazione d'esame | 13 quesiti (6 V/F + 7 multipla), timer, consegna, correzione, storico dei punteggi |
| 34 domande di teoria | Risposta modello e checklist per autovalutarsi, almeno due per capitolo |
| Zaino degli errori | Ripasso a intervalli (1, 3, 7, 16 giorni) delle domande sbagliate |
| Sprint 60 s | Vero/Falso a raffica |
| 11 laboratori | Superfici 3D e limiti lungo i percorsi, gradiente, forme quadratiche, polari, Fubini, curve, campi e Green, campo di direzioni, Taylor, serie, mappa delle implicazioni |
| Libretto | Quota, gradi, 28 timbri, punteggio stimato, impostazioni, trasferimento dei progressi |
| Guida | Il percorso in cinque mosse, quando conviene rispondere o saltare, il significato dei segni |

## Salvataggio dei risultati

Aperta da claude.ai, l'app salva tutto nel tuo account con la capacità `db`, in due documenti privati
(`data/users/<id>/stato` e `data/users/<id>/risposte`): lezioni e stelle, zaino, timbri, registro delle risposte e
storico delle simulazioni (punteggio, giuste, sbagliate, bianche, esito per capitolo). Da un altro dispositivo, con lo
stesso account, i progressi si ricaricano da soli; vince la copia aggiornata più di recente. Il browser tiene comunque
una copia locale, e dal Libretto si può copiare un codice di backup. Aperta come file locale, l'app salva solo nel browser.

## Fonti e verifiche

- Programma, formato dello scritto e stile delle spiegazioni vengono dal progetto "analisi".
- Quesiti reali e risposte vengono dai fogli delle prove con le risposte ufficiali evidenziate e dalle revisioni dei test online. Ogni calcolo è stato rifatto, molti con SymPy.
- Correzioni emerse dal confronto: 9/7/2025 fila A n. 9 (campo irrotazionale) ha risposta **A = D e B = −C**, non A = D e B = C; 5/2/2025 fila B n. 8 ha un refuso nel testo ($\log(y-2)$ al posto di $\log(y-1)$), segnalato nella spiegazione.
- I pesi della simulazione sono la media dei quesiti per capitolo nelle 5 prove 2025 complete.
- Il tempo della simulazione (45 minuti di default) è una stima: si può cambiare.

## Struttura

```
src/index.html        modello della pagina
src/css/app.css       sistema visivo (token chiaro/scuro)
src/js/core.js        stato, parser dei contenuti, markup, formule, suoni
src/js/plot.js        superfici 3D, curve di livello, piano 2D
src/js/map.js         carta topografica
src/js/quiz.js        quiz, zaino, quota, timbri
src/js/labs.js        laboratori
src/js/views.js       schermate
src/js/main.js        router
src/content/chNN.txt  contenuti, un file per capitolo
assets/icons/         icone Phosphor (MIT)
tools/build.py        genera dist/index.html e dist/artifact.html
tools/math.js         disegna ogni formula in SVG (MathJax in Node, solo durante la build)
```

Dopo una modifica: `npm install` (la prima volta) e `python3 tools/build.py`. La build si ferma se una formula
non compila.

### Formato dei contenuti

```
#lesson 2.5 Piano tangente
goal: Scrivere l'equazione del piano tangente
::def Piano tangente
$$z=f(x_0,y_0)+f_x(x-x_0)+f_y(y-y_0)$$
::example esame Testo del problema
+ Passo: spiegazione
= Risultato
#quiz
?mc
Q: Testo
O: opzione 1
O: opzione 2
O: opzione 3
O: Nessuna delle precedenti
A: 2
W: Spiegazione
S: 25 giugno 2025, fila A, n. 11   (solo per i quesiti delle prove reali)
```

Blocchi: `idea`, `def`, `thm`, `method`, `example`, `trap`, `exam`, `note`, `table` (celle separate da ` ¦ `), `lab`.
Sezioni di capitolo: `#bank` (parete), `#theory` (`?th` con `K:` per la checklist), `#sheet` (formulario).

## Il manuale di teoria

`guida/` è un secondo documento, separato dal gioco: un manuale che spiega tutta la teoria del corso in prosa, capitolo per
capitolo, con le stesse sezioni 1.1–10.5 del gioco e l'indice delle 34 domande di teoria. Gli enunciati da sapere sono
evidenziati nel testo, gli esempi sono svolti per esteso e ogni capitolo chiude con una nota su come viene chiesto all'esame.
Apri `guida/dist/index.html`; `guida/dist/guida.html` è la stessa pagina senza intestazione, per gli Artifact.

```
guida/content/NN-*.md   un capitolo per file (front matter, ## N.M sezioni, blocchi :::def/thm/ex/exam e :::fig)
guida/content/_*.md     introduzione e indice delle domande di teoria
guida/figures.py        figure SVG e mappa del corso
guida/page.html         modello; guida/style.css e guida/app.js vengono incorporati
guida/build.py          genera guida/dist/ (usa tools/math.js: serve `npm install` nella radice)
```

Dopo una modifica: `python3 guida/build.py` dalla radice del repository (`python3 guida/build.py 3` costruisce solo il capitolo 3, per un'anteprima).

## Il portale degli esercizi

`esercizi/` è il terzo documento: 989 esercizi nel formato dello scritto (Vero/Falso, risposta multipla, domande di
teoria aperte), cioè i 417 quesiti dei 33 fogli reali (19 prove: 18 appelli, da giugno 2023 a luglio 2026, più il foglio
d'esempio del docente di gennaio 2026) e 572 esercizi nuovi dello stesso tipo. Ognuno ha la correzione passo per passo e
cita gli enunciati che usa. Si studia per capitolo, si simula uno scritto casuale con timer e punteggio, e nella sezione
«Appelli reali» si svolge ogni foglio esattamente com'era: stesso ordine, regole e soglia stampate (che cambiano tra 2023,
2024, 2025 e la nuova modalità di luglio 2026), svolgimenti richiesti dal foglio, poi la correzione completa. Gli errori
finiscono in «Da rivedere».

### Percorso di studio per punto

Ognuno dei 52 punti (1.1 … 10.5) ha un **percorso**: tutti e soli i quesiti reali di quel punto, raggruppati per caso
(i quesiti gemelli delle file A e B diventano un caso solo) e ordinati da Base a Impegnativo. Ogni caso dice come
riconoscerlo, svolge i passaggi con il «perché» di ciascuno e chiude con «Da ricordare». Due modi: **Studio** (soluzioni
aperte, per leggere) e **Ripasso** (si prova prima, poi si scopre). I punti senza quesiti reali diretti (8.3, 8.4, 8.5 e
10.5) mostrano la teoria e dove serve negli scritti. Si arriva dal pulsante «Studia per punto» della home (`#studia`),
e dal collegamento «Studia questo punto» in ogni capitolo. Gli stessi casi, con le stesse soluzioni, sono anche dentro
le schede del piano.

I testi sono in `esercizi/content/studio-NN.txt` (uno per capitolo):

```
@punto 7.2
breve: due righe su cosa si studia in questo punto
@caso p250625a10          # id di un quesito reale già in content/
t: titolo del caso
liv: 3                    # 1 base, 2 standard, 3 impegnativo
quando: come lo si riconosce
~1 perché il primo passo (+) dello svolgimento esistente ...   # ~N annota il passo N
ricorda: la cosa da portarsi via
gem: p250625b09           # quesiti gemelli, separati da spazio
```

I casi compaiono nell'ordine del file. La build controlla id, sezioni, indici delle note e gemelli; con
`STRICT=1 python3 esercizi/build.py` è un errore se un quesito reale non compare in nessun caso (oggi sono tutti
coperti: 239 casi per 417 quesiti).

```
esercizi/content/teoria.txt     enunciati citabili ([[chiave]] negli svolgimenti)
esercizi/content/reali-NN.txt   quesiti delle prime 13 prove raccolte (2025–2026), ordinati per capitolo
esercizi/content/appello-*.txt  quesiti degli altri fogli, un file per appello, nell'ordine del foglio
esercizi/content/prove.json     regole di punteggio e soglia stampate su ogni foglio, svolgimenti richiesti
esercizi/content/aperte.txt     domande di teoria aperte con risposta modello e punti di controllo
esercizi/content/studio-NN.txt  percorso di studio: casi, note sui passaggi, «da ricordare» (uno per capitolo)
esercizi/gen/gNN_*.py           generatori degli esercizi nuovi: risposte calcolate e controllate con SymPy
esercizi/page.html, app.js, style.css   l'applicazione
esercizi/build.py               genera esercizi/dist/ (formule già disegnate in SVG con tools/math.js)
```

Dopo una modifica: `python3 esercizi/build.py` dalla radice del repository, poi servi `esercizi/dist/`
(ad esempio `python3 -m http.server` in quella cartella): i testi sono in `dist/data/*.json`, caricati per capitolo.

## Il piano per lo scritto

`strategia/` è il quarto documento: come prepararsi agli esercizi. Divide i 417 quesiti reali in venti «ricette»
(gruppi di sezioni che si risolvono con lo stesso procedimento) e le ordina in modo goloso: ogni ricetta è quella che,
aggiunta alle precedenti, fa superare più fogli con l'85% di risposte giuste. Con le prime dieci si sarebbero superati
27 fogli su 33 con le regole stampate fino al 2026. La pagina mostra i 33 fogli come barre di punti che si colorano con
le ricette scelte (ogni casella porta al caso svolto), il metodo in quattro fasi con un calendario fino alla data dello
scritto, le regole su quando rispondere e il kit dei controesempi.

Ogni ricetta è una scheda che si apre: in alto il tipo di quesito (come riconoscerlo, i passi, la trappola, cosa fare se
si è bloccati), sotto **tutti i casi reali** di quel tipo, svolti passo per passo con il «perché» di ogni passo, il
risultato, «Da ricordare», l'errore tipico e la teoria usata. Due modi: **Studio** (soluzioni aperte) e **Ripasso** (si
sceglie la risposta, poi si apre la soluzione); la spunta «Rifatto» conta i casi ripassati. I casi non sono riscritti:
`casi.py` li legge da `esercizi/dist` (quindi da `studio-NN.txt`), rinumera le formule già disegnate in una tabella
unica e porta nella pagina solo i glifi usati (la pagina pesa circa 2,4 MB). Il portale resta per le simulazioni a tempo,
i fogli interi e «Da rivedere». Le spunte si salvano nel browser e, se disponibile, nell'account.

```
strategia/analisi.py   statistiche dai quesiti reali: frequenze, risposte, ordine delle ricette
strategia/ricette.py   testi delle ricette e kit dei controesempi
strategia/casi.py      casi svolti letti dal portale, con formule e glifi deduplicati
strategia/page.html    la pagina (i dati entrano al posto di /*DATA*/)
strategia/build.py     genera strategia/dist/strategia.html (legge esercizi/dist per i casi svolti)
```

Dopo una modifica: `python3 strategia/build.py` dalla radice del repository, dopo `esercizi/build.py`.

## Il manuale definitivo

`manuale/` è il quinto documento e riunisce in una pagina sola gli altri: la teoria del manuale (52 sezioni in dieci
capitoli), i casi reali svolti del portale (239 casi, che coprono i 417 quesiti dei 33 fogli) e l'analisi di che cosa
chiede l'esame. Ogni sezione si studia a passi: **Teoria**, **Da sapere** (gli enunciati esatti che i quesiti richiamano),
**All'esame** (come si presenta nei fogli veri, con un caso svolto per ogni tipologia, il «perché» di ogni passo, la
trappola e la teoria usata). Per ogni sezione indica quanto spesso è stata chiesta nei 19 fogli (fondamentale, frequente,
occasionale, base) e le dodici sezioni mai chieste da sole hanno solo la teoria.

La pagina «Esame» raccoglie le regole di punteggio e di soglia, il calcolatore dei punti, la mappa dei 16 punti del
programma e la tabella su quando rispondere. Ci sono poi il formulario, il kit dei controesempi, le domande aperte e una
ricerca su tutto. I progressi (teoria letta, enunciati, casi svolti o da rivedere, modo Studio/Ripasso, tema) restano nel
browser (`localStorage`) e, quando la pagina è aperta da claude.ai, anche nell'account, con unione dei due stati.

```
manuale/analisi_def.py  statistiche per sezione (fondamentale / frequente / occasionale / base)
manuale/content/        pagina «Esame» (esame.md) e kit dei controesempi (kit.md)
manuale/page.html       struttura della pagina (barra, indice, area principale, finestra)
manuale/style.css       stile, sopra quello di guida/
manuale/app.js          viste, stato, salvataggio, ricerca (i dati entrano al posto di /*@DATA@*/)
manuale/build.py        genera manuale/dist/manuale.html (riusa guida/, esercizi/dist e strategia/analisi.py)
```

Dopo una modifica: `python3 manuale/build.py` dalla radice, dopo `esercizi/build.py` (che legge `studio-NN.txt`) e
dopo `strategia/build.py` se sono cambiati i casi.

## L'allenamento

`allenamento/` è il sesto documento e serve a **fare**, non a leggere: allena i due tipi di domanda dello scritto con due
piste diverse, e le mette insieme in una stima del punteggio.

- **Vero/Falso, per concetti.** 36 concetti (cosa si chiede davvero) con 99 regole: per ognuna la forma vera, la
  trappola falsa e il perché. Tutti i 186 Vero/Falso reali dei 33 fogli stanno in una sola regola (la build lo
  controlla); i 176 quesiti «nuovi» del portale sono attaccati al concetto e servono solo per allenarsi di più.
- **Multiple, per metodi.** 20 metodi (le stesse venti ricette del piano) con quando si usa, l'idea, i passi e le
  trappole; 32 esempi svolti per intero su quesiti reali, dove ogni passo ha «che cosa facciamo», «il conto», «perché» e,
  quando serve, «da dove viene» (43 derivazioni); poi le altre multiple reali (231 in tutto) da fare «a te».
- **Simulazione** con i punteggi veri di ogni era (vecchia e nuova modalità, soglia 16), anche sui 33 fogli reali.
- **Ripasso a intervalli** (1, 3, 7, 14, 30 giorni) e **stima del punteggio**: probabilità di arrivare a 16, calcolata dalle
  risposte pesate come escono nei fogli veri; non compare prima di 8 Vero/Falso e 6 multiple diverse.

I progressi restano nel browser e, quando la pagina è aperta da claude.ai, nell'account (`data/users/<id>/allenamento2`).

```
allenamento/content/   concetti-*.txt (concetti e regole), guide-*.txt (esempi svolti), metodi.txt, derivazioni-*.txt
allenamento/js/        1-core (stato, salvataggio, stima), 2-play (quesito e sessioni), 3-views, 4-sim, 5-main
allenamento/style.css  page.html   struttura e stile
allenamento/build.py   genera allenamento/dist/allenamento.html (riusa guida/, esercizi/dist e strategia/analisi.py)
```

La build si ferma se: un Vero/Falso reale non sta in una regola, l'opzione «Giusta» di una guida non coincide con la chiave
del quesito, una guida cita una derivazione che non esiste, o un metodo non coincide con la ricetta del piano.
Dopo una modifica: `python3 allenamento/build.py` dalla radice, dopo `esercizi/build.py`.

## Capitoli 9 e 10

`capitoli910/` è il settimo documento: un portale per studiare **a fondo** gli ultimi due capitoli (equazioni
differenziali e serie), che pesano circa un quarto dei quesiti reali (108 su 417: 55 Vero/Falso e 53 multiple).

- **Dieci sezioni, cinque tappe ciascuna:** teoria (con figure e una nota «come si presenta all'esame»), enunciati da
  sapere, Vero/Falso per concetto, multiple per metodo con esempi svolti passo per passo, domanda aperta di teoria.
- **Contenuto:** 12 concetti (36 regole) che coprono tutti i 55 Vero/Falso reali, 30 esempi svolti su quesiti reali
  (135 passi, 19 derivazioni), 20 enunciati, e per la sezione 10.5, che nei fogli non esce mai da sola, 10 Vero/Falso
  nuovi segnati come tali.
- **Strumenti:** due alberi decisionali (che criterio per la serie, che tipo di equazione), il generatore della soluzione
  particolare per somiglianza, le somme parziali, il grafico di esistenza/unicità/esplosione per Cauchy, il calcolatore
  della variabile composta e le tabelle di riferimento.
- **Esame, simulazione, ripasso a intervalli e stima dei punti** sulla sola parte dei capitoli 9 e 10; la stima non
  compare prima di 6 Vero/Falso e 4 multiple diverse.

I progressi restano nel browser e, quando la pagina è aperta da claude.ai, nell'account (`data/users/<id>/capitoli910`).

```
capitoli910/content/   sezioni-*, concetti-*, nuovi-*, guide-*, derivazioni-*, strumenti-*, riferimenti-*, pagine-*
capitoli910/js/        1-core (stato, stima), 2-play, 3-views, 4-sim, 5-tools, 9-main (percorsi, eventi)
capitoli910/style.css  page.html   struttura e stile
capitoli910/build.py   genera capitoli910/dist/capitoli910.html (riusa allenamento/build.py, guida/ ed esercizi/dist)
```

La build si ferma se: un Vero/Falso reale dei capitoli 9 e 10 non sta in una regola, l'opzione «Giusta» di una guida non
coincide con la chiave del quesito, una guida cita una derivazione che non esiste, o un nodo degli alberi rimanda a un
nodo che non c'è. Dopo una modifica: `python3 capitoli910/build.py` dalla radice, dopo `esercizi/build.py`.

## Il libro

`libro/` è l'ottavo documento e il solo pensato per essere **letto di seguito**, senza scrivere: la teoria dei dieci
capitoli in ordine di corso, con dentro, sezione per sezione, ciò che serve per l'esame. Dopo la teoria di ogni
sezione c'è «All'esame»: i concetti dei Vero/Falso con la regola, il «Falso, se dicono» e i quesiti reali in cui sono
usciti; poi le multiple, con il metodo (la scheda compare nella prima sezione in cui serve) e un esempio svolto passo per
passo su un quesito reale. Chiude una sezione una riga di «Controllo a mente»: al massimo tre Vero/Falso reali con la
risposta nascosta, da svelare con un tocco.

- **Due modi di lettura.** «Completo» (circa 8 ore e mezza di lettura, 150 parole al minuto) e «Essenziale»
  (circa 6 ore), che ripiega le 31 sezioni occasionali o mai chieste, con il pulsante «Leggi comunque».
- **Contenuto:** 52 sezioni, 37 concetti (104 regole che coprono tutti i 186 Vero/Falso reali), 58 esempi svolti
  (54 dalle guide esistenti, 4 nuovi, in `libro/content/guide-nuove.txt`) più 10 casi del portale dove una sezione ha
  multiple reali ma nessuna guida, 49 derivazioni, 34 domande aperte di teoria, il formulario a fine capitolo.
  Solo quesiti reali: nessun esercizio generato.
- **Lettura:** apertura («Come leggere questo libro» e «L'esame in dieci minuti»), pagina finale con la lista
  dell'ultimo giorno, tempo di lettura per sezione e per capitolo, segnalibro e «Riprendi da qui», corpo del testo,
  larghezza della colonna e tema (automatico, chiaro, seppia, scuro) regolabili, «Pensa prima» (le soluzioni restano
  chiuse), data dell'esame con i minuti al giorno che servono.
- **Ripasso senza scrivere:** «Da rivedere» (sezioni segnate da rileggere e carte non sapute) e `#/carte`, un mazzo
  di 157 carte (regole dei Vero/Falso e «da dove parti?» per le multiple), sessioni da 15.
- **Progressi:** sezioni lette, da rileggere, carte, modo, data dell'esame e segnalibro restano nel browser e, quando
  la pagina è aperta da claude.ai, nell'account (`data/users/<id>/libro`), con unione per chiave (vale il valore più
  recente). Il corpo del testo, la colonna e il tema sono preferenze del dispositivo e non si sincronizzano.

```
libro/content/   apertura.md, finale.md, guide-nuove.txt (le quattro guide aggiunte)
libro/js/        1-core (dati, stato, salvataggio), 2-render (sezione, concetti, guide), 3-views (copertina, capitoli, carte, indice), 9-main (percorsi ed eventi)
libro/style.css  page.html   stile (sopra quello di guida/) e struttura
libro/build.py   genera libro/dist/libro.html (riusa allenamento/, guida/, capitoli910/, manuale/ ed esercizi/dist)
```

La build si ferma se: un Vero/Falso reale non sta in una sola regola, il metodo o la chiave di una guida non coincidono
con la ricetta o con il quesito, una guida cita una derivazione che non c'è. I tempi di lettura sono una stima. Dopo una
modifica: `python3 libro/build.py` dalla radice, dopo `esercizi/build.py`.

## L'essenziale

`essenziale/` è il documento più corto e il solo pensato per **ridurre**, non per completare: due blocchi al giorno,
poi basta. Nasce da un'analisi dei 33 fogli: le sette multiple di ogni foglio sono quasi sempre una per capitolo
(2, 3, 5, 7, 8, 9, 10) e dentro ogni capitolo domina un solo tipo. Otto tipi «del nucleo» (superfici, serie di potenze,
potenziale, somiglianza, funzioni a tratti, domini normali, coordinate polari, Hessiana) coprono in media 5,3 delle 7
multiple degli ultimi sei appelli e il 59% di tutte le 231 multiple reali. Cinque multiple giuste fanno 15 punti, il
sedicesimo viene dai Vero/Falso.

- **Oggi.** Dice che cosa fare oggi (al massimo due blocchi di circa 25 minuti e un giro di Vero/Falso), poi «Per oggi
  basta». C'è la «giornata leggera» (un blocco), il piano del giorno prima e il testo del giorno dell'esame. Niente
  serie di giorni consecutivi, niente ore contate, niente percentuale di probabilità.
- **Multiple.** 16 schede (8 del nucleo, 8 «se hai energia»). Ognuna: come riconosci il quesito, i passi, la trappola,
  cosa fare se sei bloccato, e un quesito reale svolto passo per passo, da rivelare un passo alla volta dopo aver
  provato a dirlo a voce. «Mi viene» / «Mi blocco»: le schede segnate «Mi blocco» tornano in «Da rivedere».
- **Vero/Falso.** Giri da sei quesiti reali, scelti tra i 186, uno per concetto; dopo la risposta c'è la regola. Le
  «frecce» sono 12 controesempi da tenere a mente, con quattro quesiti per provarli.
- **Esame.** Come si arriva a 16, un calcolatore del punteggio (vecchia e nuova modalità), quando rispondere e quando
  lasciare in bianco, come usare il foglio in tre passate, la parte scritta della nuova modalità, la sera prima, la
  mattina, e che cosa fare se la stanchezza è molta.
- **Progressi:** blocchi fatti, schede segnate, giri, data dell'esame e giornata leggera restano nel browser e, quando
  la pagina è aperta da claude.ai, nell'account (`data/users/<id>/essenziale`), con unione per chiave.

```
essenziale/content/  metodo.md (come lavoriamo), esame.md (la pagina Esame)
essenziale/js/       1-core (dati, stato, salvataggio), 2-views (Oggi, Multiple, Vero/Falso, Esame), 9-main (percorsi ed eventi)
essenziale/style.css page.html   stile e struttura (indipendenti da guida/)
essenziale/build.py  genera essenziale/dist/essenziale.html (riusa allenamento/, strategia/, manuale/ ed esercizi/dist)
```

La build si ferma se: la guida scelta per un tipo non appartiene a quel tipo, l'opzione «Giusta» non coincide con la
chiave del quesito, una derivazione citata non esiste, un Vero/Falso reale non ha una regola. Il vincolo «due blocchi al
giorno» è una regola prudente, non una soglia scientifica. Dopo una modifica: `python3 essenziale/build.py` dalla
radice, dopo `esercizi/build.py`.

## Il formulario

`formulario/` produce il foglio A4 fronte-retro da portare all'esame: un PDF di due facce, sei colonne, scritto con le
sole cose che servono nei 33 fogli. Il **fronte** è per le sette multiple (cap. 2, 3, 5, 7, 8, 9, 10, nell'ordine in cui
escono): procedure, formule e trappole di ogni tipo. Il **retro** è per i Vero/Falso e per la strategia: punteggio,
le 36 regole dei Vero/Falso con accanto quanti dei 186 quesiti reali le hanno usate, 13 controesempi pronti, come leggere
un Vero/Falso, quale metodo scegliere, i cap. 1, 4 e 6, gli strumenti di Analisi 1 e i Taylor per i limiti.

```
formulario/fronte.txt, retro.txt   contenuto (blocchi `## Titolo`, `@col` per una nuova colonna, `$…$` formule)
formulario/build.py                genera formulario/dist/formulario.html
formulario/render.js               carica la pagina in Chromium con MathJax, misura ogni colonna e scrive formulario/dist/formulario.pdf
formulario/verifica.py             150 controlli SymPy: ogni formula e ogni numero del foglio
```

Per rifarlo, dalla radice: `python3 formulario/build.py && node formulario/render.js`. `render.js` stampa l'altezza di
ogni blocco e segnala se una colonna sborda o se una formula TeX è sbagliata. Il corpo è a 6,55 pt (carattere Carlito):
è piccolo, va provato su una stampa vera. Il foglio è in bianco e nero (titoli su fondo nero, trappole in grigio).
Dopo una modifica al contenuto: `python3 formulario/verifica.py`.

### Versione da ricopiare a mano

`formulario/dist/a-mano.pdf` è la versione per chi **deve scrivere il formulario a mano**. Due facce, due colonne
per faccia, righe da 4,5 mm (scrittura piccola ma leggibile, circa 48 caratteri per riga): contiene solo ciò che non si
ricorda con sicurezza (formule lunghe, tabelle, procedure, controesempi). Il **fronte** è per le sette multiple, nell'ordine
in cui escono; il **retro** per punteggio e strategia, le regole dei Vero/Falso con i controesempi e qualche formula di
contorno. Un cerchietto al posto del pallino segna le righe da saltare per prime se lo spazio finisce; i numeretti grigi
(quante volte la regola è uscita nei Vero/Falso reali) non si ricopiano.

```
formulario/mano-fronte.txt, mano-retro.txt   contenuto (sintassi di build.py, più `~ ` riga facoltativa e `{7}` numeretto grigio)
formulario/build_mano.py                     python3 formulario/build_mano.py  ->  dist/a-mano.html
formulario/render.js                         node formulario/render.js a-mano   ->  dist/a-mano.pdf (misura ogni colonna, anche senza righe facoltative)
```

Capienza misurata: tutte e quattro le colonne occupano il 93-97% dello spazio; togliendo le righe facoltative scende al
74-93%. Se la scrittura è più grande di 4,5 mm a riga, si salta dalle righe con il cerchietto. Le formule nuove o cambiate
sono controllate in `formulario/verifica.py` (167 controlli in tutto).

## L'ultimo giorno

`giorno/` è una sola giornata di lavoro, pensata per chi ha già studiato e vuole passare da «ho studiato» a «so fare lo
scritto». Non insegna da zero: misura, ripara, ripassa e prova. Gli orari sono calcolati da un'ora di inizio scelta
dall'utente (circa 5 ore e 40 di lavoro, due pause e il pranzo) e sono una guida, non un vincolo.

- **Giorno.** La linea del tempo: diagnosi, riparazione delle multiple, Vero/Falso, formulario, prova completa, errori,
  «Sei pronto?». In alto c'è sempre il prossimo passo; ogni passo fatto si segna da solo.
- **Diagnosi.** Sette multiple reali, una per capitolo (2, 3, 5, 7, 8, 9, 10), e dieci Vero/Falso reali di dieci concetti
  diversi, una domanda per schermata, con «Non lo so». Il riepilogo dice quali tipi sono andati male; quei tipi passano in
  cima alle schede e ottengono più minuti.
- **Multiple.** Le 8 schede del nucleo (e, ripiegate, le altre 8). Ogni scheda ha il riconoscimento, i passi, la trappola, un
  quesito svolto passo per passo e **due quesiti reali da fare**, diversi dalla guida e dalla diagnosi, con la soluzione
  che si apre da sola se sbagli. Tutte le 231 multiple reali hanno la soluzione.
- **Vero/Falso.** Cinque giri da sei, le frecce (12 controesempi) e le regole dei 186 Vero/Falso reali.
- **Prova.** Un foglio da 6 Vero/Falso e 7 multiple (una per capitolo) con quesiti non ancora visti, cronometro facoltativo
  da 45 minuti (stima, la durata vera non è stampata sui fogli), punteggio con la vecchia e la nuova modalità, soglia 16,
  correzione domanda per domanda. La prova in corso sopravvive a un ricaricamento.
- **Formulario.** Le due facce di `formulario/dist/a-mano.pdf` come immagini, con le istruzioni per ricopiarlo.
- **Errori e «Sei pronto?».** Gli errori della giornata con la soluzione e «Ho capito»; una lista di 14 cose da saper fare,
  autovalutata, senza voto né percentuali.
- **Progressi:** risposte, schede segnate, giri, prove, errori capiti e lista finale restano nel browser e, quando la pagina
  è aperta da claude.ai, nell'account (`data/users/<id>/giorno`), con unione per chiave.

```
giorno/content/  metodo.md (come funziona la giornata), esame.md (la pagina Esame)
giorno/js/       1-core (dati, stato, salvataggio), 2-views (tutte le schermate), 9-main (percorsi ed eventi)
giorno/style.css page.html   stile e struttura
giorno/build.py  genera giorno/dist/giorno.html (copia di essenziale/build.py, più diagnosi, esercizi e prova)
```

La build richiede `esercizi/dist`, `formulario/dist/a-mano.pdf` e `pdftoppm`; si ferma se una multiple reale non ha
soluzione. Dopo una modifica: `python3 giorno/build.py` dalla radice.

## La teoria in un giorno

`teoria/` è la gemella di `giorno/` per la parte di teoria: una sola giornata che verifica, ripara, ripassa e mette alla
prova gli enunciati. Il motivo è nei fogli: i sei Vero/Falso di ogni appello sono tutti teoria (186 reali su nove capitoli),
e il corso ha 34 domande di teoria ufficiali. Gli orari partono da un'ora scelta dall'utente (circa 5 ore e 20 di lavoro,
due pause e il pranzo) e sono una guida, non un vincolo.

- **Giorno.** La linea del tempo: diagnosi, capitoli (prima e seconda parte), giri di Vero/Falso, domande da rivedere,
  prova di teoria, errori, «Sei pronto?». In alto c'è sempre il prossimo passo.
- **Diagnosi.** Diciotto Vero/Falso reali, due per capitolo (il capitolo 8 non ne ha), concetti diversi, una domanda per
  schermata con «Non lo so». I capitoli con errori passano in cima e ottengono più minuti.
- **Capitoli.** Per ognuno: le domande di teoria del corso con la risposta (enunciati e definizioni copiati parola per
  parola dal manuale `guida/`, più i controesempi e le procedure), i concetti dei Vero/Falso con le regole vere, le
  varianti false e il perché, e quattro Vero/Falso reali da fare. «La so» e «Da rivedere» si salvano.
- **Prova di teoria.** Diciotto Vero/Falso reali non ancora visti, due per capitolo, in tre mini-fogli da sei; cronometro
  facoltativo da 25 minuti (stima). Il punteggio è sui soli Vero/Falso (vecchia e nuova modalità) e dice quante multiple
  giuste servirebbero ancora per arrivare a 16.
- **Progressi:** nel browser e, da claude.ai, nell'account (`data/users/<id>/teoria`), con unione per chiave.

```
teoria/content/  domande.md (34 risposte, con i blocchi del manuale), metodo.md, esame.md
teoria/js/       1-core (dati, stato), 2-views (schermate), 9-main (percorsi ed eventi)
teoria/build.py  genera teoria/dist/teoria.html; si ferma se una domanda non ha risposta o un blocco non si trova
```

La build richiede `esercizi/dist`. Dopo una modifica: `python3 teoria/build.py` dalla radice.

## Il disegno «quaderno» (ultimo giorno e teoria in un giorno)

Le due pagine «in un giorno» condividono un solo disegno, in `quaderno/`, incluso da entrambe le build: `base.css`
(carta a quadretti, penna blu, matita rossa, evidenziatore) e `ui.js` (la giornata in scala, la barra del passo, il
«prossimo»). `giorno/style.css` e `teoria/style.css` contengono solo ciò che è specifico della pagina.

- **La giornata in scala.** Nella pagina Giorno ogni blocco è alto quanto dura, le pause sono blocchi veri (tratteggiati):
  si vede a colpo d'occhio quanto pesa la giornata e che il riposo è nel piano. Fatto = barrato a penna con la
  casella spuntata; adesso = evidenziatore. Il colore ha un solo significato: blu azione o fatto, giallo «qui, ora»,
  rosso da riparare, verde giusto.
- **La barra del passo.** Dentro ogni passo c'è in alto la stessa giornata in piccolo (segmenti proporzionali alla
  durata): dice dove sei e riporta al piano. Quando il passo è fatto, in fondo compare cosa viene dopo, e se è una pausa
  lo dice prima.
- **Risposte come sul foglio.** I Vero/Falso hanno le crocette; la correzione è a matita rossa con la spunta o la croce.
- **Teoria.** Gli enunciati sono riquadri con la barra del titolo; ogni concetto mostra la regola vera e la sua versione
  falsa a fianco (su schermo largo), con il «perché» in nota gialla.
- **Font:** Bricolage Grotesque per titoli e interfaccia, Literata per la lettura. Tema chiaro e scuro (lavagna).

I rimandi «Teoria: …» dentro le spiegazioni arrivano dai dati del portale come bottoni; in queste pagine non c'è un
pannello da aprire e `fx()` li trasforma in note.

## Il ripasso sereno

L'ultimo strumento, da aprire quando si vuole e senza ordine: niente punteggi, cronometri, serie di giorni o percentuali.
Tre sezioni, tre schede (in basso sul telefono, in alto su schermo largo).

- **Argomenti.** 40 schede brevi, una per ogni punto del programma (ogni sezione 1.1–10.5 sta in almeno una): in breve,
  la teoria, in pratica, attenzione, e «Così esce all'esame» con in quante delle 19 prove è uscito e un Vero/Falso reale
  da provare (Vero, Falso, poi la regola). Il tasto «Spiegamene uno» sceglie uno degli argomenti non ancora riletti, con
  più probabilità i più frequenti nei fogli, mai lo stesso due volte di fila. C'è una ricerca per parola.
- **Teoria.** Le 34 domande di teoria del corso con la risposta (gli stessi blocchi del manuale, parola per parola) e,
  in fondo, gli enunciati del manuale che nessuna risposta riporta per intero. Ogni riga si apre, si segna «la so», e
  rimanda agli argomenti collegati. Un filtro mostra solo quelle non ancora segnate.
- **Modello.** Sette multiple reali, una per ognuno dei capitoli 2, 3, 5, 7, 8, 9, 10 (le uniche che compaiono in ogni foglio
  degli ultimi sei appelli). Per ogni capitolo è scelto il tipo di multipla uscito più spesso in quei fogli; nel capitolo
  5 la pagina dice anche l'altro tipo. Ogni multipla si prova toccando un'opzione oppure si apre subito lo svolgimento:
  come lo riconosci, passi con «Cosa fai / Il conto / Perché / Da dove viene», le opzioni una per una, «Da ricordare»
  e gli argomenti dietro.

```
ripasso/content/argomenti.md  le 40 schede (titolo, cap, sec, In breve / La teoria / In pratica / Attenzione)
ripasso/js/                   1-core (dati, stato, salvataggio), 2-views (le tre sezioni), 9-main (percorsi ed eventi)
ripasso/style.css             il disegno
ripasso/build.py              genera ripasso/dist/ripasso.html
```

- **Dati.** La build non inventa: legge il manuale (`guida/`), i concetti e le guide svolte (`allenamento/`, `capitoli910/`,
  `libro/`) e i quesiti reali (`esercizi/dist`). Si ferma se una sezione del programma non ha argomento, se una domanda
  di teoria non ha risposta, se la chiave di una multipla del modello non coincide con quella del foglio, o se una
  guida cita una derivazione che non esiste. Gli esempi numerici delle schede sono stati ricalcolati con SymPy.
- **Disegno.** Volutamente opposto al «quaderno»: un solo tema chiaro (azzurro-grigio molto pallido, bianco per ciò che si
  tocca, blu come unico colore che invita, un colore morbido per capitolo), Lexend per i titoli e Source Sans 3 per la
  lettura. Nessun nero pieno, nessuna ombra dura, un solo tema per scelta (non segue il tema scuro del sistema).
- **Progressi.** Argomenti riletti, domande segnate «la so» e multiple provate stanno nel browser e, da claude.ai,
  nell'account (`data/users/<id>/ripasso`), uniti per chiave con vittoria del segno più recente. Le risposte ai
  Vero/Falso delle schede non si salvano: sono solo da leggere.

Dopo una modifica: `python3 ripasso/build.py` dalla radice (richiede `esercizi/dist`).

## Metodo di somiglianza

Una pagina sola, senza script: la forma generale della soluzione particolare per `y'' + a y' + b y = g(t)` e i sette
modelli (costante, polinomio, esponenziale, polinomio per esponenziale, seno e coseno, esponenziale per seno e coseno,
somma di termini), ciascuno con la forma senza risonanza e con risonanza. Le formule sono disegnate in anticipo da
`tools/math.js` e scritte dentro la pagina. Fondo chiaro, un solo tema.
Dopo una modifica: `python3 somiglianza/build.py` dalla radice (richiede `esercizi/dist`).

## Verso il 13 gennaio

Un portale che cresce un giorno alla volta, per i 27 giorni dal 17 dicembre 2026 allo scritto del 13 gennaio 2027
(21 di lezione, 6 di ripasso). I 21 giorni di lezione sono il primo giro del programma **nell'ordine del manuale**:
giorno 1 dalla sezione 1.1, poi in fila fino alla 10.5 (le 52 sezioni, una volta sola). Ogni giorno ha due cose: una **simulazione** di 13 quesiti reali con la forma e il punteggio
del compito (6 Vero/Falso a +1/−1/0, 7 multiple a quattro opzioni a +3/−1/0, massimo 27, soglia 16) e una **lezione**
di teoria su un solo argomento, a passi. In più la lettura del compito del 16 dicembre 2026 (13 su 27: 8 giuste, 3
sbagliate, 2 in bianco) con la risposta giusta, lo svolgimento e il giorno del piano che recupera ogni errore.

```
corso/content/piano.txt       i 27 giorni: n | t/r | titolo | sezioni | nota (i giorni t, in fila, sono le 52 sezioni)
corso/content/analisi-1612.md le 13 domande del 16 dicembre (@q N, campi, ---, spiegazione)
corso/content/gNN/sim.txt     titolo, forma, vf (6 id), mc (7 id): tutti quesiti reali del banco
corso/content/gNN/teoria.md   testata (titolo, sezioni, minuti, dopo, parte) e passi «## …»
corso/js/                     1-core (dati, stato, salvataggio, punteggio), 2-views (piano, giorno, compito),
                              3-sim (replica del compito), 4-teoria (lezione a passi), 9-main (percorsi)
corso/style.css, page.html    il disegno e la struttura
corso/build.py                genera corso/dist/corso.html (e index.html con il viewport, per le prove)
```

- **Bozze.** `corso/content/bozze/` non entra nella build: ci sta la lezione sugli integrali doppi in polari, scritta per
  il primo schema del piano, da riprendere al giorno 11 (sezioni 5.1–5.3).
- **Come si aggiunge un giorno.** Si crea `corso/content/gNN/` con `sim.txt` e `teoria.md` e si rilancia
  `python3 corso/build.py` dalla radice (richiede `esercizi/dist`). I giorni senza cartella restano nel calendario come
  «in arrivo» e non si aprono: la pagina non finge che esistano.
- **Riquadri nella lezione.** Oltre ai blocchi del manuale (`:::def :::thm :::ex :::exam`): `:::perche`, `:::attenzione`,
  `:::ricorda`, `:::controllo`, `:::esame`, `:::figura NOME`, `:::quesito ID` (un quesito reale con lo svolgimento a
  richiesta) e la coppia `:::prova` / `:::risposta`. Nelle tabelle non si scrive `|` dentro una formula: si usa `\lvert x\rvert`.
- **Controlli della build.** Si ferma se i giorni di lezione, messi in fila, non sono le 52 sezioni del manuale una volta
  sola e nell'ordine del programma (e se non sono 21 di lezione seguiti da 6 di ripasso), se una sezione del piano non esiste nel manuale, se un quesito non è reale o non ha le
  note «Perché», se una simulazione non ha 6 Vero/Falso e 7 multiple diverse a quattro opzioni, se la lezione ha meno di 6
  o più di 12 passi, o se il punteggio del 16 dicembre non torna (13/27, 18 con la 11 giusta e la 3 in bianco). Verifica
  anche che nei 33 fogli le multiple sui tripli (5.4, 5.5) siano 0 e che gli ultimi 6 appelli abbiano avuto le multiple
  dei capitoli 2, 3, 5, 7, 8, 9, 10: il compito del 16 dicembre ha rotto questo schema.
- **Simulazione.** Una domanda per pagina, griglia di navigazione, «Contrassegna», «Cancella la mia scelta», riepilogo e
  consegna con conferma nella pagina. Il cronometro è facoltativo ed è di **due ore**, il tempo reale dello scritto come
  l'ha indicato lo studente (non risulta dai fogli); nel risultato compare il tempo usato. Si può uscire e riprendere. La correzione mette prima gli errori e le domande in bianco, con lo svolgimento
  passo per passo. «Rifai da capo» azzera le risposte ma conserva il risultato della prima consegna.
- **Disegno.** Un calendario da parete su carta fredda, un solo tema chiaro, verde-petrolio come unico colore che invita,
  evidenziatore giallo per «oggi» e «da ricordare». Schibsted Grotesk e Source Serif 4. Nessuna serie di giorni, nessuna
  percentuale di probabilità: il piano dice di fare la metà se si è stanchi.
- **Progressi.** Risposte, domande contrassegnate, passo della lezione e giorni fatti stanno nel browser e, da claude.ai,
  nell'account (`data/users/<id>/corso`), uniti per voce con vittoria dell'orario più recente.
