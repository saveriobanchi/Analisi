---
n: 3
title: Massimi e minimi
short: Massimi e minimi
map: Massimi e minimi
lead: Dove cercare gli estremi di una funzione di due variabili, come classificarli con l'Hessiana e che cosa fare quando il test non basta o il dominio è chiuso e limitato.
weight: 2
family: diff
---

## 3.1 Definizioni, Fermat e punti critici

:::def Estremi locali e assoluti
Sia $f:A\subseteq\mathbb R^n\to\mathbb R$ e $x_0\in A$.
- $x_0$ è di **massimo assoluto** se $f(x)\le f(x_0)$ per ogni $x\in A$; di **minimo assoluto** se $f(x)\ge f(x_0)$ per ogni $x\in A$.
- $x_0$ è di **massimo locale** se la disuguaglianza $f(x)\le f(x_0)$ vale almeno per gli $x\in A$ di una palla $B_r(x_0)$; allo stesso modo il minimo locale.
- L'estremo è **stretto** se la disuguaglianza è stretta per $x\ne x_0$.
:::

:::thm Teorema di Fermat [teoria]
Se $x_0$ è un punto **interno** di $A$, è di massimo o minimo locale per $f$, e $f$ è **derivabile** in $x_0$, allora $\nabla f(x_0)=0$.
:::

Perché vale: la restrizione $t\mapsto f(x_0+te_i)$ ha un estremo in $t=0$, quindi per Fermat di Analisi 1 la sua derivata, che è $f_{x_i}(x_0)$, è nulla.

I punti in cui $\nabla f=0$ si chiamano **punti critici** (o stazionari). Fermat dà una condizione **necessaria**, non sufficiente: $f=x^2-y^2$ ha $\nabla f(0,0)=0$, ma l'origine non è né massimo né minimo. Un punto critico che non è estremo si chiama **sella**.

:::method Dove possono stare gli estremi
1. Punti critici interni: si risolve il sistema $\nabla f=0$.
2. Punti interni in cui $f$ non è derivabile (valori assoluti, radici): Fermat non li vede, vanno aggiunti.
3. Punti della frontiera del dominio, se appartengono al dominio: lì il gradiente non è obbligato ad annullarsi.
:::

:::warn
$|x|+y^2$ ha minimo assoluto in $(0,0)$, che però non è un punto critico: lì $f_x$ non esiste.
:::

## 3.2 Forme quadratiche e matrici 2×2

Vicino a un punto critico $f$ si comporta come la sua parte di secondo grado (formula di Taylor, sezione 2.7). Capire la forma di un polinomio di secondo grado è quindi il cuore della classificazione.

:::def Forma quadratica e sua classificazione
A una matrice simmetrica $H=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ si associa $q(h,k)=ah^2+2bhk+ck^2$. La forma è
- **definita positiva** se $q(h,k)>0$ per ogni $(h,k)\ne(0,0)$: il grafico è una coppa verso l'alto;
- **definita negativa** se $q<0$ per ogni $(h,k)\ne(0,0)$: coppa verso il basso;
- **indefinita** se assume valori positivi e negativi: sella;
- **semidefinita** positiva (negativa) se $q\ge0$ ($q\le0$) e si annulla anche fuori dall'origine: una grondaia.
:::

Per una matrice 2×2 basta guardare il determinante e il primo elemento.

| $\det H=ac-b^2$ | $a$ | Forma |
|---|---|---|
| $>0$ | $>0$ | definita positiva |
| $>0$ | $<0$ | definita negativa |
| $<0$ | qualsiasi | indefinita |
| $=0$ | $a+c>0$ oppure $a+c<0$ | semidefinita positiva oppure negativa |

Equivalentemente: definita positiva se entrambi gli autovalori sono positivi, negativa se entrambi negativi, indefinita se hanno segni opposti, semidefinita se uno è nullo.

:::warn
Il segno di $a$ conta solo se $\det H>0$: con $\det H<0$ la forma è indefinita qualunque sia $a$. E il determinante contiene $b^2$, quindi le condizioni su $b$ riguardano sempre $|b|$.
:::

## 3.3 Il test dell'Hessiana

:::thm Condizione sufficiente del secondo ordine [teoria]
Sia $f\in C^2(A)$ con $A$ aperto, e $x_0\in A$ un punto critico.
- Se $H_f(x_0)$ è definita positiva ($\det>0$, $f_{xx}>0$), $x_0$ è di **minimo locale** stretto.
- Se è definita negativa ($\det>0$, $f_{xx}<0$), $x_0$ è di **massimo locale** stretto.
- Se è indefinita ($\det<0$), $x_0$ è un punto di **sella**.
- Se $\det H_f(x_0)=0$ il test **non decide**.
:::

Viceversa (condizione necessaria): in un minimo locale di una $f\in C^2$ l'Hessiana è semidefinita positiva, in un massimo semidefinita negativa.

:::fig sella
Vicino a un minimo le curve di livello sono curve chiuse attorno al punto (qui cerchi). Vicino a una sella sono iperboli: in blu dove $f-f(x_0)>0$, in rosso dove è negativa.
:::

:::method Classificare i punti critici
1. Calcola il gradiente e risolvi $\nabla f=0$. Ricava una variabile da un'equazione e sostituiscila nell'altra; controlla di aver trovato tutte le soluzioni.
2. Calcola l'Hessiana in forma generale.
3. Valutala in ogni punto critico e applica il test.
4. Se la domanda chiede estremi assoluti, guarda anche il comportamento all'infinito: un minimo locale non è automaticamente assoluto.
:::

:::ex $f(x,y)=x^3+y^3-3xy$
+ Gradiente: $f_x=3x^2-3y$, $f_y=3y^2-3x$. Dalla prima $y=x^2$; nella seconda $x^4=x$, cioè $x=0$ oppure $x=1$.
+ Punti critici: $(0,0)$ e $(1,1)$.
+ Hessiana: $H=\begin{pmatrix}6x&-3\\-3&6y\end{pmatrix}$, quindi $\det H=36xy-9$.
+ In $(0,0)$: $\det H=-9<0$, sella. In $(1,1)$: $\det H=27>0$ e $f_{xx}=6>0$, minimo locale, con $f(1,1)=-1$.
+ Assoluto? $f(x,0)=x^3\to-\infty$ per $x\to-\infty$: il minimo non è assoluto.
= Sella in $(0,0)$, minimo locale (non assoluto) in $(1,1)$.
:::

Se il punto critico è l'origine, l'Hessiana si legge dai termini di secondo grado: $ax^2+2bxy+cy^2$ dà $H(0,0)=\begin{pmatrix}2a&2b\\2b&2c\end{pmatrix}$.

## 3.4 Casi dubbi e valori assoluti

Quando $\det H_f(x_0)=0$ il secondo ordine non basta e bisogna guardare direttamente la funzione.

:::method Studio del segno attorno al punto
1. Scrivi $\Delta(x)=f(x)-f(x_0)$ per $x$ vicino a $x_0$.
2. Se $\Delta\ge0$ vicino a $x_0$ (quadrati, potenze pari, fattorizzazioni), $x_0$ è di minimo; se $\Delta\le0$, di massimo.
3. Se trovi due curve per $x_0$ su cui $\Delta$ ha segni opposti, è una sella. Prova gli assi, le rette, le curve su cui si annulla un fattore.
:::

| Funzione | $\Delta$ vicino a $(0,0)$ | Natura dell'origine |
|---|---|---|
| $x^4+y^4$ | sempre $\ge0$ | minimo stretto |
| $x^2-y^4$ | $>0$ sull'asse $x$, $<0$ sull'asse $y$ | sella |
| $x^2+y^3$ | sull'asse $y$ vale $y^3$, che cambia segno | sella |

In tutti e tre i casi $\det H(0,0)=0$: il test dell'Hessiana non poteva decidere.

:::warn Le rette non bastano
$f=x^2-3xy^2+2y^4=(x-y^2)(x-2y^2)$ ha un minimo nell'origine lungo ogni retta, ma è una sella: sulla parabola $x=\frac32y^2$ vale $-\frac14y^4<0$.
:::

:::method Funzioni con valori assoluti
1. Nelle regioni in cui l'argomento di ogni modulo ha segno costante, togli i moduli e cerca i punti critici come al solito.
2. Sulle curve in cui un modulo si annulla, controlla con la definizione dove esistono le parziali: lì possono esserci altri punti critici, oppure estremi in punti non derivabili.
:::

## 3.5 Massimi e minimi assoluti su un compatto

Se $K$ è chiuso e limitato e $f$ è continua, massimo e minimo assoluti esistono per Weierstrass (sezione 1.7). Possono stare dentro, in un punto critico, oppure sul bordo. Si raccolgono tutti i candidati e si confrontano i valori: **non serve l'Hessiana**.

:::method Estremi assoluti su un insieme compatto [teoria]
1. Interno: trova i punti critici e tieni solo quelli dentro $K$; aggiungi eventuali punti interni di non derivabilità.
2. Frontiera: dividila in pezzi e parametrizza ciascuno. Un segmento: $y=0$, $x\in[a,b]$. Una circonferenza: $x=R\cos t$, $y=R\sin t$. Ogni pezzo diventa un problema in una variabile su un intervallo chiuso.
3. Aggiungi i vertici (gli estremi degli intervalli).
4. Calcola $f$ in tutti i candidati: il valore più grande è il massimo, il più piccolo il minimo.
:::

:::ex $f=x^2+y^2-2x$ sul disco $x^2+y^2\le4$
+ Interno: $\nabla f=(2x-2,\ 2y)=0$ dà $(1,0)$, che sta nel disco; $f(1,0)=-1$.
+ Frontiera: con $x=2\cos t$, $y=2\sin t$ si ha $x^2+y^2=4$, quindi $f=4-4\cos t$, che va da 0 (in $t=0$, punto $(2,0)$) a 8 (in $t=\pi$, punto $(-2,0)$).
+ Confronto: i valori candidati sono $-1$, $0$, $8$.
= Minimo assoluto $-1$ in $(1,0)$; massimo assoluto $8$ in $(-2,0)$.
:::

:::warn
Gli errori tipici: dimenticare un lato o un vertice; tenere un punto critico che sta fuori da $K$; pensare che il minimo debba essere nel punto critico interno.
:::
