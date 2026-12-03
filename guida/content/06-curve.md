---
n: 6
title: Curve e integrali curvilinei
short: Curve
map: Curve
lead: Curve parametriche, vettore tangente, lunghezza e integrale di una funzione lungo una curva, con massa e baricentro di un filo.
weight: 0.6
family: int
---

## 6.1 Curve parametriche

Una curva è il moto di un punto: a ogni istante $t$ si associa una posizione $\gamma(t)$. La traccia lasciata dal punto è il **sostegno** della curva.

:::def Curva, curva regolare, chiusa, semplice [teoria]
Una **curva** è una funzione continua $\gamma:[a,b]\to\mathbb R^n$, $\gamma(t)=(x(t),y(t))$ nel piano o $(x(t),y(t),z(t))$ nello spazio. Il **sostegno** è l'insieme $\gamma([a,b])$.
- $\gamma$ è **regolare** se è di classe $C^1$ e $\gamma'(t)\ne0$ per ogni $t$; **regolare a tratti** se lo è su un numero finito di sottointervalli consecutivi (per esempio il bordo di un quadrato).
- $\gamma$ è **chiusa** se $\gamma(a)=\gamma(b)$.
- $\gamma$ è **semplice** se non passa due volte per lo stesso punto: $\gamma(t_1)\ne\gamma(t_2)$ per $t_1\ne t_2$, con la sola eccezione possibile di $t_1=a$, $t_2=b$.
:::

:::def Vettore e versore tangente [teoria]
Se $\gamma$ è regolare, $\gamma'(t)$ è il **vettore tangente** (la velocità) e

$$T(t)=\frac{\gamma'(t)}{\|\gamma'(t)\|}$$

è il **versore tangente**. La retta tangente nel punto $\gamma(t_0)$ è $\gamma(t_0)+s\,\gamma'(t_0)$, $s\in\mathbb R$.
:::

| Curva | Parametrizzazione | Proprietà |
|---|---|---|
| segmento da $P$ a $Q$ | $\gamma(t)=P+t(Q-P)$, $t\in[0,1]$ | regolare, semplice, non chiusa |
| circonferenza di centro $(x_0,y_0)$ e raggio $R$ | $(x_0+R\cos t,\ y_0+R\sin t)$, $t\in[0,2\pi]$ | regolare, chiusa, semplice, verso antiorario |
| ellisse di semiassi $a$, $b$ | $(a\cos t,\ b\sin t)$, $t\in[0,2\pi]$ | regolare, chiusa, semplice |
| grafico di $y=g(x)$ | $(x,\ g(x))$, $x\in[a,b]$ | sempre regolare se $g\in C^1$: $\gamma'=(1,g')\ne0$ |
| elica | $(\cos t,\ \sin t,\ t)$ | regolare, semplice |
| curva in polari $\rho=\rho(\theta)$ | $(\rho(\theta)\cos\theta,\ \rho(\theta)\sin\theta)$ | regolare se $\rho$ e $\rho'$ non si annullano insieme |

:::warn
Regolare riguarda la parametrizzazione, non il disegno: $\gamma(t)=(t^2,t^3)$ ha $\gamma'(0)=(0,0)$ e infatti il sostegno ha una punta (cuspide) nell'origine. Una circonferenza percorsa due volte, $t\in[0,4\pi]$, è chiusa ma non semplice.
:::

Due parametrizzazioni dello stesso sostegno percorso nello stesso modo si dicono **equivalenti**. La curva opposta $-\gamma$, che percorre il sostegno al contrario, si ottiene con $t\mapsto\gamma(a+b-t)$.

## 6.2 Lunghezza di una curva

Si approssima la curva con una spezzata di punti $\gamma(t_0),\dots,\gamma(t_N)$ e si somma la lunghezza dei segmenti. Quando i punti si infittiscono, la somma tende alla lunghezza.

:::fig curva
Ogni segmento della spezzata è lungo circa $\|\gamma'(t)\|\,\Delta t$: velocità per tempo.
:::

:::thm Lunghezza di una curva regolare [teoria]

$$L(\gamma)=\int_a^b\|\gamma'(t)\|\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2}\,dt.$$

Nello spazio si aggiunge $z'(t)^2$ sotto radice. La lunghezza **non dipende dalla parametrizzazione** (né dal verso di percorrenza): è una proprietà del sostegno percorso una volta.
:::

Due casi particolari, che si ricavano dalla formula generale:

$$\text{grafico } y=g(x):\ \ L=\int_a^b\sqrt{1+g'(x)^2}\,dx,\qquad \text{polari } \rho=\rho(\theta):\ \ L=\int_{\theta_1}^{\theta_2}\sqrt{\rho(\theta)^2+\rho'(\theta)^2}\,d\theta.$$

:::ex Lunghezza della cardioide $\rho=1+\cos\theta$, $\theta\in[0,2\pi]$
+ $\rho'=-\sin\theta$, quindi $\rho^2+\rho'^2=1+2\cos\theta+\cos^2\theta+\sin^2\theta=2+2\cos\theta$.
+ Con $1+\cos\theta=2\cos^2\frac\theta2$: $\sqrt{2+2\cos\theta}=2\left|\cos\frac\theta2\right|$.
+ Su $[0,2\pi]$ l'angolo $\frac\theta2$ va da 0 a $\pi$: si spezza in $\frac\theta2=\frac\pi2$ per togliere il modulo, e per simmetria $L=2\int_0^\pi2\cos\frac\theta2\,d\theta$.
= $L=4\Big[2\sin\frac\theta2\Big]_0^\pi=8$.
:::

Altri risultati da ricordare: la circonferenza di raggio $R$ è lunga $2\pi R$; un giro di elica $(\cos t,\sin t,t)$ ha $\|\gamma'\|=\sqrt2$ e lunghezza $2\sqrt2\,\pi$.

:::warn
Il modulo sotto radice va tolto con attenzione: $\sqrt{4\cos^2\frac\theta2}=2\left|\cos\frac\theta2\right|$, non $2\cos\frac\theta2$. Dimenticarlo dà lunghezza 0, che è impossibile.
:::

## 6.3 Integrale curvilineo di prima specie

:::def Integrale curvilineo di prima specie [teoria]
Sia $\gamma:[a,b]\to\mathbb R^n$ regolare (o regolare a tratti) e $f$ continua sul sostegno.

$$\int_\gamma f\,ds=\int_a^bf\big(\gamma(t)\big)\,\|\gamma'(t)\|\,dt.$$

$ds=\|\gamma'(t)\|\,dt$ è l'elemento di lunghezza. Come la lunghezza, l'integrale **non dipende** dalla parametrizzazione né dal verso. Con $f=1$ si ritrova $L(\gamma)$.
:::

:::method Calcolare $\int_\gamma f\,ds$
1. Parametrizza il sostegno (tabella in 6.1). Se è fatto di pezzi, parametrizzali uno per uno e somma.
2. Calcola $\gamma'(t)$ e la sua norma.
3. Sostituisci $x(t)$, $y(t)$ dentro $f$, moltiplica per $\|\gamma'(t)\|$ e integra in $t$.
:::

:::ex $\displaystyle\int_\gamma(x+y)\,ds$ sul segmento da $(0,0)$ a $(1,1)$
+ Parametrizzazione: $\gamma(t)=(t,t)$, $t\in[0,1]$, con $\gamma'=(1,1)$ e $\|\gamma'\|=\sqrt2$.
+ Sostituzione: $f(\gamma(t))=2t$.
= $\displaystyle\int_0^12t\cdot\sqrt2\,dt=\sqrt2$.
:::

:::def Massa e baricentro di un filo [teoria]
Un filo con il sostegno di $\gamma$ e densità lineare $\mu\ge0$ ha

$$m=\int_\gamma\mu\,ds,\qquad \bar x=\frac1m\int_\gamma x\,\mu\,ds,\qquad \bar y=\frac1m\int_\gamma y\,\mu\,ds\quad(\text{e }\bar z\text{ nello spazio}).$$
:::

:::ex Baricentro della semicirconferenza omogenea di raggio $R$, $y\ge0$
+ Parametrizzazione: $\gamma(t)=(R\cos t,R\sin t)$, $t\in[0,\pi]$, con $\|\gamma'\|=R$.
+ Massa (densità 1): $m=\pi R$. Per simmetria rispetto all'asse $y$, $\bar x=0$.
+ $\displaystyle\int_\gamma y\,ds=\int_0^\pi R\sin t\cdot R\,dt=2R^2$.
= Baricentro $\left(0,\ \dfrac{2R}{\pi}\right)$: sta più in alto di quello del semidisco pieno, $\frac{4R}{3\pi}$, perché la massa è tutta sul bordo.
:::
