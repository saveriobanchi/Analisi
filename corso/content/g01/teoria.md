titolo: Lo spazio $\mathbb R^n$: norma, distanza e insiemi
sezioni: 1.1 1.2
minuti: 20
dopo: Sai misurare una distanza, usare Cauchy–Schwarz e le stime di base, e dire se un insieme descritto da disuguaglianze è aperto, chiuso, limitato o compatto.
parte: Dall'inizio del programma, e ti basta Pitagora. Le stime di oggi tornano nei limiti del giorno 3, come la domanda 1 del 16 dicembre.

## Perché si comincia da qui
In Analisi 1 un punto stava su una retta e la distanza tra due numeri era $\lvert x-y\rvert$. Adesso un punto ha più coordinate, $(x,y)$ nel piano e $(x,y,z)$ nello spazio, e tutto il corso riparte da una domanda: come si misura la distanza?

Queste due sezioni non hanno quesiti d'esame loro: sono lo strumento che sta sotto quasi tutto il resto. Le stime di oggi servono ai limiti del giorno 3. I versori servono alle derivate direzionali del giorno 4. Gli insiemi compatti servono al teorema di Weierstrass e ai massimi assoluti del giorno 8.

Alla fine di oggi avrai tre cose.
- Una formula per la distanza e una per la lunghezza di un vettore.
- Una disuguaglianza famosa (Cauchy–Schwarz) e cinque stime pratiche.
- Un modo per classificare un insieme in pochi secondi.

## Prodotto scalare, norma e distanza
Per $x=(x_1,\dots,x_n)$ e $y=(y_1,\dots,y_n)$ si definiscono
$$x\cdot y=x_1y_1+\dots+x_ny_n,\qquad \|x\|=\sqrt{x\cdot x}=\sqrt{x_1^2+\dots+x_n^2},\qquad d(x,y)=\|x-y\|.$$
La norma è la lunghezza del vettore: è il teorema di Pitagora. La distanza tra due punti è la norma della loro differenza. Nel piano la distanza dall'origine compare così spesso che ha un nome, $r=\sqrt{x^2+y^2}$.

Un vettore di norma 1 si chiama **versore**. Da ogni $v\neq0$ se ne ottiene uno dividendo per la lunghezza: $v/\|v\|$.

Esempio, con $v=(3,4)$ e i punti $P=(1,2)$, $Q=(4,6)$.
+ **Norma.** $\|v\|=\sqrt{3^2+4^2}=\sqrt{25}=5$.
+ **Versore.** $v/\|v\|=\left(\tfrac35,\tfrac45\right)$. Controllo: $\tfrac9{25}+\tfrac{16}{25}=1$.
+ **Distanza.** $d(P,Q)=\|Q-P\|=\|(3,4)\|=5$.
= Il segmento da $P$ a $Q$ è lungo 5, e il suo versore è $\left(\tfrac35,\tfrac45\right)$.
:::perche
Dividere per la lunghezza toglie la lunghezza e lascia solo la direzione. Per questo le derivate direzionali (giorno 4) si fanno sempre lungo un versore: così il risultato misura la variazione per unità di spazio.
:::
:::ricorda
Una norma si comporta come una lunghezza. È positiva e si annulla solo nel vettore nullo. Inoltre $\|\lambda x\|=\lvert\lambda\rvert\,\|x\|$ e vale la disuguaglianza triangolare $\|x+y\|\le\|x\|+\|y\|$.
:::

## Cauchy–Schwarz e la disuguaglianza triangolare
:::thm Disuguaglianza di Cauchy–Schwarz [teoria]
Per ogni $x,y\in\mathbb R^n$ vale $\lvert x\cdot y\rvert\le\|x\|\,\|y\|$. L'uguaglianza vale se e solo se $x$ e $y$ sono paralleli.
:::
È la disuguaglianza più usata del corso, e la sua dimostrazione si chiede come domanda di teoria. Se $y=0$ la tesi è ovvia. Per $y\neq0$:
+ Per ogni numero reale $t$ la norma al quadrato di $x+ty$ non è negativa: $0\le\|x+ty\|^2=\|x\|^2+2t\,(x\cdot y)+t^2\|y\|^2$.
+ A destra c'è un polinomio di secondo grado in $t$ che non scende mai sotto zero. Il suo discriminante è quindi minore o uguale a zero: $(x\cdot y)^2-\|x\|^2\|y\|^2\le0$.
= Questa è la tesi.
:::perche
Un polinomio di secondo grado che non diventa mai negativo non può avere due radici distinte, e questo vuol dire discriminante $\le0$. Geometricamente la disuguaglianza dice che $x\cdot y=\|x\|\,\|y\|\cos\alpha$, dove $\alpha$ è l'angolo tra i vettori, e un coseno non supera 1 in valore assoluto.
:::
Due controlli numerici.
+ Con $x=(1,2,2)$ e $y=(2,1,2)$ si ha $x\cdot y=8$ e $\|x\|=\|y\|=3$, quindi $8\le9$. Il coseno dell'angolo è $\tfrac89$.
+ Con $x=(1,2)$ e $y=(2,4)$, paralleli, si ha $x\cdot y=10$ e $\|x\|\,\|y\|=\sqrt5\cdot\sqrt{20}=10$: vale l'uguaglianza.
= La disuguaglianza è stretta quando i vettori non sono paralleli.

La **disuguaglianza triangolare** segue subito: $\|x+y\|^2=\|x\|^2+2\,x\cdot y+\|y\|^2\le\left(\|x\|+\|y\|\right)^2$. Esempio: $x=(3,0)$ e $y=(0,4)$ danno $\|x+y\|=5\le3+4=7$.

## Le stime che servono nei limiti
Quando $(x,y)\to(0,0)$ la quantità che tende a zero in modo onesto è $r$. Per questo, nei limiti, si maggiora tutto con potenze di $r$. Le stime da sapere sono poche.
| Stima | Perché vale |
| $\lvert x\rvert\le r$ e $\lvert y\rvert\le r$ | $x^2\le x^2+y^2$ |
| $\lvert x^ay^b\rvert\le r^{a+b}$ | si applica la prima a ogni fattore |
| $\lvert xy\rvert\le\dfrac{r^2}{2}$ | da $(\lvert x\rvert-\lvert y\rvert)^2\ge0$ |
| $0\le\dfrac{x^2}{x^2+y^2}\le1$ | il numeratore è un pezzo del denominatore |
| $r\le\lvert x\rvert+\lvert y\rvert\le\sqrt2\,r$ | la somma dei cateti non è l'ipotenusa |

Un monomio di grado $k$ è al più $r^k$. Una frazione come $\dfrac{x^2}{x^2+y^2}$ è compresa tra 0 e 1, e quando la incontri puoi toglierla maggiorandola con 1.

Esempio: $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^2+y^2}$.
+ **Grado.** Il numeratore ha grado 3 e il denominatore grado 2: c'è un grado in più, ed è il segnale che il limite può essere 0.
+ **Si isola la frazione limitata.** $\left\lvert\dfrac{x^2y}{x^2+y^2}\right\rvert=\dfrac{x^2}{x^2+y^2}\,\lvert y\rvert\le1\cdot\lvert y\rvert$.
+ **Si maggiora con $r$.** $\lvert y\rvert\le r\to0$.
= Per il teorema del confronto il limite è 0.
:::attenzione
$\sqrt{x^2+y^2}$ non è $\lvert x\rvert+\lvert y\rvert$: vale solo $r\le\lvert x\rvert+\lvert y\rvert\le\sqrt2\,r$. Inoltre le stime si fanno sui valori assoluti: $xy\le r^2/2$ da solo non dice niente su quanto $xy$ può essere negativo. Serve $\lvert xy\rvert\le r^2/2$.
:::
:::controllo
Se numeratore e denominatore hanno lo stesso grado, come in $\dfrac{xy}{x^2+y^2}$, nessuna stima porta a zero. Lungo $y=0$ la funzione vale 0, lungo $y=x$ vale $\tfrac12$: il limite non esiste. Lo vedrai al giorno 3.
:::

## Palle e posizione di un punto
Per parlare di punti vicini a $x_0$ si usa la **palla** aperta di centro $x_0$ e raggio $r>0$:
$$B_r(x_0)=\{x\in\mathbb R^n:\ \|x-x_0\|<r\}.$$
Nel piano è un disco senza la circonferenza, nello spazio una sfera piena senza la superficie. Guardando che cosa contengono le palle piccole attorno a un punto si capisce dove si trova rispetto a un insieme $E$.
:::figura topologia
Un punto interno ha una palla tutta dentro $E$. Per un punto di frontiera ogni palla esce da $E$, per quanto piccola. Un punto esterno ha una palla che non tocca $E$.
:::
:::def Interno, esterno, di frontiera, di accumulazione [teoria]
Un punto $x_0$ è **interno** a $E$ se qualche palla $B_r(x_0)$ è tutta contenuta in $E$. È **esterno** se qualche palla non contiene punti di $E$. È **di frontiera** se ogni palla contiene sia punti di $E$ sia punti del complementare: la frontiera si indica con $\partial E$. È **di accumulazione** se ogni palla attorno a $x_0$ contiene punti di $E$ diversi da $x_0$. Un punto di $E$ che non è di accumulazione si dice **isolato**.
:::

## Aperti, chiusi, limitati, compatti
Con questi punti si classificano gli insiemi.
- **Aperto.** Ogni suo punto è interno: non contiene nessun punto della propria frontiera.
- **Chiuso.** Il complementare è aperto, cioè contiene tutta la propria frontiera.
- **Limitato.** Sta dentro una palla abbastanza grande, $E\subseteq B_R(0)$.
- **Compatto.** È chiuso e limitato. È l'ipotesi del teorema di Weierstrass.

«Aperto» e «chiuso» non sono l'uno il contrario dell'altro. Un insieme può non essere né aperto né chiuso, se contiene solo una parte della frontiera. $\mathbb R^n$ e l'insieme vuoto sono invece entrambi, perché non hanno frontiera. Un insieme finito di punti è chiuso.

All'esame gli insiemi sono dati da disuguaglianze, e la ricetta è questa.
1. **Il bordo.** Disegna il bordo sostituendo ogni disuguaglianza con un'uguaglianza.
2. **Il verso.** Se le funzioni sono continue, un insieme definito solo da disuguaglianze strette ($<$, $>$, $\neq$) è aperto. Uno definito solo da disuguaglianze larghe o da uguaglianze ($\le$, $\ge$, $=$) è chiuso. Se ci sono entrambe, di solito non è né aperto né chiuso: contiene un pezzo di bordo e non l'altro.
3. **La limitatezza.** Cerca un cerchio che contenga tutto l'insieme. Una retta, un semipiano o un ramo di iperbole lo rendono illimitato.

Sette insiemi da riconoscere.
| Insieme | Che cos'è | Frontiera |
| $x^2+y^2<1$ | aperto, limitato, non compatto | la circonferenza di raggio 1 |
| $x^2+y^2\le1$ | chiuso, limitato, compatto | la circonferenza di raggio 1 |
| $1\le x^2+y^2<4$ | né aperto né chiuso, limitato | le due circonferenze |
| $y>0$ | aperto, illimitato | la retta $y=0$ |
| $x\ge0,\ y\ge0,\ x+y\le1$ | chiuso, limitato, compatto (un triangolo) | i tre lati |
| $xy\ge1$ | chiuso, illimitato | i due rami dell'iperbole $xy=1$ |
| $0<x^2+y^2\le1$ | né aperto né chiuso, limitato | la circonferenza e l'origine |
:::perche
L'ultimo insieme non è chiuso perché l'origine è di frontiera ma non gli appartiene. Non è aperto perché i punti della circonferenza gli appartengono e hanno palle che escono dall'insieme. Una frontiera può mancare in un punto solo e basta per non essere chiusi.
:::

## Come si presenta all'esame
Queste due sezioni non sono mai uscite da sole nei 33 fogli reali. Compaiono come strumento. Le stime stanno dentro i limiti del capitolo 1, che vedrai al giorno 3. La compattezza sta nelle ipotesi di Weierstrass, che esce nei Vero/Falso, anche in forma contronominale (24 gennaio 2024). Ecco un Vero/Falso reale del 17 dicembre 2025: bisogna riconoscere che un insieme chiuso contenuto in una palla è compatto.
:::quesito p251217a04
:::

## Le trappole
1. **Chiuso non vuol dire non aperto.** Esistono insiemi che non sono né aperti né chiusi, e due che sono entrambi, $\mathbb R^n$ e l'insieme vuoto.
2. **Il bordo va guardato un lato alla volta.** In $1\le x^2+y^2<4$ una circonferenza è dentro e l'altra è fuori.
3. **Limitato non basta.** Per Weierstrass servono insieme chiuso e limitato. La funzione $f(x)=x$ su $(0,1)$ è continua su un limitato ma non ha massimo. Su $[0,\infty)$, che è chiuso ma illimitato, non ha massimo nemmeno.
4. **La radice non si spezza.** $\sqrt{x^2+y^2}\neq\lvert x\rvert+\lvert y\rvert$, e una stima si scrive sempre con i valori assoluti.

## Prova tu
Due esercizi brevi, senza punteggio. Prova a rispondere prima di aprire la risposta.
:::prova
**Prima prova.** Classifica $E=\{(x,y):\ \lvert x\rvert<1,\ \lvert y\rvert\le1\}$ e scrivi la sua frontiera.
:::
:::risposta
$E$ è un rettangolo. I punti con $y=\pm1$ appartengono a $E$, ma ogni palla attorno a loro esce da $E$: quindi non è aperto. I punti con $x=\pm1$ non appartengono a $E$, ma ogni palla attorno a loro contiene punti di $E$: quindi il complementare non è aperto e $E$ non è chiuso. È contenuto nella palla di raggio 2, perché ogni suo punto ha norma al più $\sqrt2$.

Risultato: né aperto né chiuso, limitato, non compatto. La frontiera è il perimetro del quadrato di vertici $(\pm1,\pm1)$.
:::
:::prova
**Seconda prova.** Calcola $\displaystyle\lim_{(x,y)\to(0,0)}\frac{xy}{\sqrt{x^2+y^2}}$.
:::
:::risposta
Il numeratore ha grado 2 e il denominatore grado 1: c'è un grado in più. Si usa $\lvert xy\rvert\le\frac{r^2}{2}$ e si divide per $r$:
$$\left\lvert\frac{xy}{\sqrt{x^2+y^2}}\right\rvert\le\frac{r^2/2}{r}=\frac r2\to0.$$

Risultato: il limite vale 0.
:::

## In cinque righe
1. Norma = Pitagora. Distanza = norma della differenza. Versore = $v/\|v\|$.
2. $\lvert x\cdot y\rvert\le\|x\|\,\|y\|$, con uguaglianza solo per vettori paralleli. Vale anche $\|x+y\|\le\|x\|+\|y\|$.
3. Nei limiti si usano $\lvert x\rvert\le r$, $\lvert xy\rvert\le r^2/2$ e $x^2/(x^2+y^2)\le1$, sempre con i valori assoluti.
4. Aperto: tutti i punti sono interni. Chiuso: contiene la frontiera. Compatto: chiuso e limitato.
5. Dalle disuguaglianze: solo strette, aperto. Solo larghe, chiuso. Miste, di solito né l'uno né l'altro. Limitato se sta in un cerchio.
