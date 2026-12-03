---
n: 10
title: Serie numeriche e serie di potenze
short: Serie
map: Serie numeriche e di potenze
lead: Che cosa vuol dire sommare infiniti numeri, quali criteri decidono la convergenza, e come le serie di potenze rappresentano le funzioni.
weight: 1.8
family: ser
---

## 10.1 Serie numeriche e condizione necessaria

:::def Serie e somme parziali
Data una successione $(a_n)$, la **serie** $\sum_{n=0}^{\infty}a_n$ è la successione delle **somme parziali** $S_N=a_0+a_1+\dots+a_N$. La serie
- **converge** se $S_N$ ha limite finito $S$, che si chiama somma della serie;
- **diverge** se $S_N\to+\infty$ oppure $-\infty$;
- è **indeterminata** (irregolare) se $S_N$ non ha limite.

Il **carattere** della serie è quale di questi tre casi si verifica. Non cambia se si modificano o si tolgono un numero finito di termini (cambia la somma, non il carattere).
:::

:::thm Condizione necessaria [teoria]
Se $\sum a_n$ converge, allora $a_n\to0$.
:::

Perché: $a_N=S_N-S_{N-1}\to S-S=0$. Si usa al contrario: **se $a_n$ non tende a 0, la serie non converge**. Non è sufficiente: la serie armonica $\sum\frac1n$ ha termini che tendono a 0 ma diverge.

Le serie di riferimento, da conoscere a memoria:

| Serie | Carattere | Somma |
|---|---|---|
| geometrica $\sum_{n\ge0}q^n$ | converge se $\lvert q\rvert<1$; diverge se $q\ge1$; indeterminata se $q\le-1$ | $\dfrac{1}{1-q}$ per $\lvert q\rvert<1$ |
| di Mengoli $\sum_{n\ge1}\dfrac{1}{n(n+1)}$ | converge (telescopica) | 1 |
| armonica generalizzata $\sum_{n\ge1}\dfrac{1}{n^p}$ | converge se $p>1$, diverge se $p\le1$ | non elementare |

:::ex Somma di una telescopica: $\sum_{n\ge1}\dfrac{1}{n(n+1)}$
+ Scomponi: $\frac{1}{n(n+1)}=\frac1n-\frac1{n+1}$.
+ Nella somma parziale i termini si cancellano a catena: $S_N=\left(1-\frac12\right)+\left(\frac12-\frac13\right)+\dots+\left(\frac1N-\frac1{N+1}\right)=1-\frac1{N+1}$.
= $S_N\to1$: la serie converge e la sua somma è 1.
:::

Se la geometrica parte da $n=k$, la somma è $\dfrac{q^k}{1-q}$: primo termine diviso $1-q$.

## 10.2 Serie a termini positivi: i criteri

Se $a_n\ge0$, le somme parziali crescono: la serie converge oppure diverge a $+\infty$, **non è mai indeterminata**. I criteri seguenti valgono per serie a termini non negativi (almeno da un certo punto in poi).

:::thm Criteri di convergenza [teoria]
- **Confronto.** Se $0\le a_n\le b_n$ e $\sum b_n$ converge, converge anche $\sum a_n$. Se $\sum a_n$ diverge, diverge anche $\sum b_n$.
- **Confronto asintotico.** Se $a_n,b_n>0$ e $\dfrac{a_n}{b_n}\to\ell\in(0,+\infty)$, le due serie hanno lo stesso carattere. In pratica: $a_n\sim b_n$.
- **Rapporto.** Se $\dfrac{a_{n+1}}{a_n}\to\ell$: per $\ell<1$ la serie converge, per $\ell>1$ diverge, per $\ell=1$ il criterio non decide.
- **Radice.** Se $\sqrt[n]{a_n}\to\ell$: stesse conclusioni del rapporto.
:::

:::method Scegliere il criterio
1. Controlla la condizione necessaria: se $a_n\not\to0$, la serie diverge.
2. Frazioni di polinomi, radici, logaritmi, funzioni di $\frac1n$: confronto asintotico con $\frac1{n^p}$, usando gli equivalenti ($\sin\frac1n\sim\frac1n$, $1-\cos\frac1n\sim\frac{1}{2n^2}$, $\ln(1+\frac1n)\sim\frac1n$).
3. Fattoriali ed esponenziali: rapporto.
4. Potenze con esponente $n$, come $\left(\frac{n}{2n+1}\right)^n$: radice.
:::

| Serie | Criterio | Conclusione |
|---|---|---|
| $\sum\dfrac{n}{2^n}$ | rapporto: $\dfrac{n+1}{2n}\to\dfrac12<1$ | converge |
| $\sum\dfrac{n+1}{n^3+2}$ | asintotico: $\sim\dfrac1{n^2}$, $p=2>1$ | converge |
| $\sum\sin\dfrac1n$ | asintotico: $\sim\dfrac1n$, $p=1$ | diverge |
| $\sum\left(\dfrac{n}{2n+1}\right)^n$ | radice: $\dfrac{n}{2n+1}\to\dfrac12<1$ | converge |
| $\sum\dfrac{n!}{n^n}$ | rapporto: $\left(\dfrac{n}{n+1}\right)^n\to\dfrac1e<1$ | converge |

:::warn
Rapporto e radice con limite 1 non dicono niente: per $\frac1n$ (diverge) e $\frac1{n^2}$ (converge) il limite è 1 in entrambi i casi. Allora si torna al confronto.
:::

## 10.3 Convergenza assoluta e criterio di Leibniz

Se i termini cambiano segno, i criteri di 10.2 non si applicano direttamente. Si usano due strumenti.

:::thm Convergenza assoluta [teoria]
Se $\sum|a_n|$ converge, allora converge anche $\sum a_n$ (si dice che converge **assolutamente**). Il viceversa è falso.
:::

Siccome $\sum|a_n|$ è a termini positivi, si studia con i criteri di 10.2. Per esempio $\sum\frac{\sin n}{n^2}$ converge assolutamente perché $\left|\frac{\sin n}{n^2}\right|\le\frac{1}{n^2}$.

:::thm Criterio di Leibniz [teoria]
Sia $b_n\ge0$ una successione **decrescente** e **infinitesima**. Allora la serie a segni alterni $\sum_{n\ge0}(-1)^nb_n$ converge. Inoltre, detta $S$ la somma, l'errore commesso fermandosi alla somma parziale $S_N$ è al massimo il primo termine trascurato:

$$|S-S_N|\le b_{N+1}.$$
:::

:::ex $\sum_{n\ge1}\dfrac{(-1)^n}{n}$
+ Assoluta: $\sum\frac1n$ è l'armonica, diverge. Non converge assolutamente.
+ Leibniz: $b_n=\frac1n$ è positiva, decrescente e tende a 0. La serie converge.
= Converge, ma solo **semplicemente** (non assolutamente). La sua somma è $-\ln2$.
:::

:::method Serie con termini di segno variabile
1. Condizione necessaria: se $a_n\not\to0$, non converge.
2. Studia $\sum|a_n|$ con i criteri di 10.2. Se converge, la serie converge assolutamente.
3. Se $\sum|a_n|$ diverge e la serie è a segni alterni, prova Leibniz: verifica che $b_n$ sia decrescente (anche solo da un certo $n$ in poi) e infinitesima.
:::

## 10.4 Serie di potenze: raggio e insieme di convergenza

Una serie di potenze è $\sum_{n\ge0}a_n(x-x_0)^n$: un "polinomio infinito" centrato in $x_0$. Per ogni $x$ fissato è una serie numerica.

:::thm Raggio di convergenza [teoria]
Per ogni serie di potenze esiste $R\in[0,+\infty]$, il **raggio di convergenza**, tale che la serie
- converge assolutamente per $|x-x_0|<R$;
- non converge per $|x-x_0|>R$.

Negli estremi $x=x_0\pm R$ può succedere di tutto: vanno studiati a parte. Se $\left|\dfrac{a_{n+1}}{a_n}\right|\to\ell$ oppure $\sqrt[n]{|a_n|}\to\ell$, allora $R=\dfrac1\ell$ (con $R=+\infty$ se $\ell=0$, $R=0$ se $\ell=+\infty$).
:::

:::method Trovare l'insieme di convergenza
1. Individua il centro $x_0$ e i coefficienti $a_n$.
2. Calcola $R$ con il rapporto o la radice sui $|a_n|$.
3. Studia i due estremi sostituendo $x=x_0+R$ e $x=x_0-R$: ottieni due serie numeriche.
4. Scrivi l'insieme: l'intervallo aperto, più gli estremi in cui la serie converge.
:::

:::ex $\sum_{n\ge1}\dfrac{(x-2)^n}{n\,3^n}$
+ Centro $x_0=2$, coefficienti $a_n=\frac{1}{n\,3^n}$.
+ Raggio: $\left|\frac{a_{n+1}}{a_n}\right|=\frac{n\,3^n}{(n+1)3^{n+1}}=\frac{n}{3(n+1)}\to\frac13$, quindi $R=3$: converge per $-1<x<5$.
+ $x=5$: $\sum\frac{3^n}{n\,3^n}=\sum\frac1n$, armonica, diverge.
+ $x=-1$: $\sum\frac{(-3)^n}{n\,3^n}=\sum\frac{(-1)^n}{n}$, converge per Leibniz.
= Insieme di convergenza $[-1,\ 5)$.
:::

:::fig intervallo
Dentro l'intervallo la convergenza è assoluta; negli estremi decide lo studio diretto.
:::

Se compaiono solo alcune potenze, come in $\sum\frac{x^{2n}}{4^n}$, conviene applicare il rapporto direttamente ai termini con la $x$: $\frac{x^2}{4}<1$ dà $|x|<2$.

:::thm Derivazione e integrazione termine a termine [teoria]
Dentro l'intervallo $(x_0-R,\ x_0+R)$ la somma $f(x)=\sum a_n(x-x_0)^n$ è derivabile infinite volte, e

$$f'(x)=\sum_{n\ge1}n\,a_n(x-x_0)^{n-1},\qquad \int_{x_0}^xf(t)\,dt=\sum_{n\ge0}\frac{a_n}{n+1}(x-x_0)^{n+1}.$$

Le serie derivata e integrata hanno **lo stesso raggio** $R$; il comportamento negli estremi può cambiare.
:::

Esempio: da $\sum_{n\ge0}x^n=\frac1{1-x}$ per $|x|<1$, derivando si ottiene $\sum_{n\ge1}n\,x^{n-1}=\frac{1}{(1-x)^2}$ e integrando $\sum_{n\ge0}\frac{x^{n+1}}{n+1}=-\ln(1-x)$.

## 10.5 Serie di Taylor e sviluppi notevoli

:::def Serie di Taylor [teoria]
Se $f$ ha derivate di ogni ordine in un intorno di $x_0$, la sua serie di Taylor è

$$\sum_{n\ge0}\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n.$$

$f$ è **sviluppabile** in serie di Taylor in $x_0$ se la serie converge a $f$ in un intorno di $x_0$. Non è automatico: $f(x)=e^{-1/x^2}$ (con $f(0)=0$) ha tutte le derivate nulle in 0, quindi la sua serie di Taylor è nulla, ma $f$ non lo è.
:::

Viceversa, se $f(x)=\sum a_n(x-x_0)^n$, allora $a_n=\dfrac{f^{(n)}(x_0)}{n!}$: dai coefficienti si leggono le derivate, $f^{(n)}(x_0)=n!\,a_n$.

| Funzione | Sviluppo in $x_0=0$ | Dove vale |
|---|---|---|
| $e^x$ | $\sum_{n\ge0}\dfrac{x^n}{n!}$ | tutto $\mathbb R$ |
| $\sin x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n+1}}{(2n+1)!}$ | tutto $\mathbb R$ |
| $\cos x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n}}{(2n)!}$ | tutto $\mathbb R$ |
| $\dfrac{1}{1-x}$ | $\sum_{n\ge0}x^n$ | $-1<x<1$ |
| $\ln(1+x)$ | $\sum_{n\ge1}(-1)^{n+1}\dfrac{x^n}{n}$ | $-1<x\le1$ |
| $\arctan x$ | $\sum_{n\ge0}(-1)^n\dfrac{x^{2n+1}}{2n+1}$ | $-1\le x\le1$ |
| $(1+x)^\alpha$ | $\sum_{n\ge0}\binom{\alpha}{n}x^n$ | $-1<x<1$ |

Gli sviluppi si combinano: si sostituisce (per $e^{-x^2}$ si mette $-x^2$ al posto di $x$), si moltiplica per una potenza, si deriva o si integra termine a termine.

:::ex Derivata settima in 0 di $f(x)=x\,e^{x^2}$
+ Sostituisci $x^2$ nello sviluppo dell'esponenziale: $e^{x^2}=\sum_{n\ge0}\frac{x^{2n}}{n!}$.
+ Moltiplica per $x$: $f(x)=\sum_{n\ge0}\frac{x^{2n+1}}{n!}$.
+ Il termine con $x^7$ ha $2n+1=7$, cioè $n=3$: coefficiente $a_7=\frac{1}{3!}=\frac16$.
= $f^{(7)}(0)=7!\cdot a_7=\dfrac{5040}{6}=840$.
:::

Gli sviluppi servono anche a sommare serie numeriche: $\sum_{n\ge0}\frac{1}{n!}=e$ (sviluppo di $e^x$ in $x=1$), $\sum_{n\ge0}\frac{(-1)^n}{2n+1}=\frac\pi4$ (sviluppo dell'arcotangente in $x=1$), $\sum_{n\ge1}\frac{(-1)^{n+1}}{n}=\ln2$.

:::warn
Ogni sviluppo vale solo nel suo intervallo: $\ln(1+x)=\sum(-1)^{n+1}\frac{x^n}{n}$ per $x=2$ è falso, perché la serie non converge.
:::
