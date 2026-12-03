---
n: 4
title: Funzioni vettoriali e cambi di coordinate
short: Coordinate e operatori
map: Coordinate e operatori
lead: La matrice jacobiana, la regola della catena in forma matriciale, le coordinate polari, cilindriche e sferiche con i loro Jacobiani, e i tre operatori gradiente, divergenza e rotore.
weight: 0.6
family: diff
---

## 4.1 Funzioni vettoriali e matrice jacobiana

Una funzione vettoriale $F:A\subseteq\mathbb R^n\to\mathbb R^m$ associa a un punto un vettore: $F=(F_1,\dots,F_m)$, dove ogni $F_i$ è una funzione a valori reali. Tre casi ricorrono in tutto il corso:

| Tipo | Che cosa rappresenta | Esempio |
|---|---|---|
| $n=1$, $m=2$ o $3$ | una curva (capitolo 6) | $\gamma(t)=(\cos t,\sin t)$ |
| $n=2$, $m=3$ | una superficie (capitolo 8) | $r(u,v)=(u,v,u^2+v^2)$ |
| $n=m$ | un cambio di coordinate o un campo vettoriale (capitolo 7) | $(\rho,\theta)\mapsto(\rho\cos\theta,\rho\sin\theta)$ |

Limiti e continuità si definiscono come nel capitolo 1, con la norma di $\mathbb R^m$ al posto del valore assoluto, e si studiano **componente per componente**: $F(x)\to L$ se e solo se $F_i(x)\to L_i$ per ogni $i$, e $F$ è continua se e solo se lo sono tutte le $F_i$.

:::def Matrice jacobiana [teoria]
Se le componenti di $F$ sono derivabili in $x_0$, la matrice jacobiana $J_F(x_0)$ è la matrice $m\times n$ con elemento $(i,j)$ uguale a $\dfrac{\partial F_i}{\partial x_j}(x_0)$:

$$J_F=\begin{pmatrix}\nabla F_1\\ \vdots\\ \nabla F_m\end{pmatrix}:$$

una riga per ogni componente, una colonna per ogni variabile.

$F$ è differenziabile in $x_0$ se $F(x_0+h)=F(x_0)+J_F(x_0)\,h+o(\|h\|)$, cioè se lo sono tutte le componenti.
:::

:::ex Jacobiana di $F(x,y)=(x^2y,\ x+y,\ e^{x})$
+ Ci sono 3 componenti e 2 variabili: la matrice è $3\times2$.
+ Ogni riga è il gradiente di una componente: $(2xy,\ x^2)$, $(1,\ 1)$, $(e^x,\ 0)$.
= $J_F=\begin{pmatrix}2xy&x^2\\1&1\\e^x&0\end{pmatrix}$.
:::

Se $m=n$ la jacobiana è quadrata e il suo determinante $\det J_F$ si chiama **Jacobiano**: misura di quanto $F$ dilata le aree (o i volumi) vicino al punto. È il fattore che compare nei cambi di variabile degli integrali.

## 4.2 Regola della catena con le matrici

:::thm Regola della catena [teoria]
Se $F:\mathbb R^n\to\mathbb R^m$ è differenziabile in $x_0$ e $G:\mathbb R^m\to\mathbb R^p$ è differenziabile in $F(x_0)$, allora $G\circ F$ è differenziabile in $x_0$ e

$$J_{G\circ F}(x_0)=J_G\big(F(x_0)\big)\cdot J_F(x_0).$$

Le dimensioni tornano sempre: $(p\times m)\cdot(m\times n)=p\times n$. La jacobiana esterna si valuta nel punto $F(x_0)$, non in $x_0$.
:::

I due casi che si usano davvero:

- **Lungo una curva**: $g(t)=f(\gamma(t))$, con $f$ a valori reali. Allora $g'(t)=\nabla f(\gamma(t))\cdot\gamma'(t)$ (sezione 2.7).
- **Cambio di variabili**: $g(u,v)=f(x(u,v),\,y(u,v))$. Allora

$$g_u=f_x\,x_u+f_y\,y_u,\qquad g_v=f_x\,x_v+f_y\,y_v.$$

:::ex $g(\rho,\theta)=f(\rho\cos\theta,\ \rho\sin\theta)$
+ Derivate di $x=\rho\cos\theta$ e $y=\rho\sin\theta$: $x_\rho=\cos\theta$, $y_\rho=\sin\theta$, $x_\theta=-\rho\sin\theta$, $y_\theta=\rho\cos\theta$.
+ Si sostituisce nelle due formule.
= $g_\rho=f_x\cos\theta+f_y\sin\theta$, $\quad g_\theta=-f_x\,\rho\sin\theta+f_y\,\rho\cos\theta$.
:::

## 4.3 Coordinate polari ed ellittiche

:::def Coordinate polari

$$x=\rho\cos\theta,\qquad y=\rho\sin\theta,\qquad \rho\ge0,\ \ \theta\in[0,2\pi).$$

$\rho=\sqrt{x^2+y^2}$ è la distanza dall'origine, $\theta$ l'angolo con il semiasse positivo delle $x$. Lo Jacobiano è

$$\det\begin{pmatrix}\cos\theta&-\rho\sin\theta\\ \sin\theta&\rho\cos\theta\end{pmatrix}=\rho.$$
:::

:::fig polari
Un rettangolino $d\rho\times d\theta$ nel piano $(\rho,\theta)$ diventa un pezzo di corona con lati $d\rho$ e $\rho\,d\theta$: la sua area è $\rho\,d\rho\,d\theta$.
:::

| Insieme | In polari |
|---|---|
| disco $x^2+y^2\le R^2$ | $0\le\rho\le R$, $\ 0\le\theta\le2\pi$ |
| corona $R_1^2\le x^2+y^2\le R_2^2$ | $R_1\le\rho\le R_2$, $\ 0\le\theta\le2\pi$ |
| semidisco con $y\ge0$ | $0\le\rho\le R$, $\ 0\le\theta\le\pi$ |
| quarto di disco nel primo quadrante | $0\le\rho\le R$, $\ 0\le\theta\le\frac\pi2$ |
| disco $x^2+y^2\le2ax$ (centro $(a,0)$, $a>0$) | $0\le\rho\le2a\cos\theta$, $\ -\frac\pi2\le\theta\le\frac\pi2$ |

L'ultima riga si ottiene sostituendo: $\rho^2\le2a\rho\cos\theta$ equivale a $\rho\le2a\cos\theta$, che richiede $\cos\theta\ge0$.

:::def Coordinate ellittiche
Per l'ellisse $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le1$ si pone $x=a\rho\cos\theta$, $y=b\rho\sin\theta$. L'ellisse diventa $0\le\rho\le1$, $\theta\in[0,2\pi]$, e lo Jacobiano è $ab\rho$.
:::

:::warn
Lo Jacobiano $\rho$ va sempre aggiunto: $dx\,dy=\rho\,d\rho\,d\theta$. Dimenticarlo è l'errore più comune degli integrali doppi.
:::

## 4.4 Coordinate cilindriche e sferiche

:::def Coordinate cilindriche e sferiche [teoria]
**Cilindriche**: polari nel piano $xy$, più la quota.

$$x=\rho\cos\theta,\quad y=\rho\sin\theta,\quad z=z,\qquad \text{Jacobiano } \rho.$$

**Sferiche**: distanza dall'origine $r$, angolo $\varphi$ misurato dal semiasse positivo delle $z$, angolo $\theta$ nel piano $xy$.

$$x=r\sin\varphi\cos\theta,\quad y=r\sin\varphi\sin\theta,\quad z=r\cos\varphi,\qquad r\ge0,\ \varphi\in[0,\pi],\ \theta\in[0,2\pi),$$

con Jacobiano $r^2\sin\varphi$.
:::

:::fig sferiche
$\varphi$ va da 0 (polo nord) a $\pi$ (polo sud); $\theta$ fa il giro completo attorno all'asse $z$.
:::

| Insieme | Coordinate adatte | Descrizione |
|---|---|---|
| cilindro $x^2+y^2\le R^2$, $0\le z\le h$ | cilindriche | $0\le\rho\le R$, $0\le\theta\le2\pi$, $0\le z\le h$ |
| palla $x^2+y^2+z^2\le R^2$ | sferiche | $0\le r\le R$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$ |
| semisfera piena con $z\ge0$ | sferiche | come la palla, con $0\le\varphi\le\frac\pi2$ |
| cono pieno $\sqrt{x^2+y^2}\le z\le h$ | cilindriche | $\rho\le z\le h$, $0\le\rho\le h$ |
| cono $z=\sqrt{x^2+y^2}$ | sferiche | è la superficie $\varphi=\frac\pi4$ |

:::warn
Alcuni testi misurano $\varphi$ dal piano $xy$ invece che dall'asse $z$: allora seno e coseno si scambiano. Nel corso si usa l'angolo dall'asse $z$, con Jacobiano $r^2\sin\varphi$.
:::

## 4.5 Gradiente, divergenza, rotore

Tre operatori differenziali, ognuno con il suo tipo di ingresso e di uscita. Sia $f:\mathbb R^3\to\mathbb R$ una funzione scalare e $F=(P,Q,R):\mathbb R^3\to\mathbb R^3$ un campo vettoriale, entrambi derivabili.

:::def Gradiente, divergenza, rotore [teoria]

$$\nabla f=(f_x,\ f_y,\ f_z),\qquad \operatorname{div}F=P_x+Q_y+R_z,$$

$$\operatorname{rot}F=\nabla\times F=\det\begin{pmatrix}i&j&k\\ \partial_x&\partial_y&\partial_z\\ P&Q&R\end{pmatrix}=\big(R_y-Q_z,\ \ P_z-R_x,\ \ Q_x-P_y\big).$$

Nel piano, per $F=(P,Q)$, il rotore è lo scalare $Q_x-P_y$ (la terza componente del rotore di $(P,Q,0)$). Il **laplaciano** è $\Delta f=\operatorname{div}\nabla f=f_{xx}+f_{yy}+f_{zz}$.
:::

| Operatore | Riceve | Restituisce | Significato |
|---|---|---|---|
| $\nabla f$ | uno scalare | un vettore | direzione di massima crescita |
| $\operatorname{div}F$ | un vettore | uno scalare | quanto il campo "esce" da un punto (sorgente se $>0$) |
| $\operatorname{rot}F$ | un vettore | un vettore | quanto il campo fa girare attorno a un asse |

:::thm Due identità
Per $f$ e $F$ di classe $C^2$:

$$\operatorname{rot}(\nabla f)=0,\qquad \operatorname{div}(\operatorname{rot}F)=0.$$

Entrambe seguono dal teorema di Schwarz: le derivate miste si cancellano a coppie. La prima dice che un gradiente è sempre irrotazionale (capitolo 7).
:::

:::ex $F=(xy,\ yz,\ zx)$
+ Divergenza: $P_x+Q_y+R_z=y+z+x$.
+ Rotore, componente per componente: $R_y-Q_z=0-y$, $\ P_z-R_x=0-z$, $\ Q_x-P_y=0-x$.
= $\operatorname{div}F=x+y+z$, $\quad\operatorname{rot}F=(-y,\ -z,\ -x)$.
:::

:::warn
Prima di calcolare controlla il tipo: la divergenza di uno scalare o il gradiente di un campo vettoriale non hanno senso, e un'opzione d'esame che li nomina è sbagliata.
:::
