---
n: 8
title: Superfici, flusso, teoremi di Gauss e Stokes
short: Superfici, Gauss, Stokes
map: Superfici, Gauss, Stokes
lead: Superfici parametriche e vettore normale, area e integrali di superficie, flusso di un campo, e i due grandi teoremi che legano flussi, divergenza e rotore.
weight: 0.6
family: int
---

## 8.1 Superfici parametriche e versore normale

Una curva è descritta da un parametro, una superficie da due: $r(u,v)$ è un pezzo di piano $(u,v)$ deformato nello spazio.

:::def Superficie parametrica regolare [teoria]
Una superficie parametrica è $r:K\to\mathbb R^3$, $r(u,v)=(x(u,v),\,y(u,v),\,z(u,v))$, con $K\subset\mathbb R^2$ chiuso e limitato. È **regolare** se $r\in C^1$, è iniettiva all'interno di $K$ e

$$N=r_u\times r_v\ne0$$

all'interno di $K$. I vettori $r_u$ e $r_v$ sono tangenti alla superficie e generano il **piano tangente**; $N$ è un vettore **normale** e $n=\dfrac{N}{\|N\|}$ è il **versore normale**.
:::

:::fig superficie
$r_u$ e $r_v$ sono le velocità lungo le due linee coordinate; il loro prodotto vettoriale è perpendicolare a entrambe.
:::

Il piano tangente nel punto $r(u_0,v_0)$ è l'insieme dei punti $X$ con $N(u_0,v_0)\cdot\big(X-r(u_0,v_0)\big)=0$.

| Superficie | Parametrizzazione | $N=r_u\times r_v$ e $\lVert N\rVert$ |
|---|---|---|
| grafico $z=g(x,y)$ | $(x,\ y,\ g(x,y))$, $(x,y)\in K$ | $N=(-g_x,\ -g_y,\ 1)$, $\ \lVert N\rVert=\sqrt{1+g_x^2+g_y^2}$ |
| sfera di raggio $R$ | $(R\sin\varphi\cos\theta,\ R\sin\varphi\sin\theta,\ R\cos\varphi)$ | $\lVert N\rVert=R^2\sin\varphi$, $N$ uscente |
| cilindro $x^2+y^2=R^2$ | $(R\cos\theta,\ R\sin\theta,\ z)$ | $N=(R\cos\theta,\ R\sin\theta,\ 0)$, $\ \lVert N\rVert=R$ |
| cono $z=\sqrt{x^2+y^2}$ | grafico, oppure $(\rho\cos\theta,\ \rho\sin\theta,\ \rho)$ | $\lVert N\rVert=\sqrt2$ come grafico, $\sqrt2\,\rho$ in polari |

:::ex Normale al grafico $z=g(x,y)$
+ $r=(x,y,g)$: $r_x=(1,0,g_x)$ e $r_y=(0,1,g_y)$.
+ Prodotto vettoriale: $r_x\times r_y=\det\begin{pmatrix}i&j&k\\1&0&g_x\\0&1&g_y\end{pmatrix}=(-g_x,\ -g_y,\ 1)$.
= La normale ha terza componente $+1$: punta verso l'alto. È lo stesso vettore del piano tangente di 2.5, cambiato di segno.
:::

## 8.2 Area di una superficie e integrali di superficie

Un rettangolino $du\times dv$ diventa sulla superficie un parallelogramma di lati $r_u\,du$ e $r_v\,dv$, che ha area $\|r_u\times r_v\|\,du\,dv$. Da qui tutto il resto.

:::def Area e integrale di superficie [teoria]

$$\text{Area}(S)=\iint_K\|r_u\times r_v\|\,du\,dv,\qquad \iint_Sf\,dS=\iint_Kf\big(r(u,v)\big)\,\|r_u\times r_v\|\,du\,dv.$$

$dS=\|r_u\times r_v\|\,du\,dv$ è l'elemento d'area. Per un grafico $dS=\sqrt{1+g_x^2+g_y^2}\,dx\,dy$. Come per le curve, il risultato non dipende dalla parametrizzazione. Massa e baricentro di una lamina curva si calcolano come in 5.6, con $dS$ al posto di $dx\,dy$.
:::

:::ex Area della sfera di raggio $R$
+ In sferiche $\|N\|=R^2\sin\varphi$, con $\varphi\in[0,\pi]$, $\theta\in[0,2\pi]$.
+ $\displaystyle\int_0^{2\pi}\!\!\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=2\pi\cdot R^2\cdot2$.
= Area $4\pi R^2$.
:::

## 8.3 Flusso di un campo attraverso una superficie

:::def Orientazione e flusso [teoria]
Una superficie è **orientabile** se si può scegliere con continuità il versore normale $n$ in ogni punto: si sceglie così una "faccia" positiva. Per una superficie chiusa (il bordo di un solido) si usa di solito la normale **uscente**; per un grafico, quella verso l'alto o verso il basso a seconda della richiesta. Il nastro di Möbius è l'esempio di superficie non orientabile.

Il **flusso** del campo $F$ attraverso $S$, orientata da $n$, è

$$\Phi_S(F)=\iint_SF\cdot n\,dS=\pm\iint_KF\big(r(u,v)\big)\cdot\big(r_u\times r_v\big)\,du\,dv,$$

con il segno $+$ se $r_u\times r_v$ ha il verso di $n$, $-$ se ha il verso opposto. Misura quanto campo attraversa la superficie, nella direzione di $n$.
:::

:::method Calcolare un flusso
1. Parametrizza $S$ e calcola $N=r_u\times r_v$.
2. Confronta il verso di $N$ con l'orientazione richiesta (provalo in un punto comodo); se è opposto, cambia segno.
3. Scrivi $F$ sulla superficie, fai il prodotto scalare con $N$ (le norme si semplificano: non serve normalizzare) e integra su $K$.
:::

:::ex Flusso di $F=(x,y,z)$ uscente dalla sfera di raggio $R$
+ Sulla sfera la normale uscente è $n=\frac{(x,y,z)}{R}$, quindi $F\cdot n=\frac{x^2+y^2+z^2}{R}=R$.
+ Il flusso è $\iint_SR\,dS=R\cdot\text{Area}(S)$.
= $\Phi=R\cdot4\pi R^2=4\pi R^3$.
:::

## 8.4 Teorema della divergenza (Gauss)

:::thm Teorema della divergenza [teoria]
Sia $E\subset\mathbb R^3$ un dominio regolare (limitato, con bordo $\partial E$ fatto di superfici regolari a pezzi), con $\partial E$ orientato dalla normale **uscente**, e sia $F$ di classe $C^1$ su un aperto che contiene $E$. Allora

$$\iint_{\partial E}F\cdot n\,dS=\iiint_E\operatorname{div}F\,dx\,dy\,dz.$$

In parole: quanto campo esce dal bordo è uguale a quanto ne nasce dentro.
:::

Controllo con l'esempio di 8.3: $\operatorname{div}(x,y,z)=3$, quindi il flusso uscente dalla sfera è $3\cdot\frac43\pi R^3=4\pi R^3$, come prima, senza parametrizzare niente.

:::method Flusso con il teorema della divergenza
1. Se la superficie è **chiusa**: calcola $\operatorname{div}F$ e integrala sul solido racchiuso (capitolo 5). Se la normale richiesta è entrante, cambia segno.
2. Se la superficie è **aperta** (una semisfera, un paraboloide): chiudila con un "coperchio" piano $T$. Il flusso cercato è l'integrale della divergenza sul solido meno il flusso uscente attraverso $T$.
3. Controlla che $F$ sia $C^1$ su tutto il solido: se ha un punto singolare dentro, il teorema non si applica così.
:::

:::ex Flusso di $F=(x,y,z)$ attraverso la semisfera superiore di raggio $R$, verso l'esterno
+ Si chiude con il disco $T$: $z=0$, $x^2+y^2\le R^2$, con normale uscente dal solido $n=(0,0,-1)$.
+ Divergenza: $\iiint3=3\cdot\frac23\pi R^3=2\pi R^3$ (mezza palla).
+ Coperchio: su $T$ si ha $F\cdot n=-z=0$, quindi il flusso attraverso $T$ è 0.
= Flusso attraverso la semisfera: $2\pi R^3-0=2\pi R^3$.
:::

## 8.5 Teorema di Stokes

:::def Bordo orientato coerentemente
Se $S$ è orientata da $n$, il bordo $\partial S$ è orientato coerentemente (regola della mano destra) se chi lo percorre stando in piedi nel verso di $n$ ha la superficie alla propria **sinistra**. Per la semisfera superiore con normale verso l'alto il bordo è la circonferenza dell'equatore percorsa in senso antiorario, vista dall'alto.
:::

:::thm Teorema di Stokes (del rotore) [teoria]
Sia $S$ una superficie regolare orientata da $n$, con bordo $\partial S$ regolare a tratti e orientato coerentemente, e sia $F$ di classe $C^1$ su un aperto che contiene $S$. Allora

$$\oint_{\partial S}F\cdot dr=\iint_S\operatorname{rot}F\cdot n\,dS.$$

In parole: la circuitazione sul bordo è uguale al flusso del rotore attraverso la superficie.
:::

**Legame con Green**: se $S$ è un dominio $D$ del piano $xy$ con $n=(0,0,1)$, allora $\operatorname{rot}F\cdot n=Q_x-P_y$ e Stokes diventa esattamente la formula di Green.

Due conseguenze utili. Il flusso di un rotore dipende solo dal bordo: due superfici con lo stesso bordo, orientate coerentemente, hanno lo stesso flusso del rotore. E il flusso di un rotore attraverso una superficie chiusa è 0 (non ha bordo; oppure: $\operatorname{div}\operatorname{rot}F=0$).

:::ex $F=(-y,\ x,\ 0)$ e la semisfera superiore unitaria, normale verso l'alto
+ Il bordo è la circonferenza unitaria nel piano $z=0$, percorsa in senso antiorario. La circuitazione è quella di 7.1: $2\pi$.
+ Controllo con Stokes: $\operatorname{rot}F=(0,0,2)$. Il flusso del rotore dipende solo dal bordo, quindi si può usare il disco $x^2+y^2\le1$ con $n=(0,0,1)$ al posto della semisfera.
+ Sul disco $\operatorname{rot}F\cdot n=2$, e il flusso è $2\cdot\pi$.
= Entrambi i lati valgono $2\pi$.
:::

:::warn
Gauss vuole una superficie **chiusa** e un integrale triplo della divergenza; Stokes vuole una superficie **con bordo** e il flusso del rotore. Prima di scegliere, guarda se la superficie ha bordo e se la domanda chiede un flusso o una circuitazione.
:::
