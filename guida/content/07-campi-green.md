---
n: 7
title: Campi vettoriali, lavoro e formula di Green
short: Campi e Green
map: Campi e Green
lead: Il lavoro di un campo lungo una curva, i campi conservativi e il loro potenziale, il ruolo del rotore e dei domini semplicemente connessi, e la formula di Green che trasforma un giro sul bordo in un integrale doppio.
weight: 1.4
family: int
---

## 7.1 Lavoro di un campo lungo una curva

Un **campo vettoriale** $F:A\subseteq\mathbb R^n\to\mathbb R^n$ associa una freccia a ogni punto: una forza, una velocità. Nel piano si scrive $F=(P,Q)$, nello spazio $F=(P,Q,R)$.

:::def Integrale curvilineo di seconda specie (lavoro) [teoria]
Sia $F$ continuo su un aperto $A$ e $\gamma:[a,b]\to A$ regolare a tratti.

$$\int_\gamma F\cdot dr=\int_a^bF\big(\gamma(t)\big)\cdot\gamma'(t)\,dt.$$

Nel piano si scrive anche $\int_\gamma P\,dx+Q\,dy$. Il prodotto scalare tiene solo la componente del campo lungo la direzione del moto: $\int_\gamma F\cdot dr=\int_\gamma F\cdot T\,ds$. Se la curva è chiusa si scrive $\oint_\gamma$ e si parla di **circuitazione**.
:::

:::thm Dipendenza da parametrizzazione e verso [teoria]
Il lavoro non cambia se si cambia parametrizzazione mantenendo il verso di percorrenza; **cambia segno** se si inverte il verso: $\int_{-\gamma}F\cdot dr=-\int_\gamma F\cdot dr$.
:::

È la differenza fondamentale con la prima specie, dove il verso non conta.

:::ex $F=(-y,x)$ sulla circonferenza unitaria, in senso antiorario
+ Parametrizzazione: $\gamma(t)=(\cos t,\sin t)$, $t\in[0,2\pi]$, con $\gamma'(t)=(-\sin t,\cos t)$.
+ Sulla curva $F(\gamma(t))=(-\sin t,\cos t)$, quindi $F\cdot\gamma'=\sin^2t+\cos^2t=1$.
= $\displaystyle\oint_\gamma F\cdot dr=\int_0^{2\pi}1\,dt=2\pi$. In senso orario sarebbe $-2\pi$.
:::

## 7.2 Campi conservativi e potenziale

:::def Campo conservativo e potenziale [teoria]
$F$, continuo sull'aperto $A$, è **conservativo** se esiste $U\in C^1(A)$ con $\nabla U=F$, cioè $U_x=P$, $U_y=Q$ (e $U_z=R$). $U$ si chiama **potenziale**; su un aperto connesso è unico a meno di una costante additiva.
:::

:::thm Caratterizzazione dei campi conservativi [teoria]
Su un aperto connesso $A$ sono equivalenti:
1. $F$ è conservativo;
2. $\oint_\gamma F\cdot dr=0$ per ogni curva chiusa regolare a tratti contenuta in $A$;
3. il lavoro tra due punti non dipende dal cammino scelto.

In questo caso, per ogni curva da $P_1$ a $P_2$:

$$\int_\gamma F\cdot dr=U(P_2)-U(P_1).$$
:::

Perché vale l'ultima formula: lungo la curva, $\frac{d}{dt}U(\gamma(t))=\nabla U\cdot\gamma'=F\cdot\gamma'$; si integra e si usa il teorema fondamentale del calcolo.

:::method Trovare un potenziale nel piano
1. Controlla la condizione necessaria $P_y=Q_x$ (sezione 7.3). Se non vale, il campo non è conservativo.
2. Integra $P$ rispetto a $x$: $U=\int P\,dx+\varphi(y)$, dove $\varphi$ è la "costante" che può dipendere da $y$.
3. Deriva rispetto a $y$ e imponi $U_y=Q$: trovi $\varphi'(y)$, quindi $\varphi$.
4. Controlla che $\nabla U=F$. Nello spazio si prosegue allo stesso modo con $z$.
:::

:::ex $F=(2xy+1,\ x^2+3y^2)$
+ Condizione: $P_y=2x$ e $Q_x=2x$. Va bene, e $F$ è definito su tutto $\mathbb R^2$.
+ Integra $P$ in $x$: $U=x^2y+x+\varphi(y)$.
+ Deriva in $y$: $U_y=x^2+\varphi'(y)$; deve valere $x^2+3y^2$, quindi $\varphi'=3y^2$ e $\varphi=y^3$.
+ Lavoro da $(0,0)$ a $(1,2)$ lungo qualunque curva: $U(1,2)-U(0,0)=2+1+8$.
= Potenziale $U=x^2y+x+y^3$ (più una costante); il lavoro vale 11.
:::

## 7.3 Irrotazionale e conservativo

:::thm Condizione necessaria
Se $F\in C^1(A)$ è conservativo, allora è **irrotazionale**: $\operatorname{rot}F=0$. Nel piano questo vuol dire $P_y=Q_x$; nello spazio $R_y=Q_z$, $P_z=R_x$, $Q_x=P_y$.
:::

Il motivo è il teorema di Schwarz: se $F=\nabla U$, allora $P_y=U_{xy}=U_{yx}=Q_x$. La condizione è facile da controllare e serve soprattutto **per dire di no**: se il rotore non è nullo, il campo non è conservativo.

Il viceversa vale solo se il dominio non ha "buchi" attorno a cui il campo possa girare.

:::def Insieme semplicemente connesso [teoria]
Un aperto connesso $A$ è **semplicemente connesso** se ogni curva chiusa contenuta in $A$ si può restringere con continuità fino a un punto senza uscire da $A$. Nel piano: $A$ non ha buchi.
:::

| Semplicemente connessi | Non semplicemente connessi |
|---|---|
| $\mathbb R^2$, $\mathbb R^3$, dischi, semipiani, insiemi convessi | $\mathbb R^2\setminus\{(0,0)\}$, una corona circolare |
| $\mathbb R^3\setminus\{\text{un punto}\}$ | $\mathbb R^3$ privato di una retta |

:::thm Irrotazionale su un semplicemente connesso
Se $A$ è aperto e semplicemente connesso e $F\in C^1(A)$ è irrotazionale, allora $F$ è conservativo su $A$.
:::

:::warn Il campo vortice
$F=\left(\dfrac{-y}{x^2+y^2},\ \dfrac{x}{x^2+y^2}\right)$ su $\mathbb R^2\setminus\{(0,0)\}$ è irrotazionale ($P_y=Q_x=\frac{y^2-x^2}{(x^2+y^2)^2}$), ma la circuitazione sulla circonferenza unitaria in senso antiorario vale $2\pi\ne0$. Quindi **non è conservativo**: il dominio ha un buco nell'origine. Su un semipiano che non contiene l'origine, invece, è conservativo.
:::

Riassunto operativo: rotore non nullo, non conservativo; rotore nullo su un dominio semplicemente connesso, conservativo; rotore nullo su un dominio con buchi, bisogna controllare la circuitazione attorno a ogni buco.

## 7.4 Formula di Green

:::def Bordo orientato positivamente
Il bordo $\partial D$ di un dominio piano è orientato **positivamente** se, percorrendolo, il dominio resta **a sinistra**. Per un dominio senza buchi vuol dire senso antiorario; i bordi dei buchi vanno percorsi in senso orario.
:::

:::fig green
Bordo esterno in senso antiorario, bordo del buco in senso orario: chi cammina sul bordo ha sempre il dominio alla sua sinistra.
:::

:::thm Formula di Gauss–Green nel piano [teoria]
Sia $D\subset\mathbb R^2$ un dominio regolare (limitato, con bordo fatto di curve regolari a tratti) con $\partial D$ orientato positivamente, e siano $P,Q$ di classe $C^1$ su un aperto che contiene $D$. Allora

$$\oint_{\partial D}P\,dx+Q\,dy=\iint_D\big(Q_x-P_y\big)\,dx\,dy.$$

In parole: la circuitazione sul bordo è uguale all'integrale del rotore sul dominio.
:::

:::method Usare Green
1. Controlla le ipotesi: curva chiusa, $P$ e $Q$ di classe $C^1$ su tutto $D$ (attenzione ai punti in cui il campo non è definito, come l'origine nel campo vortice).
2. Controlla l'orientazione: se la curva è percorsa in senso orario, il risultato cambia segno.
3. Calcola $Q_x-P_y$ e integralo sul dominio (capitolo 5).
:::

Con un campo che ha $Q_x-P_y=1$, Green calcola le **aree** con un integrale sul bordo:

$$\text{Area}(D)=\oint_{\partial D}x\,dy=-\oint_{\partial D}y\,dx=\frac12\oint_{\partial D}\big(x\,dy-y\,dx\big).$$

:::ex Area dell'ellisse di semiassi $a$ e $b$
+ Bordo: $\gamma(t)=(a\cos t,b\sin t)$, $t\in[0,2\pi]$, antiorario; $x'=-a\sin t$, $y'=b\cos t$.
+ $x\,y'-y\,x'=ab\cos^2t+ab\sin^2t=ab$.
= $\text{Area}=\dfrac12\displaystyle\int_0^{2\pi}ab\,dt=\pi ab$.
:::

Controllo con l'esempio di 7.1: per $F=(-y,x)$ si ha $Q_x-P_y=2$, quindi la circuitazione sul bordo di $D$ vale $2\cdot\text{Area}(D)$. Sul cerchio unitario: $2\pi$, come trovato con la parametrizzazione.

:::warn
Se la curva non è chiusa, Green non si applica direttamente: si chiude con un segmento, si applica Green al dominio ottenuto e si sottrae il lavoro sul segmento aggiunto.
:::
