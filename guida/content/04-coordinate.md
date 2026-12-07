---
n: 4
title: Funzioni vettoriali e cambi di coordinate
short: Coordinate e operatori
map: Coordinate e operatori
lead: La matrice jacobiana e la regola della catena in forma matriciale, le coordinate polari, cilindriche e sferiche con i loro Jacobiani, e i tre operatori gradiente, divergenza e rotore che servono nei capitoli 7 e 8.
weight: 0.2
family: diff
---

## 4.1 Funzioni vettoriali e matrice jacobiana

Finora le funzioni restituivano un numero. Una funzione vettoriale $F:A\subseteq\mathbb R^n\to\mathbb R^m$ restituisce un vettore, cioè $m$ numeri: $F=(F_1,\dots,F_m)$, dove ogni componente $F_i$ è una funzione a valori reali come quelle dei capitoli precedenti. Nel corso compaiono in tre ruoli diversi, e conviene riconoscerli subito. Con $n=1$ e $m=2$ o $3$ sono **curve**, come $\gamma(t)=(\cos t,\sin t)$, e sono l'oggetto del capitolo 6. Con $n=2$ e $m=3$ sono **superfici parametriche**, come $r(u,v)=(u,v,u^2+v^2)$, nel capitolo 8. Con $n=m$ sono **cambi di coordinate**, come $(\rho,\theta)\mapsto(\rho\cos\theta,\rho\sin\theta)$, oppure **campi vettoriali**, che assegnano a ogni punto un vettore (una forza, una velocità) e sono il tema del capitolo 7.

Limiti e continuità si studiano componente per componente: $F(x)\to L$ se e solo se ogni $F_i(x)\to L_i$, e $F$ è continua se e solo se lo sono tutte le sue componenti. Lo stesso vale per le derivate, che si organizzano in una matrice.

:::def Matrice jacobiana [teoria]
Se le componenti di $F$ sono derivabili in $x_0$, la matrice jacobiana $J_F(x_0)$ è la matrice $m\times n$ il cui elemento di riga $i$ e colonna $j$ è $\dfrac{\partial F_i}{\partial x_j}(x_0)$. Ha una riga per ogni componente e una colonna per ogni variabile: la riga $i$ è il gradiente di $F_i$. $F$ è differenziabile in $x_0$ se $F(x_0+h)=F(x_0)+J_F(x_0)\,h+o(\|h\|)$, cioè se lo sono tutte le componenti.
:::

Per esempio $F(x,y)=(x^2y,\ x+y,\ e^x)$ ha tre componenti e due variabili, quindi la sua jacobiana è $3\times2$, con righe $(2xy,\ x^2)$, $(1,\ 1)$ e $(e^x,\ 0)$. Per una funzione a valori reali la jacobiana è una sola riga, il gradiente; per una curva è una sola colonna, il vettore velocità $\gamma'(t)$.

Quando $m=n$ la jacobiana è quadrata e il suo determinante si chiama **Jacobiano**. Ha un significato geometrico preciso: vicino al punto, $F$ trasforma un quadratino di area $A$ in una figura di area circa $|\det J_F|\cdot A$. È il fattore di dilatazione delle aree (o dei volumi in dimensione 3), ed è per questo che compare in ogni cambio di variabili negli integrali multipli.

## 4.2 Regola della catena con le matrici

La regola della catena di Analisi 1, $(g\circ f)'=g'(f)\cdot f'$, in più variabili ha esattamente la stessa forma, con le jacobiane al posto delle derivate e il prodotto di matrici al posto del prodotto di numeri.

:::thm Regola della catena [teoria]
Se $F:\mathbb R^n\to\mathbb R^m$ è differenziabile in $x_0$ e $G:\mathbb R^m\to\mathbb R^p$ è differenziabile in $F(x_0)$, allora $G\circ F$ è differenziabile in $x_0$ e

$$J_{G\circ F}(x_0)=J_G\big(F(x_0)\big)\cdot J_F(x_0).$$
:::

Le dimensioni tornano sempre, $(p\times m)\cdot(m\times n)=p\times n$, e sono il modo più rapido per controllare di aver messo i fattori nell'ordine giusto. Il dettaglio che costa punti è dove si valuta la jacobiana esterna: in $F(x_0)$, non in $x_0$. Nelle risposte multiple ti viene spesso data la jacobiana di $G$ come formula e il valore di $F$ in un punto: prima si calcola $F(x_0)$, poi si valuta $J_G$ lì.

Nella pratica si usano due casi particolari. Il primo è la derivata lungo una curva, già vista in 2.7: se $g(t)=f(\gamma(t))$ con $f$ a valori reali, $g'(t)=\nabla f(\gamma(t))\cdot\gamma'(t)$, che è il prodotto della jacobiana di $f$ (una riga) per quella di $\gamma$ (una colonna). Il secondo è il cambio di variabili: se $g(u,v)=f(x(u,v),\,y(u,v))$, allora

$$g_u=f_x\,x_u+f_y\,y_u,\qquad g_v=f_x\,x_v+f_y\,y_v.$$

Con le polari $x=\rho\cos\theta$, $y=\rho\sin\theta$ si ottiene per esempio $g_\rho=f_x\cos\theta+f_y\sin\theta$ e $g_\theta=-f_x\,\rho\sin\theta+f_y\,\rho\cos\theta$. La prima è la derivata di $f$ nella direzione radiale, la seconda è $\rho$ volte la derivata nella direzione tangente alla circonferenza: è un buon controllo che le formule abbiano senso.

## 4.3 Coordinate polari ed ellittiche

Le coordinate polari descrivono un punto del piano con la distanza dall'origine e l'angolo:

$$x=\rho\cos\theta,\qquad y=\rho\sin\theta,\qquad \rho\ge0,\ \ \theta\in[0,2\pi).$$

Qui $\rho=\sqrt{x^2+y^2}$ e $\theta$ è l'angolo con il semiasse positivo delle $x$. Il loro Jacobiano è

$$\det\begin{pmatrix}\cos\theta&-\rho\sin\theta\\ \sin\theta&\rho\cos\theta\end{pmatrix}=\rho\cos^2\theta+\rho\sin^2\theta=\rho.$$

:::fig polari
Un rettangolino $d\rho\times d\theta$ nel piano $(\rho,\theta)$ diventa un pezzo di corona con lati $d\rho$ e $\rho\,d\theta$: la sua area è $\rho\,d\rho\,d\theta$.
:::

La figura spiega da dove viene quel $\rho$: un piccolo arco di angolo $d\theta$ a distanza $\rho$ dall'origine è lungo $\rho\,d\theta$, quindi i pezzetti lontani dall'origine sono più grandi. Per questo $dx\,dy=\rho\,d\rho\,d\theta$, e dimenticare il fattore $\rho$ è l'errore più comune di tutti gli integrali doppi.

Le polari servono quando il dominio è fatto di cerchi e raggi. Il disco $x^2+y^2\le R^2$ diventa il rettangolo $0\le\rho\le R$, $0\le\theta\le2\pi$; la corona $R_1^2\le x^2+y^2\le R_2^2$ diventa $R_1\le\rho\le R_2$; il semidisco superiore ha $0\le\theta\le\pi$, il quarto di disco nel primo quadrante $0\le\theta\le\frac\pi2$. Un caso che compare spesso è il disco non centrato nell'origine $x^2+y^2\le2ax$ (con centro $(a,0)$ e raggio $a$): sostituendo si ottiene $\rho^2\le2a\rho\cos\theta$, cioè $\rho\le2a\cos\theta$, che ha senso solo per $\cos\theta\ge0$; quindi $0\le\rho\le2a\cos\theta$ con $-\frac\pi2\le\theta\le\frac\pi2$.

Per le ellissi si usa una variante. Per $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le1$ si pone $x=a\rho\cos\theta$, $y=b\rho\sin\theta$: l'ellisse diventa $0\le\rho\le1$, $\theta\in[0,2\pi]$, e lo Jacobiano diventa $ab\rho$, perché le due coordinate sono dilatate di $a$ e di $b$. Un Vero/Falso ricorrente chiede proprio se $dx\,dy=ab\,\rho\,d\rho\,d\theta$.

## 4.4 Coordinate cilindriche e sferiche

Nello spazio ci sono due sistemi, e la scelta dipende dalla forma del solido.

:::def Coordinate cilindriche e sferiche [teoria]
Le coordinate **cilindriche** sono le polari nel piano $xy$ più la quota:

$$x=\rho\cos\theta,\quad y=\rho\sin\theta,\quad z=z,\qquad dx\,dy\,dz=\rho\,d\rho\,d\theta\,dz.$$

Le coordinate **sferiche** usano la distanza $r$ dall'origine, l'angolo $\varphi$ misurato dal semiasse positivo delle $z$ e l'angolo $\theta$ nel piano $xy$:

$$x=r\sin\varphi\cos\theta,\quad y=r\sin\varphi\sin\theta,\quad z=r\cos\varphi,\qquad dx\,dy\,dz=r^2\sin\varphi\,dr\,d\varphi\,d\theta,$$

con $r\ge0$, $\varphi\in[0,\pi]$, $\theta\in[0,2\pi)$.
:::

:::fig sferiche
$\varphi$ va da 0 (polo nord) a $\pi$ (polo sud); $\theta$ fa il giro completo attorno all'asse $z$.
:::

Lo Jacobiano delle sferiche si capisce come quello delle polari: il pezzetto di volume ha un lato $dr$, un lato $r\,d\varphi$ lungo il meridiano e un lato $r\sin\varphi\,d\theta$ lungo il parallelo, perché il parallelo alla colatitudine $\varphi$ ha raggio $r\sin\varphi$. Alcuni testi misurano l'angolo dal piano $xy$ invece che dall'asse $z$, e allora seno e coseno si scambiano; nel corso si usa l'angolo dall'asse $z$.

Le cilindriche vanno usate quando il solido ha un asse di simmetria e sezioni circolari: un cilindro $x^2+y^2\le R^2$, $0\le z\le h$ diventa $0\le\rho\le R$, $0\le z\le h$; un cono pieno $\sqrt{x^2+y^2}\le z\le h$ diventa $\rho\le z\le h$ con $0\le\rho\le h$; un paraboloide si tratta allo stesso modo. Le sferiche vanno usate quando ci sono sfere centrate nell'origine: la palla di raggio $R$ è $0\le r\le R$ con gli angoli liberi, la semisfera superiore ha $0\le\varphi\le\frac\pi2$, e il cono $z=\sqrt{x^2+y^2}$ è semplicemente la superficie $\varphi=\frac\pi4$.

## 4.5 Gradiente, divergenza, rotore

Tre operatori differenziali tornano nei capitoli 7 e 8, e la prima cosa da sapere di ciascuno è che cosa riceve e che cosa restituisce. Sia $f:\mathbb R^3\to\mathbb R$ una funzione scalare e $F=(P,Q,R):\mathbb R^3\to\mathbb R^3$ un campo vettoriale, entrambi derivabili.

:::def Gradiente, divergenza, rotore [teoria]
Il gradiente di uno scalare è un vettore, la divergenza di un campo è uno scalare, il rotore di un campo è un vettore:

$$\nabla f=(f_x,\ f_y,\ f_z),\qquad \operatorname{div}F=P_x+Q_y+R_z,$$

$$\operatorname{rot}F=\nabla\times F=\det\begin{pmatrix}i&j&k\\ \partial_x&\partial_y&\partial_z\\ P&Q&R\end{pmatrix}=\big(R_y-Q_z,\ \ P_z-R_x,\ \ Q_x-P_y\big).$$

Nel piano, per $F=(P,Q)$, il rotore è lo scalare $Q_x-P_y$. Il **laplaciano** di $f$ è $\Delta f=\operatorname{div}\nabla f=f_{xx}+f_{yy}+f_{zz}$.
:::

Il significato fisico aiuta a ricordarli. Il gradiente indica la direzione di massima crescita (sezione 2.2). La divergenza misura quanto il campo «esce» da un punto: se pensi a $F$ come alla velocità di un fluido, una divergenza positiva indica una sorgente, negativa un pozzo, nulla un fluido che non si comprime. Il rotore misura quanto il campo fa girare attorno a un asse: una piccola ruota a pale immersa nel fluido gira attorno alla direzione del rotore, con velocità proporzionale alla sua lunghezza.

Per esempio, per $F=(xy,\ yz,\ zx)$ la divergenza è $y+z+x$, e il rotore, calcolato componente per componente, è $(0-y,\ 0-z,\ 0-x)=(-y,\,-z,\,-x)$. Il determinante simbolico è solo un modo per ricordare la formula: la prima componente non contiene derivate rispetto a $x$, la seconda non contiene derivate rispetto a $y$, la terza non contiene derivate rispetto a $z$.

Due identità legano gli operatori, e sono la base del capitolo 7.

:::thm Rotore del gradiente, divergenza del rotore
Per $f$ e $F$ di classe $C^2$:

$$\operatorname{rot}(\nabla f)=0,\qquad \operatorname{div}(\operatorname{rot}F)=0.$$
:::

Entrambe seguono dal teorema di Schwarz: scrivendo le componenti, le derivate miste compaiono a coppie con segni opposti e si cancellano. La prima dice che ogni gradiente è irrotazionale, ed è il motivo per cui «rotore nullo» è la prima cosa da controllare quando ci si chiede se un campo ammette potenziale. Prima di fare qualunque conto, controlla il tipo: la divergenza di uno scalare, il rotore di uno scalare o il gradiente di un campo vettoriale non hanno senso, e un'opzione che li nomina è sbagliata a prescindere dai calcoli.

:::exam
È il capitolo che pesa meno da solo, un quesito ogni quattro o cinque prove, ma i suoi strumenti servono ovunque: gli Jacobiani dei cambi di coordinate nel capitolo 5, divergenza e rotore nei capitoli 7 e 8. Le domande dirette sono la jacobiana di una composizione in un punto (valuta quella esterna nel punto immagine), lo Jacobiano delle coordinate ellittiche e i tipi degli operatori: «$\operatorname{div}(\operatorname{rot}F)=0$» e «$\operatorname{rot}(\nabla f)=0$» sono veri per funzioni $C^2$, mentre $\operatorname{div}(\nabla f)$ è il laplaciano, che in generale non è zero.
:::
