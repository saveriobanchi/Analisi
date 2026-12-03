---
n: 2
title: Derivate e differenziabilità
short: Derivate e differenziale
map: Derivate e differenziale
lead: Derivate parziali e direzionali, gradiente, differenziabilità e piano tangente: che cosa garantisce che cosa, con un controesempio per ogni freccia che manca.
weight: 2.2
family: diff
---

## 2.1 Derivate parziali

L'idea è semplice: si blocca una variabile e si deriva rispetto all'altra, come in Analisi 1.

:::def Derivate parziali
Sia $f:A\subseteq\mathbb R^2\to\mathbb R$ e $(x_0,y_0)$ interno ad $A$.

$$f_x(x_0,y_0)=\lim_{t\to0}\frac{f(x_0+t,y_0)-f(x_0,y_0)}{t},\qquad f_y(x_0,y_0)=\lim_{t\to0}\frac{f(x_0,y_0+t)-f(x_0,y_0)}{t}.$$

Si scrive anche $\frac{\partial f}{\partial x}$, $\frac{\partial f}{\partial y}$. Se esistono entrambe (finite), $f$ si dice **derivabile** in $(x_0,y_0)$ e il vettore $\nabla f(x_0,y_0)=(f_x,f_y)$ è il **gradiente**. In $\mathbb R^n$ è lo stesso, con $n$ derivate.
:::

Nei punti "normali" si usano le regole di derivazione, trattando l'altra variabile come una costante: per $f=x^2y+e^{xy}$ si ha $f_x=2xy+ye^{xy}$ e $f_y=x^2+xe^{xy}$.

Nei punti "speciali" (l'origine di una funzione a tratti, un punto dove si annulla un valore assoluto o l'argomento di una radice) le regole non valgono e si usa **la definizione**.

:::ex $f(x,y)=\sqrt{|xy|}$ nell'origine
+ $f(t,0)=0$ per ogni $t$, quindi $f_x(0,0)=\lim_{t\to0}\frac{0-0}{t}=0$.
+ Allo stesso modo $f(0,t)=0$ dà $f_y(0,0)=0$.
= $\nabla f(0,0)=(0,0)$, anche se la formula $\frac{\partial}{\partial x}\sqrt{|xy|}$ nell'origine non ha senso.
:::

## 2.2 Derivate direzionali e gradiente

Le parziali guardano solo lungo gli assi. La derivata direzionale guarda lungo una direzione qualsiasi.

:::def Derivata direzionale [teoria]
Sia $v$ un versore ($\|v\|=1$) e $x_0$ interno al dominio.

$$\frac{\partial f}{\partial v}(x_0)=\lim_{t\to0}\frac{f(x_0+tv)-f(x_0)}{t}.$$

È la pendenza del grafico quando ci si muove da $x_0$ nella direzione $v$. Le parziali sono i casi $v=(1,0)$ e $v=(0,1)$.
:::

:::thm Formula del gradiente [teoria]
Se $f$ è **differenziabile** in $x_0$ (sezione 2.3), allora per ogni versore $v$

$$\frac{\partial f}{\partial v}(x_0)=\nabla f(x_0)\cdot v.$$
:::

:::ex $f=x^2y$ in $(1,2)$, nella direzione di $(3,4)$
+ Il vettore $(3,4)$ ha norma 5: il versore è $v=(\frac35,\frac45)$.
+ $f$ è un polinomio, quindi differenziabile: si può usare il gradiente. $\nabla f=(2xy,\ x^2)=(4,1)$ in $(1,2)$.
+ $\frac{\partial f}{\partial v}=4\cdot\frac35+1\cdot\frac45$.
= $\frac{\partial f}{\partial v}(1,2)=\frac{16}{5}$.
:::

:::warn
Prima di usare $\nabla f\cdot v$ normalizza la direzione, e controlla che $f$ sia differenziabile. In un punto speciale si usa la definizione.
:::

Dalla formula e da Cauchy–Schwarz, $\nabla f\cdot v=\|\nabla f\|\cos\alpha$, dove $\alpha$ è l'angolo tra $v$ e il gradiente. Da qui il significato geometrico.

:::thm Significato del gradiente [teoria]
Se $f$ è differenziabile in $x_0$ e $\nabla f(x_0)\ne0$:
- $\nabla f$ indica la direzione di **massima crescita**, e la pendenza massima vale $\|\nabla f\|$;
- $-\nabla f$ è la direzione di massima decrescita;
- nelle direzioni perpendicolari a $\nabla f$ la derivata è 0: il gradiente è **perpendicolare alla curva di livello** che passa per $x_0$.
:::

:::fig gradiente
In ogni punto il gradiente è perpendicolare alla curva di livello e punta verso i valori più alti.
:::

## 2.3 Differenziabilità

In una variabile "derivabile" vuol dire che il grafico, ingrandito, diventa una retta. In due variabili il grafico, ingrandito, deve diventare **un piano, in tutte le direzioni insieme**. Le parziali controllano solo due direzioni: per questo da sole non bastano.

:::def Differenziabilità [teoria]
$f$ è differenziabile in $(x_0,y_0)$ se è derivabile e

$$\lim_{(h,k)\to(0,0)}\frac{f(x_0+h,y_0+k)-f(x_0,y_0)-f_x\,h-f_y\,k}{\sqrt{h^2+k^2}}=0,$$

con $f_x$ e $f_y$ calcolate in $(x_0,y_0)$. Il numeratore è l'errore che si commette sostituendo alla funzione il suo piano tangente: deve andare a zero più in fretta della distanza $\sqrt{h^2+k^2}$. La parte lineare $df(x_0,y_0)(h,k)=f_x\,h+f_y\,k$ si chiama **differenziale**. In forma compatta: $f(x_0+h)=f(x_0)+\nabla f(x_0)\cdot h+o(\|h\|)$.
:::

:::thm Conseguenze della differenziabilità
Se $f$ è differenziabile in $x_0$, allora in $x_0$:
- è continua;
- è derivabile, e ha tutte le derivate direzionali con $\frac{\partial f}{\partial v}=\nabla f\cdot v$;
- il grafico ha piano tangente.
:::

Verificare la definizione è faticoso. Per le funzioni "buone" basta un controllo sulle derivate.

:::thm Teorema del differenziale totale [teoria]
Se le derivate parziali esistono in un intorno di $x_0$ e sono continue in $x_0$, allora $f$ è differenziabile in $x_0$. In particolare **ogni funzione di classe $C^1$ è differenziabile**: polinomi, esponenziali, funzioni trigonometriche e loro combinazioni lo sono dove le formule delle derivate hanno senso.
:::

La condizione è sufficiente ma non necessaria: esistono funzioni differenziabili con derivate non continue (sezione 2.4).

:::method Differenziabilità in un punto speciale
1. Se $f$ non è continua nel punto, non è differenziabile: hai finito.
2. Calcola le parziali con la definizione. Se una non esiste, $f$ non è differenziabile.
3. Studia il limite del rapporto $R(h,k)$ della definizione: dimostra che tende a 0 con una stima, oppure trova una direzione lungo cui non tende a 0.
:::

Scorciatoia per il no: se in una direzione $\frac{\partial f}{\partial v}\ne\nabla f\cdot v$, la funzione non è differenziabile.

:::ex $f=\sqrt{|xy|}$: è differenziabile in $(0,0)$?
+ Continuità: $\sqrt{|xy|}\le\frac{r}{\sqrt2}\to0=f(0,0)$. È continua.
+ Parziali: $\nabla f(0,0)=(0,0)$, calcolate in 2.1.
+ Rapporto: $R(h,k)=\dfrac{\sqrt{|hk|}-0-0-0}{\sqrt{h^2+k^2}}$. Lungo $k=h$ vale $\dfrac{|h|}{\sqrt2\,|h|}=\dfrac1{\sqrt2}$, che non tende a 0.
= Continua, derivabile, ma non differenziabile in $(0,0)$.
:::

## 2.4 La mappa delle implicazioni

Molte domande d'esame sono del tipo "se … allora …". La mappa che segue contiene tutte le implicazioni vere. Ogni freccia che manca ha il suo controesempio.

:::fig implicazioni
Si legge seguendo le frecce. La freccia rossa barrata è l'errore più frequente: le derivate parziali, da sole, non garantiscono neppure la continuità.
:::

| Implicazione falsa | Controesempio nell'origine (con $f(0,0)=0$) | Perché |
|---|---|---|
| derivabile $\Rightarrow$ continua | $\dfrac{xy}{x^2+y^2}$ | parziali nulle (è 0 sugli assi), ma su $y=mx$ vale $\frac{m}{1+m^2}$ |
| continua $\Rightarrow$ derivabile | $\sqrt{x^2+y^2}$ | $f(t,0)=\lvert t\rvert$: $f_x(0,0)$ non esiste |
| tutte le direzionali $\Rightarrow$ continua | $\dfrac{x^2y}{x^4+y^2}$ | $\frac{\partial f}{\partial v}=\frac{v_1^2}{v_2}$ (0 se $v_2=0$), ma su $y=x^2$ vale $\frac12$ |
| continua e con tutte le direzionali $\Rightarrow$ differenziabile | $\dfrac{x^2y}{x^2+y^2}$ | $\frac{\partial f}{\partial v}=v_1^2v_2$, mentre $\nabla f\cdot v=0$ |
| differenziabile $\Rightarrow$ $C^1$ | $(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2}}$ | $\lvert f\rvert\le r^2$ dà la differenziabilità, ma $f_x$ oscilla vicino all'origine |

:::warn
"Derivabile" in più variabili vuol dire solo che esistono le parziali. Non implica la continuità, a differenza di Analisi 1. La proprietà forte è la differenziabilità.
:::

## 2.5 Piano tangente

:::def Piano tangente al grafico [teoria]
Se $f$ è differenziabile in $(x_0,y_0)$, il piano tangente al grafico nel punto $(x_0,y_0,f(x_0,y_0))$ è

$$z=f(x_0,y_0)+f_x\,(x-x_0)+f_y\,(y-y_0),$$

con le derivate parziali calcolate in $(x_0,y_0)$. Un vettore normale al grafico in quel punto è $(f_x,\ f_y,\ -1)$, o il suo opposto.
:::

:::method Scrivere il piano tangente
1. Calcola il valore $f(x_0,y_0)$: è la quota del punto di tangenza.
2. Calcola le due parziali e valutale nel punto.
3. Sostituisci nella formula senza sviluppare: ogni pendenza moltiplica la sua differenza.
:::

:::ex $f(x,y)=x^2+xy$ nel punto $(1,1)$
+ Quota: $f(1,1)=1+1=2$.
+ Parziali: $f_x=2x+y=3$, $f_y=x=1$ in $(1,1)$.
+ Formula: $z=2+3(x-1)+1\cdot(y-1)$.
= $z=3x+y-2$.
:::

Il piano tangente è l'approssimazione lineare di $f$ vicino al punto: $f(x,y)\approx f(x_0,y_0)+f_x\,\Delta x+f_y\,\Delta y$.

## 2.6 Il quesito della funzione a tratti

In quasi tutte le prove compare una funzione $f=g(x,y)$ per $(x,y)\ne(0,0)$, con $f(0,0)=a$, e la domanda: è continua? derivabile? differenziabile? Si risponde in tre passi, **in quest'ordine**, fermandosi quando una proprietà fallisce.

:::method Tre passi in ordine
1. **Continuità.** Calcola $\lim_{(0,0)}g$ (capitolo 1) e confrontalo con $a$. Se è diverso o non esiste, $f$ non è continua e quindi non è differenziabile.
2. **Derivabilità.** $f_x(0,0)=\lim_{t\to0}\frac{f(t,0)-a}{t}$ e $f_y(0,0)=\lim_{t\to0}\frac{f(0,t)-a}{t}$. Annota i valori: le opzioni spesso danno il gradiente.
3. **Differenziabilità.** Studia il rapporto $R(h,k)$. Per il sì serve una stima; per il no basta una direzione, di solito $k=h$.
:::

Un aiuto per prevedere l'esito: con $a=0$, sia $d=p-q$ la differenza tra il grado del numeratore e quello del denominatore (dopo aver sostituito gli equivalenti).

| $d=p-q$ | Esito tipico | Esempio |
|---|---|---|
| $d\le0$ | non continua | $\dfrac{(x+y)^2}{x^2+y^2}$ |
| $0<d<1$ | continua, non differenziabile | $\lvert xy\rvert^{1/3}$ |
| $d=1$ | continua e derivabile; differenziabile quasi mai | $\dfrac{x^5}{(x^2+3y^2)^2}$, $\sqrt{\lvert xy\rvert}$ |
| $d>1$ | differenziabile con $\nabla f=0$: basta $\lvert f\rvert\le Cr^d$ | $\dfrac{x^2y^2}{\sqrt{x^2+y^2}}$ |

:::ex $f=\dfrac{x^5}{(x^2+3y^2)^2}$, $f(0,0)=0$
+ Continuità: $|x^5|\le r^5$ e $(x^2+3y^2)^2\ge(x^2+y^2)^2=r^4$, quindi $|f|\le r\to0$. È continua.
+ Parziali: $f(t,0)=\frac{t^5}{t^4}=t$, quindi $f_x(0,0)=1$; $f(0,t)=0$, quindi $f_y(0,0)=0$. $\nabla f(0,0)=(1,0)$.
+ Differenziabilità: lungo $h=k=t$ si ha $f(t,t)=\frac{t^5}{16t^4}=\frac{t}{16}$, mentre il piano dà $1\cdot t$. Il rapporto è $\dfrac{t/16-t}{\sqrt2\,|t|}=\mp\dfrac{15}{16\sqrt2}$, che non tende a 0.
= Continua, derivabile con $\nabla f(0,0)=(1,0)$, non differenziabile.
:::

:::warn
Il valore $a$ conta: se $f(0,0)=a\ne\lim g$, le parziali di solito non esistono, perché $\frac{f(t,0)-a}{t}$ esplode. Se una direzione sembra dare 0 per caso, prova $k=2h$ o $k=-h$.
:::

## 2.7 Funzioni composte, derivate seconde, Schwarz

:::thm Derivata lungo una curva (regola della catena)
Se $f$ è differenziabile e $\gamma(t)=(x(t),y(t))$ è derivabile, la funzione $g(t)=f(\gamma(t))$ è derivabile e

$$g'(t)=\nabla f(\gamma(t))\cdot\gamma'(t),$$

cioè $g'(t)=f_x\,x'(t)+f_y\,y'(t)$, con le derivate di $f$ calcolate nel punto $\gamma(t)$.
:::

:::ex $f=xy$ lungo $\gamma(t)=(t^2,t^3)$
+ $\nabla f=(y,x)=(t^3,t^2)$ sulla curva, e $\gamma'(t)=(2t,3t^2)$.
+ Prodotto scalare: $t^3\cdot2t+t^2\cdot3t^2=5t^4$.
= $g'(t)=5t^4$; controllo diretto: $g(t)=t^5$.
:::

Se $f$ è sempre derivabile, anche le derivate parziali sono funzioni e si possono derivare di nuovo. Le derivate seconde si raccolgono nella matrice Hessiana.

:::def Derivate seconde e matrice Hessiana

$$H_f(x_0)=\begin{pmatrix}f_{xx}&f_{xy}\\ f_{yx}&f_{yy}\end{pmatrix},\qquad f_{xy}=\frac{\partial}{\partial y}\Big(\frac{\partial f}{\partial x}\Big).$$

$f$ è di classe $C^2$ se tutte le derivate seconde esistono e sono continue.
:::

:::thm Teorema di Schwarz [teoria]
Se le derivate miste $f_{xy}$ e $f_{yx}$ esistono in un intorno di $x_0$ e sono continue in $x_0$, allora $f_{xy}(x_0)=f_{yx}(x_0)$. In particolare per $f\in C^2$ la matrice Hessiana è simmetrica.
:::

Senza continuità la tesi può cadere: $f=\dfrac{xy(x^2-y^2)}{x^2+y^2}$, con $f(0,0)=0$, ha $f_{xy}(0,0)=-1$ e $f_{yx}(0,0)=1$.

:::thm Formula di Taylor al secondo ordine
Se $f\in C^2$ in un intorno di $x_0$:

$$f(x_0+h)=f(x_0)+\nabla f(x_0)\cdot h+\tfrac12\,h^{T}H_f(x_0)\,h+o(\|h\|^2).$$

Nei punti in cui $\nabla f=0$ resta solo il termine con l'Hessiana: è il motivo per cui l'Hessiana decide la natura dei punti critici nel capitolo 3.
:::
