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
