---
n: 3
title: Massimi e minimi
short: Massimi e minimi
map: Massimi e minimi
lead: Dove cercare gli estremi di una funzione di due variabili, come classificarli con l'Hessiana, che cosa fare quando il test non decide e come si trovano massimo e minimo assoluti su un insieme chiuso e limitato.
weight: 1.7
family: diff
---

## 3.1 Definizioni, Fermat e punti critici

Le definizioni sono quelle di Analisi 1, con le palle al posto degli intervalli. Sia $f:A\subseteq\mathbb R^n\to\mathbb R$ e $x_0\in A$. Il punto $x_0$ è di **massimo assoluto** se $f(x)\le f(x_0)$ per ogni $x\in A$, di **minimo assoluto** se $f(x)\ge f(x_0)$ per ogni $x\in A$. È di **massimo locale** (o relativo) se la disuguaglianza $f(x)\le f(x_0)$ vale almeno per i punti di $A$ in una palla $B_r(x_0)$, e allo stesso modo si definisce il minimo locale. L'estremo è **stretto** se la disuguaglianza è stretta per $x\neq x_0$. Un estremo assoluto è anche locale; il contrario è falso, e confondere le due cose è uno degli errori più comuni nelle risposte multiple.

Il primo strumento per trovare gli estremi è la versione in più variabili del teorema di Fermat.

:::thm Teorema di Fermat [teoria]
Se $x_0$ è un punto interno di $A$, è di massimo o di minimo locale per $f$, e $f$ è derivabile in $x_0$, allora $\nabla f(x_0)=0$.
:::

La dimostrazione si riduce ad Analisi 1. Per ogni coordinata $i$, la funzione di una variabile $t\mapsto f(x_0+te_i)$ ha un estremo locale in $t=0$, che è un punto interno del suo dominio; la sua derivata in $0$ è proprio $f_{x_i}(x_0)$, e per il Fermat di una variabile deve essere nulla.

I punti in cui il gradiente si annulla si chiamano **punti critici**, o stazionari. Il teorema dà una condizione **necessaria** per gli estremi interni, non sufficiente: $f=x^2-y^2$ ha gradiente nullo nell'origine, ma lungo l'asse $x$ l'origine è un minimo e lungo l'asse $y$ è un massimo, quindi non è né l'uno né l'altro. Un punto critico che non è un estremo si chiama **sella**.

Fermat dice anche dove si nascondono gli estremi che non sono punti critici. Le sue ipotesi sono due, il punto interno e la derivabilità, e ciascuna esclude una famiglia di candidati che va aggiunta a mano. I punti interni in cui $f$ non è derivabile, come gli zeri dell'argomento di un valore assoluto: $|x|+y^2$ ha minimo assoluto nell'origine, dove $f_x$ non esiste e quindi il gradiente non si annulla. E i punti della frontiera del dominio, se gli appartengono: lì il gradiente non ha alcun obbligo di annullarsi, e infatti sul bordo di un disco una funzione lineare ha massimo e minimo senza avere punti critici. Ogni ricerca di estremi parte dunque da tre liste: punti critici interni, punti interni di non derivabilità, punti di frontiera.

## 3.2 Forme quadratiche e matrici 2×2

Per capire che cosa succede in un punto critico si usa la formula di Taylor di 2.7. Se $\nabla f(x_0)=0$, il termine lineare sparisce e resta

$$f(x_0+h)-f(x_0)=\tfrac12\,h^{T}H_f(x_0)\,h+o(\|h\|^2).$$

Vicino al punto, quindi, il segno di $f-f(x_0)$ è (di solito) il segno di un polinomio omogeneo di secondo grado in $h=(h,k)$. Bisogna saper leggere il segno di questi polinomi, che si chiamano forme quadratiche.

A una matrice simmetrica $H=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ si associa la forma $q(h,k)=ah^2+2bhk+ck^2$. La forma è **definita positiva** se $q(h,k)>0$ per ogni $(h,k)\neq(0,0)$: il suo grafico è una coppa rivolta verso l'alto. È **definita negativa** se $q<0$ fuori dall'origine: una coppa rivolta verso il basso. È **indefinita** se prende sia valori positivi sia valori negativi: una sella. È **semidefinita** positiva o negativa se $q\ge0$ oppure $q\le0$ ma si annulla anche lungo una retta per l'origine: il grafico è una grondaia, come $h^2$, che è nulla su tutto l'asse $k$.

Per una matrice 2×2 la classificazione si fa con il determinante e il primo elemento. Completando il quadrato, per $a\neq0$,

$$q(h,k)=a\Big(h+\frac bak\Big)^2+\frac{ac-b^2}{a}\,k^2,$$

e si vede tutto: se $\det H=ac-b^2>0$ i due coefficienti hanno lo stesso segno di $a$, e la forma è definita positiva se $a>0$, definita negativa se $a<0$; se $\det H<0$ i due coefficienti hanno segni opposti e la forma è indefinita, qualunque sia il segno di $a$; se $\det H=0$ resta un solo quadrato e la forma è semidefinita, positiva o negativa secondo il segno di $a+c$ (la traccia). In termini di autovalori, che è la stessa cosa detta in un'altra lingua: definita positiva se entrambi sono positivi, negativa se entrambi sono negativi, indefinita se hanno segni opposti, semidefinita se uno è nullo.

Due avvertenze che valgono punti. Il segno di $a$ conta solo quando il determinante è positivo: con determinante negativo la forma è indefinita anche se $a$ e $c$ sono entrambi positivi, come $h^2+4hk+k^2$, che vale $-2$ in $(1,-1)$. E il determinante contiene $b^2$, quindi se in una domanda con parametro la condizione riguarda $b$, riguarda in realtà $|b|$.

## 3.3 Il test dell'Hessiana

Mettendo insieme Taylor e la classificazione delle forme quadratiche si ottiene il criterio che userai in quasi tutti gli esercizi.

:::thm Condizione sufficiente del secondo ordine [teoria]
Sia $f\in C^2(A)$ con $A$ aperto, e sia $x_0\in A$ un punto critico. Se $H_f(x_0)$ è definita positiva ($\det H>0$ e $f_{xx}>0$), $x_0$ è un punto di minimo locale stretto; se è definita negativa ($\det H>0$ e $f_{xx}<0$), è un punto di massimo locale stretto; se è indefinita ($\det H<0$), è un punto di sella. Se $\det H_f(x_0)=0$ il test non permette di concludere.
:::

L'idea della dimostrazione è che, se la forma è definita, il termine quadratico domina il resto $o(\|h\|^2)$ vicino al punto e ne impone il segno. Quando il determinante è nullo il termine quadratico si annulla lungo una retta, e lungo quella retta decide il resto, che il test non vede. Vale anche una condizione necessaria, utile nei Vero/Falso: in un punto di minimo locale di una funzione $C^2$ l'Hessiana è semidefinita positiva, in un massimo semidefinita negativa.

:::fig sella
Vicino a un minimo le curve di livello sono curve chiuse attorno al punto (qui cerchi). Vicino a una sella sono iperboli: in blu dove $f-f(x_0)>0$, in rosso dove è negativa.
:::

Il procedimento completo è sempre lo stesso. Si calcola il gradiente e si risolve il sistema $\nabla f=0$, di solito ricavando una variabile da un'equazione e sostituendola nell'altra; qui si perdono soluzioni con facilità, quindi conviene fattorizzare invece di dividere (dividere per $x$ fa sparire la soluzione $x=0$). Poi si scrive l'Hessiana in forma generale, la si valuta in ogni punto critico e si applica il test. Se la domanda chiede estremi assoluti, alla fine si guarda anche il comportamento all'infinito o sul bordo: un minimo locale non è automaticamente assoluto.

:::ex $f(x,y)=x^3+y^3-3xy$
Il gradiente è $(3x^2-3y,\ 3y^2-3x)$. Dalla prima equazione $y=x^2$; sostituendo nella seconda si ottiene $x^4=x$, cioè $x(x^3-1)=0$, con soluzioni $x=0$ e $x=1$. I punti critici sono $(0,0)$ e $(1,1)$. L'Hessiana è $\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$, con determinante $36xy-9$. Nell'origine il determinante vale $-9$: sella. In $(1,1)$ vale $27>0$ con $f_{xx}=6>0$: minimo locale, con $f(1,1)=-1$. Non è un minimo assoluto, perché $f(x,0)=x^3\to-\infty$ per $x\to-\infty$.
:::

Quando il punto critico è l'origine c'è una scorciatoia: l'Hessiana si legge dai termini di secondo grado della funzione, senza derivare. Se $f$ contiene $ax^2+2bxy+cy^2$ più termini di grado superiore, allora $H(0,0)=\begin{pmatrix}2a&2b\\2b&2c\end{pmatrix}$, e il segno della forma è quello di $ax^2+2bxy+cy^2$.

## 3.4 Casi dubbi e valori assoluti

Quando il determinante dell'Hessiana è nullo il secondo ordine non basta, e bisogna guardare la funzione direttamente. Si studia il segno di $\Delta(x)=f(x)-f(x_0)$ per $x$ vicino a $x_0$. Se $\Delta\ge0$ in tutta una palla attorno al punto, il punto è di minimo; se $\Delta\le0$, di massimo; se si trovano due curve passanti per il punto su cui $\Delta$ ha segni opposti, è una sella. Per dimostrare il segno costante si usano quadrati, potenze pari e fattorizzazioni; per dimostrare la sella si provano gli assi, le rette e le curve su cui si annulla un fattore.

I tre esempi da avere in mente hanno tutti determinante nullo nell'origine. In $x^4+y^4$ la differenza $\Delta$ è sempre positiva fuori dall'origine: minimo stretto. In $x^2-y^4$ è positiva sull'asse $x$ e negativa sull'asse $y$: sella. In $x^2+y^3$, sull'asse $y$, vale $y^3$, che cambia segno: sella, anche se lungo l'asse $x$ sembra un minimo.

Anche qui le rette possono ingannare, esattamente come nei limiti. La funzione $f=x^2-3xy^2+2y^4$ ha un minimo nell'origine lungo ogni retta: sulle rette $y=mx$ il termine dominante è $x^2>0$, e sull'asse $y$ vale $2y^4>0$. Eppure si fattorizza come $(x-y^2)(x-2y^2)$, ed è negativa nella regione tra le due parabole $x=y^2$ e $x=2y^2$: sulla parabola $x=\frac32y^2$ vale $-\frac14y^4$. L'origine è una sella.

Le funzioni con valori assoluti si trattano dividendo il piano in regioni. Dove l'argomento di ogni modulo ha segno costante, si tolgono i moduli e si cercano i punti critici come al solito. Sulle curve in cui un modulo si annulla le derivate possono non esistere, e lì vanno controllati i punti con la definizione e con lo studio del segno: possono esserci estremi che il gradiente non vede, come il minimo di $|x|+y^2$ nell'origine.

## 3.5 Massimi e minimi assoluti su un compatto

Quando il dominio $K$ è chiuso e limitato e $f$ è continua, il teorema di Weierstrass (sezione 1.7) garantisce che massimo e minimo assoluti esistono. Per trovarli non serve classificare nulla: si raccolgono tutti i punti che potrebbero essere estremi e si confrontano i valori di $f$. L'Hessiana non entra in gioco, perché un punto critico interno può essere il minimo assoluto oppure no, e lo dice solo il confronto.

I candidati sono di tre tipi, le tre liste di 3.1. All'interno ci sono i punti critici che stanno davvero dentro $K$ (quelli fuori si scartano) e gli eventuali punti di non derivabilità. Sulla frontiera la si divide in pezzi semplici e si parametrizza ciascuno: un segmento orizzontale diventa $y=y_0$ con $x\in[a,b]$, una circonferenza diventa $x=R\cos t$, $y=R\sin t$ con $t\in[0,2\pi]$. Su ogni pezzo $f$ diventa una funzione di una variabile su un intervallo chiuso, di cui si cercano i punti a derivata nulla con Analisi 1. Infine si aggiungono gli estremi degli intervalli, cioè i vertici della frontiera. Si calcola $f$ in tutti i candidati: il valore più grande è il massimo assoluto, il più piccolo il minimo.

:::ex $f=x^2+y^2-2x$ sul disco $x^2+y^2\le4$
All'interno $\nabla f=(2x-2,\,2y)$ si annulla in $(1,0)$, che sta nel disco, con $f(1,0)=-1$. Sulla frontiera, con $x=2\cos t$, $y=2\sin t$, si ha $x^2+y^2=4$ e quindi $f=4-4\cos t$, che va da 0 (per $t=0$, nel punto $(2,0)$) a 8 (per $t=\pi$, nel punto $(-2,0)$). Confrontando i valori $-1$, $0$, $8$: il minimo assoluto è $-1$ in $(1,0)$, il massimo assoluto è $8$ in $(-2,0)$.
:::

Sui triangoli e sui rettangoli il lavoro è più lungo ma identico: ogni lato è un segmento, su cui una delle variabili è fissa o legata linearmente all'altra, e i vertici vanno sempre aggiunti alla lista. Gli errori tipici sono dimenticare un lato o un vertice, tenere un punto critico che sta fuori da $K$, e dare per scontato che il minimo sia nel punto critico interno.

:::exam
Quasi due quesiti per prova. I più frequenti: i punti critici di una funzione con esponenziali, logaritmi o polinomi di terzo grado e la loro natura (il tipo più chiesto del capitolo, in 12 appelli su 19), la natura dell'origine al variare di un parametro (leggi l'Hessiana dai termini di secondo grado, e ricorda che con determinante nullo decide lo studio del segno), e il valore del massimo o del minimo assoluto su un triangolo, un rettangolo o un disco. Le funzioni con un valore assoluto o una radice, dove il gradiente non esiste, vanno studiate direttamente: un minimo può stare in una punta. Nei Vero/Falso compaiono le condizioni su determinante e traccia e la differenza tra condizione necessaria e sufficiente.
:::
