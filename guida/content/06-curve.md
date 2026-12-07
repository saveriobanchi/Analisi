---
n: 6
title: Curve e integrali curvilinei
short: Curve
map: Curve
lead: Curve parametriche e vettore tangente, lunghezza di una curva, integrale di una funzione lungo una curva, e massa e baricentro di un filo.
weight: 0.9
family: int
---

## 6.1 Curve parametriche

Il modo più utile di pensare a una curva è come al moto di un punto: a ogni istante $t$ di un intervallo si associa una posizione $\gamma(t)$, e la traccia lasciata dal punto è il disegno che chiamiamo curva. Tenere distinti il moto e il disegno è importante, perché lo stesso disegno può essere percorso in modi diversi, più o meno velocemente, una o più volte, in un verso o nell'altro.

:::def Curva, curva regolare, chiusa, semplice [teoria]
Una **curva** è una funzione continua $\gamma:[a,b]\to\mathbb R^n$, cioè $\gamma(t)=(x(t),y(t))$ nel piano o $(x(t),y(t),z(t))$ nello spazio; l'insieme dei punti $\gamma([a,b])$ è il suo **sostegno**. La curva è **regolare** se è di classe $C^1$ e $\gamma'(t)\neq0$ per ogni $t$, **regolare a tratti** se lo è su un numero finito di sottointervalli consecutivi. È **chiusa** se $\gamma(a)=\gamma(b)$. È **semplice** se non passa due volte per lo stesso punto, salvo eventualmente il punto iniziale che coincide con quello finale.
:::

Se $\gamma$ è regolare, il vettore $\gamma'(t)$ è la velocità del punto ed è tangente alla curva; dividendolo per la sua lunghezza si ottiene il **versore tangente** $T(t)=\gamma'(t)/\|\gamma'(t)\|$, e la retta tangente nel punto $\gamma(t_0)$ è $\gamma(t_0)+s\,\gamma'(t_0)$, con $s\in\mathbb R$. La condizione $\gamma'\neq0$ serve proprio a questo: se la velocità si annulla, il punto si ferma e può ripartire in un'altra direzione, formando una punta. È il caso di $\gamma(t)=(t^2,t^3)$, che ha $\gamma'(0)=(0,0)$ e infatti nell'origine ha una cuspide. La regolarità è quindi una proprietà della parametrizzazione, non del disegno: il bordo di un quadrato è regolare a tratti (agli spigoli la velocità cambia direzione bruscamente), la circonferenza percorsa due volte, $t\in[0,4\pi]$, è regolare e chiusa ma non semplice.

All'esame le curve vanno parametrizzate in fretta, e le parametrizzazioni da sapere sono poche. Il segmento da $P$ a $Q$ è $\gamma(t)=P+t(Q-P)$ con $t\in[0,1]$. La circonferenza di centro $(x_0,y_0)$ e raggio $R$ è $(x_0+R\cos t,\ y_0+R\sin t)$ con $t\in[0,2\pi]$, percorsa in senso antiorario; l'ellisse di semiassi $a$ e $b$ è $(a\cos t,\ b\sin t)$. Il grafico di $y=g(x)$ si parametrizza con $x$ stesso, $\gamma(x)=(x,g(x))$, ed è sempre regolare se $g\in C^1$, perché $\gamma'=(1,g')$ non si annulla mai. L'elica è $(\cos t,\ \sin t,\ t)$. Una curva data in polari, $\rho=\rho(\theta)$, diventa $(\rho(\theta)\cos\theta,\ \rho(\theta)\sin\theta)$.

Due parametrizzazioni dello stesso sostegno percorso nello stesso modo si dicono equivalenti: si ottengono l'una dall'altra con un cambio di parametro crescente. Se il cambio è decrescente il sostegno viene percorso al contrario, e si ottiene la curva opposta $-\gamma$, per esempio con $t\mapsto\gamma(a+b-t)$. Nella prima specie (questo capitolo) il verso non conterà; nella seconda specie (capitolo 7) cambierà il segno.

## 6.2 Lunghezza di una curva

Per misurare quanto è lunga una curva la si approssima con una spezzata: si prendono i punti $\gamma(t_0),\gamma(t_1),\dots,\gamma(t_N)$ e si sommano le lunghezze dei segmenti. Ogni segmento è lungo circa $\|\gamma'(t_i)\|\,\Delta t$, cioè velocità per tempo, e quando i punti si infittiscono la somma diventa un integrale.

:::fig curva
Ogni segmento della spezzata è lungo circa $\|\gamma'(t)\|\,\Delta t$: velocità per tempo.
:::

:::thm Lunghezza di una curva regolare [teoria]
Se $\gamma:[a,b]\to\mathbb R^2$ è regolare (o regolare a tratti),

$$L(\gamma)=\int_a^b\|\gamma'(t)\|\,dt=\int_a^b\sqrt{x'(t)^2+y'(t)^2}\,dt,$$

e nello spazio si aggiunge $z'(t)^2$ sotto radice. La lunghezza non dipende dalla parametrizzazione né dal verso di percorrenza.
:::

L'indipendenza dalla parametrizzazione è quello che ci si aspetta: percorrere lo stesso disegno più lentamente richiede più tempo ma a velocità minore, e il prodotto non cambia. Attenzione però a «percorso una volta»: se la parametrizzazione ripassa sullo stesso tratto, la formula conta il tratto due volte.

Dalla formula generale si ricavano due casi particolari che conviene avere pronti. Per un grafico $y=g(x)$, con $\gamma'=(1,g'(x))$, si ottiene $L=\int_a^b\sqrt{1+g'(x)^2}\,dx$. Per una curva in polari $\rho=\rho(\theta)$ i conti danno $x'^2+y'^2=\rho^2+\rho'^2$, quindi

$$L=\int_{\theta_1}^{\theta_2}\sqrt{\rho(\theta)^2+\rho'(\theta)^2}\,d\theta.$$

:::ex Lunghezza della cardioide $\rho=1+\cos\theta$, $\theta\in[0,2\pi]$
Si ha $\rho'=-\sin\theta$, quindi $\rho^2+\rho'^2=1+2\cos\theta+\cos^2\theta+\sin^2\theta=2+2\cos\theta$. Con la formula di bisezione $1+\cos\theta=2\cos^2\frac\theta2$ la radice diventa $2\left|\cos\frac\theta2\right|$. Il valore assoluto non si può togliere su tutto l'intervallo, perché $\cos\frac\theta2$ diventa negativo per $\theta>\pi$; per simmetria si calcola la metà: $L=2\int_0^\pi2\cos\frac\theta2\,d\theta=4\big[2\sin\frac\theta2\big]_0^\pi=8$.
:::

Il valore assoluto sotto la radice è la trappola più comune: $\sqrt{4\cos^2\frac\theta2}$ è $2\left|\cos\frac\theta2\right|$, e dimenticarlo nella cardioide dà lunghezza zero, che è evidentemente impossibile. Altri due risultati che tornano spesso: la circonferenza di raggio $R$ è lunga $2\pi R$ (velocità costante $R$ per un tempo $2\pi$), e un giro di elica $(\cos t,\sin t,t)$ ha velocità costante $\sqrt2$ e lunghezza $2\sqrt2\,\pi$. Quando la velocità è costante, la lunghezza è velocità per durata, senza integrali.

## 6.3 Integrale curvilineo di prima specie

L'integrale di prima specie generalizza la lunghezza: invece di sommare i pezzetti di curva, si somma il valore di una funzione su ciascun pezzetto, moltiplicato per la sua lunghezza. Se la funzione è la densità di un filo, il risultato è la sua massa.

:::def Integrale curvilineo di prima specie [teoria]
Sia $\gamma:[a,b]\to\mathbb R^n$ regolare a tratti e $f$ continua sul sostegno. Allora

$$\int_\gamma f\,ds=\int_a^bf\big(\gamma(t)\big)\,\|\gamma'(t)\|\,dt,$$

dove $ds=\|\gamma'(t)\|\,dt$ è l'elemento di lunghezza. Come la lunghezza, l'integrale non dipende dalla parametrizzazione né dal verso; con $f=1$ si ritrova $L(\gamma)$.
:::

Il calcolo è sempre lo stesso. Si parametrizza il sostegno (se è fatto di pezzi, come il bordo di un triangolo, si parametrizza un pezzo alla volta e si sommano gli integrali), si calcola la norma di $\gamma'$, si sostituiscono $x(t)$ e $y(t)$ dentro $f$, si moltiplica per la norma e si integra in $t$. Per esempio $\int_\gamma(x+y)\,ds$ sul segmento da $(0,0)$ a $(1,1)$: con $\gamma(t)=(t,t)$ si ha $\|\gamma'\|=\sqrt2$ e $f(\gamma(t))=2t$, quindi l'integrale è $\int_0^12t\sqrt2\,dt=\sqrt2$. L'errore tipico è dimenticare il fattore $\|\gamma'\|$, che sul segmento vale $\sqrt2$ e non 1.

La principale applicazione è ai fili, esattamente come gli integrali doppi si applicano alle lamine.

:::def Massa e baricentro di un filo [teoria]
Un filo con il sostegno di $\gamma$ e densità lineare $\mu\ge0$ ha

$$m=\int_\gamma\mu\,ds,\qquad \bar x=\frac1m\int_\gamma x\,\mu\,ds,\qquad \bar y=\frac1m\int_\gamma y\,\mu\,ds,$$

e nello spazio anche $\bar z=\frac1m\int_\gamma z\,\mu\,ds$.
:::

:::ex Baricentro della semicirconferenza omogenea di raggio $R$, $y\ge0$
Con $\gamma(t)=(R\cos t,R\sin t)$, $t\in[0,\pi]$, la velocità ha norma $R$. Con densità 1 la massa è la lunghezza, $\pi R$, e per simmetria rispetto all'asse $y$ si ha $\bar x=0$. Poi $\int_\gamma y\,ds=\int_0^\pi R\sin t\cdot R\,dt=2R^2$, quindi $\bar y=\dfrac{2R^2}{\pi R}=\dfrac{2R}{\pi}$. Sta più in alto del baricentro del semidisco pieno, $\frac{4R}{3\pi}$, perché qui tutta la massa è sul bordo, lontano dal diametro.
:::

Le simmetrie funzionano come negli integrali doppi: se il sostegno è simmetrico rispetto a un asse e la funzione è dispari rispetto alla variabile corrispondente, l'integrale è nullo.

:::exam
Quasi un quesito per prova, di più negli appelli del 2023. Le domande tipiche sono la lunghezza di una curva (un grafico, una cicloide, una curva in polari come la cardioide o la spirale logaritmica, un'elica), un integrale di prima specie su un segmento o su un arco di circonferenza, e il baricentro di un filo, spesso una semicirconferenza. Quando una curva percorre due volte lo stesso tratto, o è un segmento travestito, conviene accorgersene prima di integrare. Nei Vero/Falso compaiono la definizione di curva regolare e semplice (una curva pari non è semplice) e l'indipendenza dal verso: per la prima specie il verso non conta.
:::
