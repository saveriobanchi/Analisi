---
n: 5
title: Integrali doppi e tripli
short: Integrali multipli
map: Integrali multipli
lead: Come si riduce un integrale doppio o triplo a integrali in una variabile, come si cambiano le coordinate senza perdere lo Jacobiano, e come le simmetrie fanno risparmiare i conti.
weight: 1.3
family: int
---

## 5.1 Integrale doppio e teorema di Fubini

L'integrale di una variabile misura l'area sotto un grafico. L'integrale doppio misura il **volume sotto una superficie**: si divide il dominio in rettangolini, su ciascuno si costruisce un parallelepipedo alto quanto $f$, e si sommano i volumi. Il limite di queste somme, quando i rettangolini diventano piccoli, è $\iint_Df\,dx\,dy$.

:::thm Proprietà dell'integrale doppio
- Le funzioni continue su un rettangolo (e su un dominio normale) sono integrabili.
- Linearità: $\iint(\alpha f+\beta g)=\alpha\iint f+\beta\iint g$.
- Monotonia: se $f\le g$ allora $\iint_Df\le\iint_Dg$.
- Additività: se $D=D_1\cup D_2$ con intersezione di area nulla, l'integrale su $D$ è la somma degli integrali su $D_1$ e $D_2$.
- L'area di $D$ è $\iint_D1\,dx\,dy$.
:::

:::thm Fubini sui rettangoli
Se $f$ è continua su $R=[a,b]\times[c,d]$:

$$\iint_Rf\,dx\,dy=\int_a^b\left(\int_c^df(x,y)\,dy\right)dx=\int_c^d\left(\int_a^bf(x,y)\,dx\right)dy.$$

Si integra prima rispetto a una variabile tenendo l'altra fissa, poi rispetto alla seconda. Sui rettangoli l'ordine è indifferente.
:::

Se la funzione è un prodotto $f=g(x)\,h(y)$, l'integrale su un rettangolo è il prodotto dei due integrali: $\iint_Rg(x)h(y)=\int_a^bg\cdot\int_c^dh$.

:::ex $\displaystyle\iint_{[0,1]\times[0,2]}xy^2\,dx\,dy$
+ La funzione è un prodotto: $\int_0^1x\,dx\cdot\int_0^2y^2\,dy$.
+ $\int_0^1x\,dx=\frac12$ e $\int_0^2y^2\,dy=\frac83$.
= L'integrale vale $\frac12\cdot\frac83=\frac43$.
:::

## 5.2 Domini normali e scambio dell'ordine

:::def Dominio normale
$D$ è **normale rispetto all'asse $x$** se si scrive

$$D=\{(x,y):\ a\le x\le b,\ \ g_1(x)\le y\le g_2(x)\}$$

con $g_1\le g_2$ continue: ogni retta verticale lo taglia in un segmento, che va dal "pavimento" $g_1(x)$ al "soffitto" $g_2(x)$. È normale rispetto all'asse $y$ se $D=\{c\le y\le d,\ h_1(y)\le x\le h_2(y)\}$: ogni retta orizzontale lo taglia in un segmento.
:::

:::fig normale
A $x$ fissato, $y$ percorre il segmento verticale da $g_1(x)$ a $g_2(x)$. Poi $x$ scorre da $a$ a $b$.
:::

:::thm Formula di riduzione sui domini normali [teoria]
Se $D$ è normale rispetto all'asse $x$ e $f$ è continua su $D$, allora $f$ è integrabile e

$$\iint_Df\,dx\,dy=\int_a^b\left(\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\right)dx.$$

Se $D$ è normale rispetto all'asse $y$: $\displaystyle\iint_Df=\int_c^d\left(\int_{h_1(y)}^{h_2(y)}f(x,y)\,dx\right)dy$.
:::

:::method Impostare un integrale doppio
1. Disegna il dominio e trova i punti in cui le curve di bordo si incontrano.
2. Scegli l'ordine: rette verticali (normale rispetto a $x$) o orizzontali (normale rispetto a $y$). Preferisci quello che non spezza il dominio e che dà primitive calcolabili.
3. Scrivi gli estremi: quelli esterni sono numeri, quelli interni dipendono dalla variabile esterna.
4. Calcola l'integrale interno tenendo ferma la variabile esterna, poi quello esterno.
:::

A volte l'integrale interno non ha una primitiva elementare. Allora si **scambia l'ordine**: si ridescrive lo stesso dominio come normale rispetto all'altro asse.

:::ex $\displaystyle\int_0^1\left(\int_x^1e^{y^2}\,dy\right)dx$
+ $e^{y^2}$ non ha primitiva elementare: in quest'ordine non si va avanti.
+ Il dominio è $\{0\le x\le1,\ x\le y\le1\}$: il triangolo di vertici $(0,0)$, $(0,1)$, $(1,1)$.
+ Rispetto all'asse $y$ lo stesso triangolo è $\{0\le y\le1,\ 0\le x\le y\}$.
+ Nuovo ordine: $\displaystyle\int_0^1\left(\int_0^ye^{y^2}\,dx\right)dy=\int_0^1y\,e^{y^2}\,dy=\Big[\tfrac12e^{y^2}\Big]_0^1$.
= L'integrale vale $\dfrac{e-1}{2}$.
:::

## 5.3 Cambio di variabili e coordinate polari

:::thm Cambiamento di variabili [teoria]
Sia $\Phi:D'\to D$, $(u,v)\mapsto(x,y)$, biiettiva e di classe $C^1$, con $\det J_\Phi\ne0$ in $D'$ (salvo insiemi di area nulla), e sia $f$ continua su $D$. Allora

$$\iint_Df(x,y)\,dx\,dy=\iint_{D'}f\big(\Phi(u,v)\big)\,\big|\det J_\Phi(u,v)\big|\,du\,dv.$$

Il fattore $|\det J_\Phi|$ corregge la deformazione delle aree. In coordinate polari $dx\,dy=\rho\,d\rho\,d\theta$ (sezione 4.3).
:::

:::method Quando e come usare le polari
1. Usale se il dominio è un disco, una corona o un settore, oppure se la funzione contiene $x^2+y^2$.
2. Descrivi il dominio con disuguaglianze su $\rho$ e $\theta$ (tabella in 4.3).
3. Sostituisci $x=\rho\cos\theta$, $y=\rho\sin\theta$ nella funzione e **moltiplica per $\rho$**.
4. Integra: se gli estremi sono costanti e la funzione si separa, l'integrale è un prodotto.
:::

:::ex $\displaystyle\iint_{x^2+y^2\le R^2}e^{-(x^2+y^2)}\,dx\,dy$
+ Disco e $x^2+y^2$ nella funzione: polari, con $0\le\rho\le R$, $0\le\theta\le2\pi$.
+ La funzione diventa $e^{-\rho^2}$, e si moltiplica per $\rho$: $\displaystyle\int_0^{2\pi}d\theta\int_0^Re^{-\rho^2}\rho\,d\rho$.
+ $\int_0^Re^{-\rho^2}\rho\,d\rho=\Big[-\tfrac12e^{-\rho^2}\Big]_0^R=\tfrac12\big(1-e^{-R^2}\big)$.
= L'integrale vale $\pi\big(1-e^{-R^2}\big)$.
:::

Con le coordinate ellittiche ($|\det J|=ab\rho$) l'area dell'ellisse è $\int_0^{2\pi}\!\int_0^1ab\rho\,d\rho\,d\theta=\pi ab$.

Per un cambio lineare, come $u=x+y$, $v=x-y$, è più comodo calcolare la jacobiana della trasformazione inversa $(x,y)\mapsto(u,v)$ e usare $|\det J_\Phi|=\dfrac{1}{|\det J_{\Phi^{-1}}|}$: qui $\det J_{\Phi^{-1}}=-2$, quindi $dx\,dy=\frac12\,du\,dv$.

## 5.4 Integrali tripli: per fili e per strati

L'integrale triplo $\iiint_Ef\,dx\,dy\,dz$ si costruisce come quello doppio, con parallelepipedi al posto dei rettangoli. Se $f=1$ dà il **volume** di $E$; se $f$ è una densità, dà la massa. Si riduce in due modi.

:::thm Integrazione per fili e per strati [teoria]
**Per fili.** Se $E=\{(x,y)\in D,\ \ g_1(x,y)\le z\le g_2(x,y)\}$:

$$\iiint_Ef\,dx\,dy\,dz=\iint_D\left(\int_{g_1(x,y)}^{g_2(x,y)}f\,dz\right)dx\,dy.$$

Si integra prima lungo ogni filo verticale, dal pavimento al soffitto, poi sull'ombra $D$ del solido sul piano $xy$.

**Per strati.** Se $E=\{a\le z\le b,\ \ (x,y)\in E_z\}$, dove $E_z$ è la sezione del solido alla quota $z$:

$$\iiint_Ef\,dx\,dy\,dz=\int_a^b\left(\iint_{E_z}f\,dx\,dy\right)dz.$$

Conviene quando $f$ dipende solo da $z$ e l'area delle sezioni è nota: allora l'integrale interno è $f(z)\cdot\text{Area}(E_z)$.
:::

:::fig strati
Il solido tra il paraboloide e il piano $z=1$. A quota $z$ la sezione è un disco di raggio $\sqrt z$; sopra il punto $(x,y)$ il filo va da $z=x^2+y^2$ a $z=1$.
:::

:::ex $\displaystyle\iiint_Ez\,dx\,dy\,dz$ con $E=\{x^2+y^2\le z\le1\}$, nei due modi
+ Per strati: per $z\in[0,1]$ la sezione $E_z$ è il disco $x^2+y^2\le z$, di area $\pi z$. L'integrale è $\int_0^1z\cdot\pi z\,dz=\frac\pi3$.
+ Per fili: l'ombra è il disco unitario e il filo va da $\rho^2$ a 1, quindi $\int_{\rho^2}^1z\,dz=\frac{1-\rho^4}{2}$.
+ Poi in polari: $\displaystyle\int_0^{2\pi}\!\int_0^1\frac{1-\rho^4}{2}\,\rho\,d\rho\,d\theta=2\pi\cdot\frac12\left(\frac12-\frac16\right)=\frac\pi3$.
= In entrambi i modi l'integrale vale $\dfrac\pi3$.
:::

## 5.5 Cilindriche e sferiche negli integrali tripli

Il cambio di variabili funziona come nel piano, con il valore assoluto dello Jacobiano:

$$\text{cilindriche: } dx\,dy\,dz=\rho\,d\rho\,d\theta\,dz,\qquad \text{sferiche: } dx\,dy\,dz=r^2\sin\varphi\,dr\,d\varphi\,d\theta.$$

| Il solido è | Coordinate | Motivo |
|---|---|---|
| un cilindro, o compreso tra superfici che dipendono da $x^2+y^2$ (paraboloidi, coni) | cilindriche | le sezioni orizzontali sono dischi o corone |
| una palla, una calotta, una parte di sfera | sferiche | il bordo è $r=R$ |
| un solido con sezioni di area nota e $f=f(z)$ | per strati | l'integrale interno è un'area |

:::ex Volume della palla di raggio $R$
+ In sferiche la palla è $0\le r\le R$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$, e $f=1$.
+ Estremi costanti, funzione a variabili separate: $\displaystyle\int_0^{2\pi}d\theta\int_0^\pi\sin\varphi\,d\varphi\int_0^Rr^2\,dr=2\pi\cdot2\cdot\frac{R^3}{3}$.
= Volume $\dfrac43\pi R^3$.
:::

## 5.6 Simmetrie, masse e baricentri

:::thm Simmetrie
Se $D$ è simmetrico rispetto all'asse $y$ (cioè $(x,y)\in D\Rightarrow(-x,y)\in D$) e $f$ è dispari in $x$ ($f(-x,y)=-f(x,y)$), allora $\iint_Df=0$. Se invece $f$ è pari in $x$, l'integrale è il doppio di quello sulla metà con $x\ge0$. Lo stesso vale scambiando i ruoli delle variabili, e in tre dimensioni.
:::

Per esempio $\iint_{x^2+y^2\le1}\big(x^3+xy^2\big)\,dx\,dy=0$ senza fare conti: il disco è simmetrico e la funzione è dispari in $x$.

:::def Massa e baricentro [teoria]
Una lamina che occupa $D$ con densità superficiale $\mu(x,y)\ge0$ ha

$$m=\iint_D\mu\,dx\,dy,\qquad \bar x=\frac1m\iint_Dx\,\mu\,dx\,dy,\qquad \bar y=\frac1m\iint_Dy\,\mu\,dx\,dy.$$

Per un solido $E$ con densità $\mu(x,y,z)$ si usano gli integrali tripli, con anche $\bar z$. Se la densità è costante (corpo omogeneo), il baricentro dipende solo dalla forma.
:::

:::ex Baricentro del semidisco omogeneo $x^2+y^2\le R^2$, $y\ge0$
+ Simmetria: il semidisco è simmetrico rispetto all'asse $y$ e $x$ è dispari, quindi $\bar x=0$.
+ Area: $m=\frac{\pi R^2}{2}$ (densità 1).
+ In polari: $\displaystyle\iint_Dy=\int_0^\pi\!\int_0^R\rho\sin\theta\cdot\rho\,d\rho\,d\theta=\frac{R^3}{3}\cdot2$.
+ $\bar y=\dfrac{2R^3/3}{\pi R^2/2}$.
= Il baricentro è $\left(0,\ \dfrac{4R}{3\pi}\right)$.
:::

:::warn
Le simmetrie richiedono due condizioni insieme: dominio simmetrico **e** funzione dispari (o pari) rispetto alla stessa variabile. E la densità va moltiplicata dentro gli integrali di $\bar x$, $\bar y$, non solo nella massa.
:::
