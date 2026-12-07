---
n: 10
title: Serie numeriche e serie di potenze
short: Serie
map: Serie numeriche e di potenze
lead: Che cosa vuol dire sommare infiniti numeri, quali criteri decidono la convergenza e come si sceglie quello giusto, e come le serie di potenze rappresentano le funzioni.
weight: 1.5
family: ser
---

## 10.1 Serie numeriche e condizione necessaria

Sommare infiniti numeri non ha un significato immediato: nessuno può fare infinite addizioni. Il significato che si dà è quello di un limite. Si sommano i primi termini, poi uno in più, poi un altro, e si guarda dove va il risultato.

:::def Serie, somme parziali, carattere [teoria]
Data una successione $(a_n)$, la **serie** $\sum_{n=0}^{\infty}a_n$ è la successione delle **somme parziali** $S_N=a_0+a_1+\dots+a_N$. La serie **converge** se $S_N$ ha limite finito $S$, che si chiama la sua **somma**; **diverge** se $S_N\to+\infty$ o $-\infty$; è **indeterminata** se $S_N$ non ha limite. Quale dei tre casi si verifica è il **carattere** della serie.
:::

Il carattere non cambia se si modificano, si aggiungono o si tolgono un numero finito di termini: cambia la somma, ma non il fatto che ci sia. Per questo i criteri che seguono chiedono le loro ipotesi solo «da un certo $n$ in poi».

C'è un controllo da fare sempre per primo, perché costa pochissimo. Se la serie converge, allora $a_N=S_N-S_{N-1}\to S-S=0$: i termini devono tendere a zero.

:::thm Condizione necessaria [teoria]
Se $\sum a_n$ converge, allora $a_n\to0$. Quindi, se $a_n$ non tende a 0, la serie non converge.
:::

La condizione è necessaria ma non sufficiente, e l'esempio da avere in mente è la serie armonica $\sum\frac1n$: i termini tendono a zero, ma la serie diverge. La condizione serve quindi solo in un verso, a escludere la convergenza; non dimostra mai che una serie converge.

Quasi tutte le serie d'esame si studiano confrontandole con poche serie di riferimento, che vanno sapute a memoria. La **serie geometrica** $\sum_{n\ge0}q^n$ ha somme parziali $\frac{1-q^{N+1}}{1-q}$ (per $q\ne1$), e quindi converge se e solo se $|q|<1$, con somma $\frac{1}{1-q}$; diverge per $q\ge1$ ed è indeterminata per $q\le-1$. Se parte da $n=k$ invece che da 0, la somma è $\frac{q^k}{1-q}$: il primo termine diviso per $1-q$. La **serie armonica generalizzata** $\sum_{n\ge1}\frac{1}{n^\alpha}$ converge se e solo se $\alpha>1$: $\sum\frac1{n^2}$ converge, $\sum\frac1n$ e $\sum\frac1{\sqrt n}$ divergono. Le **serie telescopiche** sono quelle con termine della forma $b_n-b_{n+1}$: nella somma parziale i termini si cancellano a catena, e resta $S_N=b_1-b_{N+1}$, quindi la somma è $b_1-\lim b_n$.

:::ex $\sum_{n\ge1}\frac{1}{n(n+1)}$
Scomponendo in fratti semplici, $\frac{1}{n(n+1)}=\frac1n-\frac1{n+1}$: è telescopica con $b_n=\frac1n$. La somma parziale è $\left(1-\frac12\right)+\left(\frac12-\frac13\right)+\dots+\left(\frac1N-\frac1{N+1}\right)=1-\frac1{N+1}$, che tende a 1. La serie converge e la sua somma è 1.
:::

## 10.2 Serie a termini positivi

Se i termini sono tutti positivi, ogni nuovo termine fa crescere la somma parziale. Una successione crescente ha sempre limite, finito o $+\infty$, quindi **una serie a termini positivi converge oppure diverge, e non è mai indeterminata**. Per decidere quale dei due casi si verifica si usano i criteri seguenti, che valgono per termini non negativi (almeno da un certo punto in poi).

:::thm Confronto e confronto asintotico [teoria]
Siano $a_n,b_n\ge0$. Se $a_n\le b_n$ e $\sum b_n$ converge, allora converge anche $\sum a_n$; se $\sum a_n$ diverge, diverge anche $\sum b_n$. Se $a_n\sim c\,b_n$ con $c>0$ (cioè $\frac{a_n}{b_n}\to c\in(0,+\infty)$), le due serie hanno lo stesso carattere. Se $\frac{a_n}{b_n}\to0$ e $\sum b_n$ converge, converge anche $\sum a_n$.
:::

Il confronto asintotico è lo strumento più usato in assoluto: si sostituisce il termine con una sua versione semplice che ha lo stesso comportamento per $n$ grande, di solito $\frac{c}{n^\alpha}$, e si legge il risultato dall'armonica generalizzata. Per una frazione di polinomi basta tenere i termini di grado massimo: $\frac{n+1}{n^3+2}\sim\frac{1}{n^2}$, che converge. Quando compaiono funzioni di $\frac1n$ si usano gli equivalenti dei limiti notevoli: $\sin\frac1n\sim\frac1n$, $\ln\!\left(1+\frac1n\right)\sim\frac1n$, $e^{1/n}-1\sim\frac1n$, $1-\cos\frac1n\sim\frac{1}{2n^2}$. Così $\sum\sin\frac1n$ diverge, come l'armonica, mentre $\sum\left(1-\cos\frac1n\right)$ converge. I logaritmi crescono più lentamente di qualunque potenza, ed è questo che decide serie come $\sum\frac{\ln n}{n^2}$: si ha $\frac{\ln n}{n^2}\le\frac{1}{n^{3/2}}$ per $n$ grande, quindi converge.

Quando nel termine compaiono fattoriali, esponenziali o potenze con esponente $n$, il confronto con $\frac1{n^\alpha}$ non basta, e si usano due criteri che confrontano la serie con una geometrica.

:::thm Criteri del rapporto e della radice [teoria]
Sia $a_n>0$. Se $\frac{a_{n+1}}{a_n}\to L$, oppure $\sqrt[n]{a_n}\to L$, allora la serie converge per $L<1$ e diverge per $L>1$. Per $L=1$ il criterio non decide.
:::

L'idea è che, se il rapporto tra un termine e il precedente tende a $L<1$, da un certo punto in poi i termini decrescono almeno come una geometrica di ragione poco più grande di $L$, che converge. Il rapporto è comodo con fattoriali ed esponenziali, perché $\frac{(n+1)!}{n!}=n+1$ e $\frac{2^{n+1}}{2^n}=2$ si semplificano; per esempio per $\sum\frac{n}{2^n}$ il rapporto è $\frac{n+1}{2n}\to\frac12$, e la serie converge. La radice è comoda quando tutto il termine è elevato alla $n$: per $\sum\left(\frac{n}{2n+1}\right)^n$ si ha $\sqrt[n]{a_n}=\frac{n}{2n+1}\to\frac12$, e la serie converge. Un limite che torna spesso nel rapporto è $\left(1+\frac kn\right)^n\to e^k$, da cui per esempio $\left(\frac{n}{n+1}\right)^n\to\frac1e$, che serve per $\sum\frac{n!}{n^n}$.

Il limite $L=1$ è il caso in cui i due criteri tacciono, e capita con tutte le serie del tipo $\frac{1}{n^\alpha}$: per $\frac1n$ (che diverge) e per $\frac1{n^2}$ (che converge) il rapporto tende a 1 in entrambi i casi. Se il rapporto dà 1, si torna al confronto asintotico.

Resta un caso che nessuno di questi criteri risolve: i termini con un logaritmo accanto a $\frac1n$. Lì si confronta la serie con un integrale improprio.

:::thm Confronto con un integrale
Sia $f:[1,+\infty)\to[0,+\infty)$ continua e decrescente. Allora $\sum f(n)$ e $\int_1^{+\infty}f(x)\,dx$ convergono o divergono insieme.
:::

L'idea è che la somma $f(1)+f(2)+\dots$ è l'area di rettangoli di base 1 che stanno sopra e sotto il grafico di $f$. Con la sostituzione $u=\ln x$ si ha $\int_2^{+\infty}\frac{dx}{x(\ln x)^p}=\int_{\ln2}^{+\infty}\frac{du}{u^p}$, finito se e solo se $p>1$. Quindi $\sum\frac{1}{n\ln n}$ diverge, anche se il suo termine è più piccolo di $\frac1n$ e tende a zero più in fretta, mentre $\sum\frac{1}{n(\ln n)^2}$ converge.

## 10.3 Convergenza assoluta e criterio di Leibniz

Se i termini hanno segno variabile, i criteri di 10.2 non si applicano direttamente, perché le somme parziali non sono più monotone. Il primo tentativo è togliere i segni.

:::thm Convergenza assoluta [teoria]
Se $\sum|a_n|$ converge, allora converge anche $\sum a_n$; in questo caso si dice che $\sum a_n$ **converge assolutamente**. Il viceversa è falso.
:::

La serie $\sum|a_n|$ è a termini positivi, quindi si studia con tutto quello che si è visto in 10.2. Per esempio $\sum\frac{\sin n}{n^2}$ converge assolutamente perché $\left|\frac{\sin n}{n^2}\right|\le\frac{1}{n^2}$. Ma se $\sum|a_n|$ diverge non si può concludere niente sulla serie di partenza: le cancellazioni tra termini positivi e negativi possono farla convergere lo stesso. Questo succede tipicamente con le serie a segni alterni, per le quali c'è un criterio apposito.

:::thm Criterio di Leibniz [teoria]
Sia $b_n\ge0$ una successione **decrescente** (almeno da un certo $n$ in poi) e **infinitesima**. Allora la serie a segni alterni $\sum(-1)^nb_n$ converge, e l'errore che si commette fermandosi alla somma parziale $S_N$ non supera il primo termine trascurato: $|S-S_N|\le b_{N+1}$.
:::

Il motivo si vede guardando le somme parziali: ogni termine toglie meno di quanto aveva aggiunto il precedente, quindi le somme parziali oscillano avanti e indietro con oscillazioni sempre più piccole, e si stringono attorno a un limite. Delle due ipotesi, quella che si dimentica è la monotonia: va verificata, per esempio mostrando che la funzione $b(x)$ corrispondente ha derivata negativa per $x$ grande.

:::ex $\sum_{n\ge1}\frac{(-1)^n}{n}$
In valore assoluto è l'armonica, che diverge: la serie non converge assolutamente. Però $b_n=\frac1n$ è positiva, decrescente e tende a 0, quindi per Leibniz la serie converge. Converge quindi **semplicemente** ma non assolutamente; la sua somma è $-\ln2$.
:::

Mettendo insieme le tre sezioni si ottiene l'ordine in cui procedere con qualunque serie. Prima la condizione necessaria: se il termine non tende a zero, si è finito. Poi, se i termini sono positivi, si sceglie il criterio guardando il termine: confronto asintotico per frazioni, radici, logaritmi e funzioni di $\frac1n$; rapporto per fattoriali ed esponenziali; radice per le potenze $n$-esime. Se i segni variano si studia prima $\sum|a_n|$ con gli stessi criteri, e solo se questa diverge e la serie è a segni alterni si prova Leibniz.

## 10.4 Serie di potenze

Una **serie di potenze** di centro $x_0$ è una serie della forma

$$\sum_{n\ge0}a_n(x-x_0)^n,$$

una specie di polinomio di grado infinito. Per ogni valore di $x$ è una serie numerica, che può convergere o no, e la prima domanda è per quali $x$ converge. La risposta ha sempre la stessa forma: un intervallo centrato in $x_0$.

:::thm Raggio di convergenza [teoria]
Per ogni serie di potenze esiste $R\in[0,+\infty]$, il **raggio di convergenza**, tale che la serie converge assolutamente per $|x-x_0|<R$ e non converge per $|x-x_0|>R$. Se $\left|\frac{a_{n+1}}{a_n}\right|\to L$ oppure $\sqrt[n]{|a_n|}\to L$, allora $R=\frac1L$, con $R=+\infty$ se $L=0$ e $R=0$ se $L=+\infty$.
:::

La formula per $R$ viene dai criteri del rapporto e della radice applicati alla serie dei valori assoluti: il rapporto tra due termini consecutivi è circa $L\,|x-x_0|$, che è minore di 1 proprio quando $|x-x_0|<\frac1L$. Il teorema dice anche una cosa utile da sola, perché la convergenza in un punto si propaga verso il centro.

:::thm Convergenza in un punto e raggio [teoria]
Se una serie di potenze di centro $x_0$ converge in un punto $x_1$, allora $R\ge|x_1-x_0|$, e la serie converge assolutamente in ogni $x$ con $|x-x_0|<|x_1-x_0|$. Se invece non converge in $x_1$, allora $R\le|x_1-x_0|$.
:::

Sui due estremi $x_0\pm R$, invece, il teorema non dice niente, e lì può succedere di tutto: la serie può convergere in entrambi, in uno solo o in nessuno.

:::fig intervallo
Dentro l'intervallo la convergenza è assoluta; negli estremi decide lo studio diretto.
:::

Per trovare l'**insieme di convergenza** si procede quindi così: si individuano il centro e i coefficienti $a_n$; si calcola $R$ con il rapporto o la radice applicati a $|a_n|$; si sostituiscono i due estremi $x=x_0+R$ e $x=x_0-R$, ottenendo due serie numeriche, e le si studia con i criteri di 10.2 e 10.3 (di solito confronto con $\frac{1}{n^\alpha}$ in un estremo, Leibniz nell'altro); infine si scrive l'intervallo aperto più gli estremi in cui la serie converge.

:::ex $\sum_{n\ge1}\frac{(x-2)^n}{n\,3^n}$
Il centro è $x_0=2$ e i coefficienti sono $a_n=\frac{1}{n\,3^n}$. Il rapporto è $\frac{a_{n+1}}{a_n}=\frac{n}{3(n+1)}\to\frac13$, quindi $R=3$ e la serie converge per $-1<x<5$. In $x=5$ diventa $\sum\frac{3^n}{n\,3^n}=\sum\frac1n$, che diverge. In $x=-1$ diventa $\sum\frac{(-3)^n}{n\,3^n}=\sum\frac{(-1)^n}{n}$, che converge per Leibniz. L'insieme di convergenza è $[-1,\,5)$.
:::

Due varianti ricorrono. Se compaiono solo alcune potenze, come in $\sum\frac{x^{2n}}{4^n}$, la formula di $R$ con i coefficienti non si applica direttamente (metà dei coefficienti sono zero), e conviene applicare il criterio del rapporto ai termini interi, con la $x$ dentro: $\frac{x^2}{4}<1$ dà $|x|<2$. Se invece al posto di $x-x_0$ compare un'altra espressione, come in $\sum\frac{(2x-1)^n}{n}$, si ragiona su quella: la serie converge per $-1\le2x-1<1$, cioè $0\le x<1$.

La stessa idea funziona quando l'espressione non è lineare, ed è un tipo di quesito frequente: si pone $t$ uguale a ciò che è elevato alla $n$, si trova l'insieme di convergenza in $t$, e poi si torna a $x$ risolvendo le disuguaglianze. In $\sum\frac{(x^2+2x)^n}{n\,3^n}$, con $t=x^2+2x$, la serie in $t$ converge per $-3\le t<3$. Ma $x^2+2x=(x+1)^2-1$ non scende mai sotto $-1$: l'estremo $t=-3$ non viene raggiunto da nessun $x$, e resta solo $x^2+2x<3$, cioè $-3<x<1$. In $\sum\frac{1}{n^2(x-3)^n}$, con $t=\frac{1}{x-3}$, l'insieme in $t$ è $[-1,1]$, e $\left|\frac1{x-3}\right|\le1$ dà $|x-3|\ge1$: l'insieme è l'unione di due semirette, $(-\infty,2]\cup[4,+\infty)$, e non un intervallo.

Dentro l'intervallo di convergenza la somma di una serie di potenze si comporta come un polinomio: si può derivare e integrare termine a termine.

:::thm Derivazione e integrazione termine a termine [teoria]
Se $f(x)=\sum a_n(x-x_0)^n$ per $|x-x_0|<R$, allora $f$ è derivabile infinite volte in $(x_0-R,\,x_0+R)$, e

$$f'(x)=\sum_{n\ge1}n\,a_n(x-x_0)^{n-1},\qquad \int_{x_0}^xf(t)\,dt=\sum_{n\ge0}\frac{a_n}{n+1}(x-x_0)^{n+1}.$$

Le serie derivata e integrata hanno lo stesso raggio $R$; il comportamento negli estremi invece può cambiare.
:::

Così, partendo dalla geometrica $\sum_{n\ge0}x^n=\frac1{1-x}$ per $|x|<1$, derivando si ottiene $\sum_{n\ge1}n\,x^{n-1}=\frac{1}{(1-x)^2}$, e integrando $\sum_{n\ge0}\frac{x^{n+1}}{n+1}=-\ln(1-x)$. È il modo standard di calcolare la somma di una serie di potenze che non compare tra gli sviluppi noti: la si riconduce alla geometrica derivando o integrando.

## 10.5 Serie di Taylor e sviluppi notevoli

Il teorema di derivazione termine a termine ha una conseguenza importante. Se $f(x)=\sum a_n(x-x_0)^n$, derivando $n$ volte e calcolando in $x_0$ tutti i termini spariscono tranne uno, e si trova $f^{(n)}(x_0)=n!\,a_n$. I coefficienti sono quindi determinati dalle derivate di $f$: la serie di potenze di una funzione, se esiste, è il suo sviluppo di Taylor portato all'infinito.

:::def Serie di Taylor [teoria]
Se $f$ ha derivate di ogni ordine in un intorno di $x_0$, la sua **serie di Taylor** di centro $x_0$ è

$$\sum_{n\ge0}\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n.$$

Se $f(x)=\sum a_n(x-x_0)^n$ in un intorno di $x_0$, allora $a_n=\frac{f^{(n)}(x_0)}{n!}$, cioè $f^{(n)}(x_0)=n!\,a_n$.
:::

Che la serie di Taylor converga a $f$ non è automatico. La funzione $f(x)=e^{-1/x^2}$, prolungata con $f(0)=0$, ha tutte le derivate nulle in 0: la sua serie di Taylor è la serie nulla, ma $f$ non è nulla. Per le funzioni elementari, però, lo sviluppo vale, e questi sono gli sviluppi in $x_0=0$ da conoscere, con l'insieme in cui valgono.

| Funzione | Sviluppo | Dove vale |
|---|---|---|
| $e^x$ | $\sum_{n\ge0}\dfrac{x^n}{n!}$ | tutto $\mathbb R$ |
| $\sin x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n+1}}{(2n+1)!}$ | tutto $\mathbb R$ |
| $\cos x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n}}{(2n)!}$ | tutto $\mathbb R$ |
| $\dfrac{1}{1-x}$ | $\sum_{n\ge0}x^n$ | $-1<x<1$ |
| $\ln(1+x)$ | $\sum_{n\ge1}(-1)^{n+1}\dfrac{x^n}{n}$ | $-1<x\le1$ |
| $\arctan x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n+1}}{2n+1}$ | $-1\le x\le1$ |

Non serve impararne altri, perché da questi si ottiene quasi tutto con tre operazioni: sostituire ($e^{-x^2}$ si ottiene mettendo $-x^2$ al posto di $x$ nello sviluppo di $e^x$, e vale ancora su tutto $\mathbb R$; $\frac{1}{1+x^2}$ mettendo $-x^2$ nella geometrica, e vale per $|x|<1$), moltiplicare per una potenza di $x$, e derivare o integrare termine a termine. Lo sviluppo dell'arcotangente, per esempio, si ottiene integrando quello di $\frac{1}{1+x^2}$.

:::ex Derivata settima in 0 di $f(x)=x\,e^{x^2}$
Sostituendo $x^2$ nello sviluppo dell'esponenziale, $e^{x^2}=\sum_{n\ge0}\frac{x^{2n}}{n!}$, e moltiplicando per $x$, $f(x)=\sum_{n\ge0}\frac{x^{2n+1}}{n!}$. Il termine con $x^7$ è quello con $2n+1=7$, cioè $n=3$, e ha coefficiente $a_7=\frac{1}{3!}=\frac16$. Quindi $f^{(7)}(0)=7!\cdot a_7=\frac{5040}{6}=840$. Calcolare sette derivate a mano sarebbe stato lunghissimo; qui sono bastate due righe. Allo stesso modo, $f^{(6)}(0)=0$, perché nello sviluppo compaiono solo potenze dispari.
:::

Gli sviluppi servono anche nel verso opposto, per calcolare la somma di una serie numerica riconoscendo in essa uno sviluppo calcolato in un punto: $\sum_{n\ge0}\frac{1}{n!}=e$ (l'esponenziale in $x=1$), $\sum_{n\ge0}\frac{2^n}{n!}=e^2$, $\sum_{n\ge1}\frac{(-1)^{n+1}}{n}=\ln2$ (il logaritmo in $x=1$), $\sum_{n\ge0}\frac{(-1)^n}{2n+1}=\frac\pi4$ (l'arcotangente in $x=1$). Ogni sviluppo però vale solo nel suo insieme: scrivere $\ln3=\sum(-1)^{n+1}\frac{2^n}{n}$ è falso, perché in $x=2$ quella serie non converge.

:::exam
Un quesito e mezzo per prova, e l'insieme di convergenza di una serie di potenze è il tipo più frequente di tutto lo scritto: compare in 15 appelli su 19, spesso con una variabile composta come $3x+2$, $x^2+2x$ o $\frac{1}{x-3}$, da trattare come in 10.4. Gli altri: il carattere di una serie numerica (quasi sempre con il confronto asintotico, a volte con rapporto, radice o un integrale se c'è un logaritmo), una serie con un parametro, una serie geometrica di funzioni come $\sum(2\sin x)^n$, la somma di una serie riconducendola a una geometrica o a uno sviluppo noto, e una derivata $f^{(n)}(0)$ letta dai coefficienti. Nei Vero/Falso tornano la condizione necessaria usata al contrario e la differenza tra convergenza assoluta e semplice.
:::
