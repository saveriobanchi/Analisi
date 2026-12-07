---
n: 8
title: Superfici, flusso, teoremi di Gauss e Stokes
short: Superfici, Gauss, Stokes
map: Superfici, Gauss, Stokes
lead: Superfici parametriche e vettore normale, area e integrali di superficie, flusso di un campo, e i due grandi teoremi che legano i flussi alla divergenza e al rotore.
weight: 0.5
family: int
---

## 8.1 Superfici parametriche e versore normale

Una curva è un intervallo deformato nello spazio, descritto da un parametro. Una superficie è un pezzo di piano deformato nello spazio, e servono due parametri: $r(u,v)$ prende un punto $(u,v)$ di una regione piana $K$ e lo porta in un punto dello spazio.

:::def Superficie parametrica regolare [teoria]
Una superficie parametrica è una funzione $r:K\to\mathbb R^3$, $r(u,v)=(x(u,v),\,y(u,v),\,z(u,v))$, con $K\subset\mathbb R^2$ chiuso e limitato. È **regolare** se $r$ è di classe $C^1$, è iniettiva all'interno di $K$ e

$$N=r_u\times r_v\neq0$$

all'interno di $K$. I vettori $r_u$ e $r_v$ sono tangenti alla superficie, $N$ è un vettore normale e $n=N/\|N\|$ è il versore normale.
:::

:::fig superficie
$r_u$ e $r_v$ sono le velocità lungo le due linee coordinate; il loro prodotto vettoriale è perpendicolare a entrambe.
:::

Se tieni $v$ fisso e fai variare $u$, il punto $r(u,v)$ descrive una curva sulla superficie, e $r_u$ è la sua velocità; lo stesso vale per $r_v$. Le due velocità sono tangenti alla superficie, e il loro prodotto vettoriale, che è perpendicolare a entrambe, è perpendicolare alla superficie. La condizione $N\neq0$ dice che le due velocità non sono parallele, cioè che la superficie non ha pieghe o punte in quel punto, ed è l'analogo di $\gamma'\neq0$ per le curve. Il piano tangente nel punto $r(u_0,v_0)$ è l'insieme dei punti $X$ con $N(u_0,v_0)\cdot\big(X-r(u_0,v_0)\big)=0$.

Le superfici d'esame sono poche, e conviene conoscere a memoria il loro vettore normale. Per un **grafico** $z=g(x,y)$ si usano $x$ e $y$ come parametri, $r=(x,y,g(x,y))$; allora $r_x=(1,0,g_x)$, $r_y=(0,1,g_y)$ e

$$N=r_x\times r_y=\det\begin{pmatrix}i&j&k\\1&0&g_x\\0&1&g_y\end{pmatrix}=(-g_x,\ -g_y,\ 1),\qquad \|N\|=\sqrt{1+g_x^2+g_y^2}.$$

La terza componente è $+1$, quindi questa normale punta verso l'alto; è lo stesso vettore del piano tangente di 2.5, cambiato di segno. Per la **sfera** di raggio $R$ si usano gli angoli delle coordinate sferiche, $r=(R\sin\varphi\cos\theta,\ R\sin\varphi\sin\theta,\ R\cos\varphi)$: il conto dà $N=R\sin\varphi\cdot(x,y,z)$, che punta verso l'esterno e ha norma $R^2\sin\varphi$. Per il **cilindro** $x^2+y^2=R^2$ si usano l'angolo e la quota, $r=(R\cos\theta,\ R\sin\theta,\ z)$, con $N=(R\cos\theta,\ R\sin\theta,\ 0)$ uscente e di norma $R$. Il **cono** $z=\sqrt{x^2+y^2}$ si tratta come grafico, con $\|N\|=\sqrt2$, oppure in polari, $r=(\rho\cos\theta,\ \rho\sin\theta,\ \rho)$, con $\|N\|=\sqrt2\,\rho$.

## 8.2 Area di una superficie e integrali di superficie

Il rettangolino $du\times dv$ del piano dei parametri viene trasformato in un piccolo parallelogramma sulla superficie, con lati $r_u\,du$ e $r_v\,dv$. L'area di un parallelogramma è la norma del prodotto vettoriale dei lati, quindi il pezzetto di superficie ha area $\|r_u\times r_v\|\,du\,dv$. Da qui seguono tutte le formule.

:::def Area e integrale di superficie [teoria]
Per una superficie regolare $S$ parametrizzata da $r:K\to\mathbb R^3$,

$$\text{Area}(S)=\iint_K\|r_u\times r_v\|\,du\,dv,\qquad \iint_Sf\,dS=\iint_Kf\big(r(u,v)\big)\,\|r_u\times r_v\|\,du\,dv.$$

L'elemento d'area è $dS=\|r_u\times r_v\|\,du\,dv$; per un grafico $dS=\sqrt{1+g_x^2+g_y^2}\,dx\,dy$.
:::

È la stessa struttura dell'integrale di prima specie sulle curve, con $\|r_u\times r_v\|$ al posto di $\|\gamma'\|$, e come quello non dipende dalla parametrizzazione. Massa e baricentro di una lamina curva si calcolano come in 5.6, con $dS$ al posto di $dx\,dy$.

Due conti di riferimento. L'area della sfera di raggio $R$, con $\|N\|=R^2\sin\varphi$, è $\int_0^{2\pi}\!\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=4\pi R^2$. L'area della parte di paraboloide $z=x^2+y^2$ sopra il disco unitario è $\iint\sqrt{1+4x^2+4y^2}\,dx\,dy$, che in polari diventa $2\pi\int_0^1\sqrt{1+4\rho^2}\,\rho\,d\rho=\frac\pi6(5\sqrt5-1)$: la radice si integra proprio grazie al fattore $\rho$. Quasi tutti gli integrali di superficie su grafici con simmetria circolare finiscono in polari in questo modo.

## 8.3 Flusso di un campo attraverso una superficie

Il flusso misura quanto campo attraversa una superficie. Se $F$ è la velocità di un fluido, il flusso è il volume di fluido che passa attraverso la superficie nell'unità di tempo. Per definirlo bisogna decidere in quale verso si conta l'attraversamento, cioè quale delle due facce della superficie è quella positiva.

Una superficie è **orientabile** se si può scegliere il versore normale $n$ in ogni punto in modo che vari con continuità; la scelta fissa la faccia positiva. Per una superficie chiusa, che è il bordo di un solido, si usa di solito la normale **uscente**; per un grafico la domanda specifica se la normale va verso l'alto o verso il basso. Non tutte le superfici sono orientabili: il nastro di Möbius ha una sola faccia, e percorrendolo si torna al punto di partenza con la normale rovesciata.

:::def Flusso [teoria]
Il flusso del campo $F$ attraverso la superficie $S$, orientata dal versore normale $n$, è

$$\Phi_S(F)=\iint_SF\cdot n\,dS=\pm\iint_KF\big(r(u,v)\big)\cdot\big(r_u\times r_v\big)\,du\,dv,$$

con il segno $+$ se $r_u\times r_v$ ha il verso di $n$, $-$ se ha il verso opposto.
:::

Nella seconda forma la norma di $N$ si semplifica (il versore $n=N/\|N\|$ è moltiplicato per $dS=\|N\|\,du\,dv$), quindi non serve normalizzare: basta il prodotto scalare di $F$ con $N$. Il procedimento è parametrizzare la superficie, calcolare $N=r_u\times r_v$, controllare in un punto comodo se il suo verso coincide con l'orientazione richiesta (e cambiare segno se no), scrivere $F$ sulla superficie, farne il prodotto scalare con $N$ e integrare su $K$.

Quando il campo e la superficie hanno la stessa simmetria, si fa prima. Per $F=(x,y,z)$ e la sfera di raggio $R$ con normale uscente, $n=(x,y,z)/R$, quindi $F\cdot n=\frac{x^2+y^2+z^2}{R}=R$ su tutta la sfera: il flusso è $R$ per l'area, cioè $4\pi R^3$. Per un campo tangente alla superficie, invece, il flusso è nullo, perché $F\cdot n=0$ ovunque.

## 8.4 Teorema della divergenza (Gauss)

La divergenza misura quanto campo nasce in ogni punto (sezione 4.5). Il teorema della divergenza dice che quanto campo esce dal bordo di un solido è uguale a quanto ne nasce all'interno.

:::thm Teorema della divergenza [teoria]
Sia $E\subset\mathbb R^3$ un dominio regolare (limitato, con bordo $\partial E$ fatto di superfici regolari a pezzi), con $\partial E$ orientato dalla normale uscente, e sia $F$ di classe $C^1$ su un aperto che contiene $E$. Allora

$$\iint_{\partial E}F\cdot n\,dS=\iiint_E\operatorname{div}F\,dx\,dy\,dz.$$
:::

È l'analogo tridimensionale di Green, e si usa allo stesso modo: per trasformare un flusso, che richiede una parametrizzazione, in un integrale triplo, che spesso è immediato. Per $F=(x,y,z)$ la divergenza è 3, e il flusso uscente dalla sfera è $3\cdot\frac43\pi R^3=4\pi R^3$, lo stesso risultato di prima senza parametrizzare nulla.

Se la superficie è **chiusa** basta calcolare la divergenza e integrarla sul solido racchiuso, con le coordinate del capitolo 5; se la normale richiesta è entrante, si cambia segno. Se la superficie è **aperta**, come una semisfera o un paraboloide, il teorema non si applica direttamente, ma la si può chiudere con un «coperchio» piano $T$: il flusso cercato è l'integrale della divergenza sul solido, meno il flusso uscente attraverso il coperchio, che di solito è facile perché $T$ è piano e la sua normale è costante. In ogni caso bisogna controllare che $F$ sia $C^1$ su tutto il solido: un campo come $\frac{(x,y,z)}{(x^2+y^2+z^2)^{3/2}}$, singolare nell'origine, ha divergenza nulla ma flusso $4\pi$ attraverso ogni sfera centrata nell'origine.

:::ex Flusso di $F=(x,y,z)$ attraverso la semisfera superiore di raggio $R$, verso l'esterno
La semisfera non è chiusa: la si chiude con il disco $T$ di raggio $R$ nel piano $z=0$, la cui normale uscente dal solido è $(0,0,-1)$. L'integrale della divergenza sulla mezza palla è $3\cdot\frac23\pi R^3=2\pi R^3$. Sul coperchio $F\cdot n=-z=0$, quindi il suo flusso è zero. Il flusso attraverso la semisfera è $2\pi R^3-0=2\pi R^3$.
:::

## 8.5 Teorema di Stokes

Il teorema di Stokes è la versione di Green per una superficie curva nello spazio: la circuitazione di un campo lungo il bordo della superficie è uguale al flusso del rotore attraverso la superficie. Come in Green, il bordo va percorso nel verso giusto, che qui dipende dall'orientazione della superficie.

Se $S$ è orientata da $n$, il bordo $\partial S$ è orientato coerentemente quando chi lo percorre, stando in piedi nel verso di $n$, ha la superficie alla propria sinistra. È la regola della mano destra: con il pollice nel verso di $n$, le dita indicano il verso del bordo. Per la semisfera superiore con normale verso l'alto, il bordo è la circonferenza dell'equatore percorsa in senso antiorario vista dall'alto.

:::thm Teorema di Stokes (del rotore) [teoria]
Sia $S$ una superficie regolare orientata da $n$, con bordo $\partial S$ regolare a tratti e orientato coerentemente, e sia $F$ di classe $C^1$ su un aperto che contiene $S$. Allora

$$\oint_{\partial S}F\cdot dr=\iint_S\operatorname{rot}F\cdot n\,dS.$$
:::

Se $S$ è una regione $D$ del piano $xy$ con normale $(0,0,1)$, allora $\operatorname{rot}F\cdot n=Q_x-P_y$ e Stokes diventa esattamente la formula di Green. Ne seguono due conseguenze che fanno risparmiare molti conti. Il flusso di un rotore dipende solo dal bordo: due superfici con lo stesso bordo, orientate coerentemente, hanno lo stesso flusso del rotore, e quindi si può sostituire una superficie scomoda con una comoda, di solito un disco piano. E il flusso di un rotore attraverso una superficie chiusa è zero, perché una superficie chiusa non ha bordo (lo stesso segue dal teorema della divergenza, dato che $\operatorname{div}\operatorname{rot}F=0$).

:::ex $F=(-y,\ x,\ 0)$ e la semisfera superiore unitaria, normale verso l'alto
Il bordo è la circonferenza unitaria nel piano $z=0$ percorsa in senso antiorario, e la circuitazione è quella calcolata in 7.1: $2\pi$. Con Stokes: $\operatorname{rot}F=(0,0,2)$, e poiché il flusso del rotore dipende solo dal bordo si può usare il disco $x^2+y^2\le1$ con normale $(0,0,1)$ al posto della semisfera. Sul disco $\operatorname{rot}F\cdot n=2$, e il flusso è $2\cdot\pi=2\pi$.
:::

La scelta tra i due teoremi si fa guardando la superficie e la domanda. Gauss vuole una superficie chiusa e trasforma un flusso in un integrale triplo della divergenza. Stokes vuole una superficie con bordo e lega una circuitazione al flusso del rotore. Se la domanda chiede il flusso di un campo qualsiasi attraverso una superficie aperta, nessuno dei due si applica direttamente: si parametrizza, oppure si chiude la superficie e si usa Gauss.

:::exam
Circa mezzo quesito per prova: non compare negli appelli dal 2023 a febbraio 2024, poi quasi uno per prova. È quasi sempre un flusso attraverso una sfera, un cilindro o un paraboloide, da calcolare con il teorema della divergenza se la superficie è chiusa (o si chiude con un coperchio), oppure un'area o un integrale su un grafico. Nei Vero/Falso compaiono il legame tra Stokes e Green, il flusso di un rotore attraverso una superficie chiusa (zero) e il verso della normale.
:::
