---
n: 5
title: Integrali doppi e tripli
short: Integrali multipli
map: Integrali multipli
lead: Come si riduce un integrale doppio o triplo a integrali in una variabile, come si sceglie l'ordine, come si cambiano le coordinate senza perdere lo Jacobiano, e come le simmetrie fanno risparmiare i conti.
weight: 1.6
family: int
---

## 5.1 Integrale doppio e teorema di Fubini

L'integrale di una variabile misura l'area sotto un grafico. L'integrale doppio misura il **volume sotto una superficie**. La costruzione è la stessa: si divide il dominio in rettangolini, su ciascuno si costruisce un parallelepipedo alto quanto $f$, si sommano i volumi, e si passa al limite facendo diventare i rettangolini sempre più piccoli. Il risultato si scrive $\iint_Df\,dx\,dy$. Con $f=1$ si ottiene l'area di $D$; se $f$ è una densità superficiale si ottiene una massa.

L'integrale doppio ha le proprietà che ti aspetti. Le funzioni continue su un rettangolo, o su un dominio normale come quelli della prossima sezione, sono integrabili. L'integrale è lineare, $\iint(\alpha f+\beta g)=\alpha\iint f+\beta\iint g$; è monotono, cioè se $f\le g$ allora $\iint_Df\le\iint_Dg$; è additivo rispetto al dominio, cioè se $D$ è l'unione di due pezzi che si toccano solo lungo una curva, l'integrale su $D$ è la somma dei due integrali.

Per calcolarlo non si usa mai la definizione: lo si riduce a due integrali di una variabile, uno dentro l'altro.

:::thm Teorema di Fubini sul rettangolo
Se $f$ è continua su $R=[a,b]\times[c,d]$, allora

$$\iint_Rf\,dx\,dy=\int_a^b\left(\int_c^df(x,y)\,dy\right)dx=\int_c^d\left(\int_a^bf(x,y)\,dx\right)dy.$$
:::

L'idea è tagliare il solido a fette. Fissato $x$, l'integrale interno $\int_c^df(x,y)\,dy$ è l'area della fetta verticale del solido sopra il segmento $\{x\}\times[c,d]$; integrando le aree delle fette in $x$ si ottiene il volume. Si può affettare anche nell'altro verso, e sul rettangolo l'ordine è indifferente. Quando la funzione è un prodotto $f=g(x)\,h(y)$ c'è una semplificazione ulteriore: l'integrale sul rettangolo è il prodotto dei due integrali, $\int_a^bg\,dx\cdot\int_c^dh\,dy$. Per esempio $\iint_{[0,1]\times[0,2]}xy^2\,dx\,dy=\int_0^1x\,dx\cdot\int_0^2y^2\,dy=\frac12\cdot\frac83=\frac43$.

## 5.2 Domini normali e scambio dell'ordine

I domini d'esame non sono rettangoli, ma quasi sempre sono **normali**, cioè si possono descrivere con un intervallo fisso per una variabile e due curve per l'altra.

:::def Dominio normale
$D$ è normale rispetto all'asse $x$ se si scrive

$$D=\{(x,y):\ a\le x\le b,\ \ g_1(x)\le y\le g_2(x)\}$$

con $g_1\le g_2$ continue: ogni retta verticale lo taglia in un segmento che va dal «pavimento» $g_1(x)$ al «soffitto» $g_2(x)$. È normale rispetto all'asse $y$ se $D=\{c\le y\le d,\ h_1(y)\le x\le h_2(y)\}$: ogni retta orizzontale lo taglia in un segmento.
:::

:::fig normale
A $x$ fissato, $y$ percorre il segmento verticale da $g_1(x)$ a $g_2(x)$. Poi $x$ scorre da $a$ a $b$.
:::

Su un dominio normale Fubini continua a valere: si integra prima lungo il segmento, con estremi che dipendono dall'altra variabile, e poi lungo l'intervallo fisso.

:::thm Formula di riduzione sui domini normali [teoria]
Se $D$ è normale rispetto all'asse $x$ e $f$ è continua su $D$, allora $f$ è integrabile su $D$ e

$$\iint_Df\,dx\,dy=\int_a^b\left(\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\right)dx.$$

Se $D$ è normale rispetto all'asse $y$, $\displaystyle\iint_Df\,dx\,dy=\int_c^d\left(\int_{h_1(y)}^{h_2(y)}f(x,y)\,dx\right)dy$.
:::

La regola d'oro: gli estremi dell'integrale esterno sono **numeri**, quelli dell'integrale interno possono dipendere solo dalla variabile esterna. Un integrale scritto come $\int_0^x\!\int_0^1\dots$ con la $x$ fuori non ha senso. Per scrivere gli estremi si disegna il dominio, si sceglie quale variabile far scorrere fuori, e per un valore generico di quella variabile si legge da dove a dove va l'altra. Per il triangolo con vertici $(0,0)$, $(1,0)$, $(1,1)$, per esempio, si può far scorrere $x\in[0,1]$ con $0\le y\le x$, oppure $y\in[0,1]$ con $y\le x\le1$. Se il dominio non è normale in nessuno dei due versi, lo si divide in pezzi che lo sono e si sommano gli integrali.

Il motivo per cui conviene saper descrivere il dominio nei due modi è lo **scambio dell'ordine di integrazione**. A volte l'integrale interno, nell'ordine dato, non ha una primitiva elementare, mentre nell'altro ordine il conto è immediato. Si riscrive il dominio leggendolo nell'altro verso, e si integra nell'ordine opposto: il valore non cambia.

:::ex $\displaystyle\int_0^1\!\int_y^1e^{x^2}\,dx\,dy$
Nell'ordine dato bisognerebbe integrare $e^{x^2}$ in $x$, che non ha primitiva elementare. Il dominio è $0\le y\le1$, $y\le x\le1$: il triangolo con vertici $(0,0)$, $(1,0)$, $(1,1)$. Letto con $x$ esterno, è $0\le x\le1$, $0\le y\le x$. Quindi l'integrale è $\int_0^1\big(\int_0^xe^{x^2}dy\big)dx=\int_0^1xe^{x^2}dx=\Big[\tfrac12e^{x^2}\Big]_0^1=\frac{e-1}{2}$.
:::

Nei quesiti di scambio dell'ordine le opzioni propongono quasi sempre quattro riscritture dello stesso integrale con estremi diversi: l'unico modo sicuro è disegnare il dominio originale e rileggerlo.

## 5.3 Cambio di variabili e coordinate polari

Quando il dominio è un disco, una corona o un settore, le coordinate cartesiane complicano gli estremi, e conviene cambiare variabili. Il cambio funziona come la sostituzione in una variabile, con lo Jacobiano al posto della derivata.

:::thm Cambiamento di variabili [teoria]
Sia $\Phi:D'\to D$, $(u,v)\mapsto(x,y)$, biiettiva e di classe $C^1$, con $\det J_\Phi\neq0$ in $D'$ salvo un insieme di area nulla, e sia $f$ continua su $D$. Allora

$$\iint_Df(x,y)\,dx\,dy=\iint_{D'}f\big(\Phi(u,v)\big)\,\big|\det J_\Phi(u,v)\big|\,du\,dv.$$

In coordinate polari $|\det J|=\rho$, quindi $dx\,dy=\rho\,d\rho\,d\theta$.
:::

Il fattore $|\det J_\Phi|$ corregge la deformazione delle aree: come abbiamo visto in 4.1, il cambio di coordinate trasforma un rettangolino $du\,dv$ in una figura di area circa $|\det J_\Phi|\,du\,dv$. Il valore assoluto serve perché le aree sono positive, anche se la trasformazione inverte l'orientamento.

Le polari si usano quando il dominio è fatto di cerchi e raggi, oppure quando la funzione contiene $x^2+y^2$. Il procedimento è sempre lo stesso: si descrive il dominio con disuguaglianze su $\rho$ e $\theta$ (gli esempi sono in 4.3), si sostituisce $x=\rho\cos\theta$, $y=\rho\sin\theta$ nella funzione, si **moltiplica per $\rho$**, e si integra. Se gli estremi sono costanti e la funzione si separa in un fattore in $\rho$ per uno in $\theta$, l'integrale è un prodotto.

:::ex $\displaystyle\iint_{x^2+y^2\le R^2}e^{-(x^2+y^2)}\,dx\,dy$
Il dominio è un disco e la funzione dipende da $x^2+y^2=\rho^2$: polari, con $0\le\rho\le R$ e $0\le\theta\le2\pi$. L'integrale diventa $\int_0^{2\pi}d\theta\int_0^Re^{-\rho^2}\rho\,d\rho$. Il fattore $\rho$ è proprio quello che rende l'integrale calcolabile: $\int_0^Re^{-\rho^2}\rho\,d\rho=\big[-\frac12e^{-\rho^2}\big]_0^R=\frac12(1-e^{-R^2})$. Il risultato è $\pi(1-e^{-R^2})$.
:::

Con le coordinate ellittiche, dove $|\det J|=ab\rho$, si ottiene in una riga l'area dell'ellisse: $\int_0^{2\pi}\!\int_0^1ab\rho\,d\rho\,d\theta=\pi ab$. Per un cambio lineare, come $u=x+y$, $v=x-y$, è più comodo calcolare la jacobiana della trasformazione inversa $(x,y)\mapsto(u,v)$ e usare il fatto che i due Jacobiani sono uno il reciproco dell'altro: qui $\det\frac{\partial(u,v)}{\partial(x,y)}=-2$, quindi $dx\,dy=\frac12\,du\,dv$.

## 5.4 Integrali tripli: per fili e per strati

L'integrale triplo $\iiint_Ef\,dx\,dy\,dz$ si costruisce come quello doppio, con piccoli parallelepipedi al posto dei rettangoli. Con $f=1$ dà il volume di $E$, con una densità dà una massa. Anche qui lo si riduce a integrali più semplici, e ci sono due modi di affettare il solido.

:::thm Integrazione per fili e per strati [teoria]
**Per fili.** Se $E=\{(x,y)\in D,\ \ g_1(x,y)\le z\le g_2(x,y)\}$, allora

$$\iiint_Ef\,dx\,dy\,dz=\iint_D\left(\int_{g_1(x,y)}^{g_2(x,y)}f\,dz\right)dx\,dy.$$

**Per strati.** Se $E=\{a\le z\le b,\ \ (x,y)\in E_z\}$, dove $E_z$ è la sezione del solido alla quota $z$, allora

$$\iiint_Ef\,dx\,dy\,dz=\int_a^b\left(\iint_{E_z}f\,dx\,dy\right)dz.$$
:::

Per fili si guarda il solido dall'alto: $D$ è la sua ombra sul piano $xy$, e sopra ogni punto dell'ombra c'è un filo verticale che va dal pavimento $g_1$ al soffitto $g_2$. Si integra prima lungo il filo, poi sull'ombra (spesso in polari). Per strati si taglia il solido con piani orizzontali: alla quota $z$ la sezione è una figura piana $E_z$, si integra su di essa e poi si fa scorrere $z$. Gli strati convengono soprattutto quando $f$ dipende solo da $z$ e l'area delle sezioni è nota, perché allora l'integrale interno è semplicemente $f(z)\cdot\text{Area}(E_z)$.

:::fig strati
Il solido tra il paraboloide e il piano $z=1$. A quota $z$ la sezione è un disco di raggio $\sqrt z$; sopra il punto $(x,y)$ il filo va da $z=x^2+y^2$ a $z=1$.
:::

:::ex $\displaystyle\iiint_Ez\,dx\,dy\,dz$ con $E=\{x^2+y^2\le z\le1\}$, nei due modi
Per strati: per $z\in[0,1]$ la sezione è il disco $x^2+y^2\le z$, di area $\pi z$, quindi l'integrale è $\int_0^1z\cdot\pi z\,dz=\frac\pi3$. Per fili: l'ombra è il disco unitario e sopra il punto a distanza $\rho$ il filo va da $\rho^2$ a 1, quindi l'integrale interno è $\int_{\rho^2}^1z\,dz=\frac{1-\rho^4}{2}$; in polari $\int_0^{2\pi}\!\int_0^1\frac{1-\rho^4}{2}\,\rho\,d\rho\,d\theta=2\pi\cdot\frac12\big(\frac12-\frac16\big)=\frac\pi3$. Lo stesso risultato, con meno conti per strati.
:::

## 5.5 Cilindriche e sferiche negli integrali tripli

Il cambio di variabili funziona nello spazio esattamente come nel piano, con il valore assoluto dello Jacobiano:

$$\text{cilindriche: } dx\,dy\,dz=\rho\,d\rho\,d\theta\,dz,\qquad \text{sferiche: } dx\,dy\,dz=r^2\sin\varphi\,dr\,d\varphi\,d\theta.$$

La scelta dipende dalla forma del solido. Se è un cilindro, o è compreso tra superfici che dipendono solo da $x^2+y^2$ (paraboloidi, coni, cilindri), le sezioni orizzontali sono dischi o corone e servono le cilindriche, che sono di fatto «fili in polari». Se è una palla, una calotta o una parte di sfera centrata nell'origine, il bordo è $r=R$ e servono le sferiche. Se le sezioni hanno area nota e la funzione dipende solo da $z$, conviene per strati senza cambiare coordinate.

Con le sferiche il volume della palla di raggio $R$ si calcola in una riga: la palla è $0\le r\le R$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$, gli estremi sono costanti e la funzione da integrare, $r^2\sin\varphi$, si separa:

$$\int_0^{2\pi}d\theta\int_0^\pi\sin\varphi\,d\varphi\int_0^Rr^2\,dr=2\pi\cdot2\cdot\frac{R^3}{3}=\frac43\pi R^3.$$

Con le cilindriche, il volume del cono pieno $\sqrt{x^2+y^2}\le z\le h$ è $\int_0^{2\pi}\!\int_0^h\!\int_\rho^h\rho\,dz\,d\rho\,d\theta=2\pi\int_0^h(h-\rho)\rho\,d\rho=\frac{\pi h^3}{3}$, che è la formula «area di base per altezza diviso tre» con raggio di base $h$. Gli errori più comuni sono gli stessi del piano: dimenticare lo Jacobiano, e sbagliare l'intervallo di $\varphi$ (da 0 a $\pi$ per la palla intera, da 0 a $\frac\pi2$ per la semisfera superiore).

## 5.6 Simmetrie, masse e baricentri

Molti integrali d'esame valgono zero, o la metà di qualcosa di noto, per ragioni di simmetria. Riconoscerlo prima di calcolare fa risparmiare tempo e spesso è l'intera risposta.

:::thm Simmetrie
Se $D$ è simmetrico rispetto all'asse $y$, cioè $(x,y)\in D\Rightarrow(-x,y)\in D$, e $f$ è dispari in $x$, cioè $f(-x,y)=-f(x,y)$, allora $\iint_Df=0$. Se invece $f$ è pari in $x$, l'integrale è il doppio di quello sulla metà con $x\ge0$. Lo stesso vale scambiando le variabili, e in tre dimensioni.
:::

L'idea è che i contributi dei punti $(x,y)$ e $(-x,y)$ si cancellano a coppie. Per esempio $\iint_{x^2+y^2\le1}(x^3+xy^2)\,dx\,dy=0$ senza fare conti: il disco è simmetrico rispetto all'asse $y$ e la funzione è dispari in $x$. Servono però entrambe le condizioni insieme, dominio simmetrico e funzione dispari rispetto alla stessa variabile: $x$ integrata sul semidisco superiore vale zero, $y$ no.

Le applicazioni fisiche degli integrali multipli sono la massa e il baricentro.

:::def Massa e baricentro [teoria]
Una lamina che occupa $D$ con densità superficiale $\mu(x,y)\ge0$ ha massa e baricentro

$$m=\iint_D\mu\,dx\,dy,\qquad \bar x=\frac1m\iint_Dx\,\mu\,dx\,dy,\qquad \bar y=\frac1m\iint_Dy\,\mu\,dx\,dy.$$

Per un solido $E$ con densità $\mu(x,y,z)$ si usano gli integrali tripli, e si aggiunge $\bar z$.
:::

Il baricentro è la media delle posizioni, pesata con la densità. Se la densità è costante il corpo si dice omogeneo e il baricentro dipende solo dalla forma; se il corpo ha un asse di simmetria (e la densità lo rispetta), il baricentro sta sull'asse, e quella coordinata non va calcolata.

:::ex Baricentro del semidisco omogeneo $x^2+y^2\le R^2$, $y\ge0$
Il semidisco è simmetrico rispetto all'asse $y$, quindi $\bar x=0$. Con densità 1 la massa è l'area, $\frac{\pi R^2}{2}$. In polari $\iint_Dy=\int_0^\pi\!\int_0^R\rho\sin\theta\cdot\rho\,d\rho\,d\theta=\frac{R^3}{3}\cdot2$. Quindi $\bar y=\dfrac{2R^3/3}{\pi R^2/2}=\dfrac{4R}{3\pi}$, un po' meno della metà del raggio, come ci si aspetta: c'è più area vicino al diametro.
:::

Quando la densità non è costante va moltiplicata dentro tutti gli integrali, non solo in quello della massa: è l'errore che le opzioni sbagliate sfruttano di più.

:::exam
Più di un quesito e mezzo per prova. I tipi ricorrenti: un integrale doppio su un triangolo o su un dominio tra due curve (parabole, iperboli, sinusoidi), il riconoscimento di un dominio normale rispetto a un asse (anche un poligono dato per vertici: disegnalo), lo scambio dell'ordine di integrazione, un integrale in polari su un disco, una corona, un settore o un mezzo disco tagliato da una retta, il volume o un integrale triplo in cilindriche o sferiche, e baricentri di figure simmetriche. Prima di calcolare guarda le simmetrie: un integrale nullo per disparità è un punto regalato.
:::
