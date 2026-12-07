---
n: 7
title: Campi vettoriali, lavoro e formula di Green
short: Campi e Green
map: Campi e Green
lead: Il lavoro di un campo lungo una curva, i campi conservativi e il loro potenziale, il ruolo del rotore e dei domini semplicemente connessi, e la formula di Green che trasforma un giro sul bordo in un integrale doppio.
weight: 1.7
family: int
---

## 7.1 Lavoro di un campo lungo una curva

Un **campo vettoriale** $F:A\subseteq\mathbb R^n\to\mathbb R^n$ associa a ogni punto una freccia: una forza, la velocità di un fluido, un campo elettrico. Nel piano si scrive $F=(P,Q)$, nello spazio $F=(P,Q,R)$. La domanda naturale è quanto lavoro compie il campo su un punto che si muove lungo una curva. In fisica il lavoro di una forza costante su uno spostamento rettilineo è il prodotto scalare forza per spostamento; per una curva qualsiasi si somma il contributo di ogni pezzetto.

:::def Integrale curvilineo di seconda specie (lavoro) [teoria]
Sia $F$ continuo su un aperto $A$ e $\gamma:[a,b]\to A$ regolare a tratti. Il lavoro di $F$ lungo $\gamma$ è

$$\int_\gamma F\cdot dr=\int_a^bF\big(\gamma(t)\big)\cdot\gamma'(t)\,dt.$$

Nel piano si scrive anche $\int_\gamma P\,dx+Q\,dy$. Se la curva è chiusa si scrive $\oint_\gamma$ e si parla di **circuitazione**.
:::

Il prodotto scalare $F\cdot\gamma'$ tiene solo la componente del campo lungo la direzione del moto: la parte perpendicolare non compie lavoro. Infatti $\int_\gamma F\cdot dr=\int_\gamma F\cdot T\,ds$, cioè il lavoro è l'integrale di prima specie della componente tangente del campo. Questa forma mostra anche la differenza essenziale con la prima specie: invertendo il verso il versore tangente cambia segno, e con lui il lavoro.

:::thm Dipendenza dalla parametrizzazione e dal verso [teoria]
Il lavoro non cambia se si cambia parametrizzazione mantenendo il verso di percorrenza, e cambia segno se si inverte il verso: $\int_{-\gamma}F\cdot dr=-\int_\gamma F\cdot dr$.
:::

Il calcolo diretto si fa come per la prima specie, con il prodotto scalare al posto della norma. Per $F=(-y,x)$ sulla circonferenza unitaria in senso antiorario, $\gamma(t)=(\cos t,\sin t)$ ha velocità $(-\sin t,\cos t)$; sulla curva il campo vale $(-\sin t,\cos t)$, il prodotto scalare è $\sin^2t+\cos^2t=1$, e la circuitazione è $\int_0^{2\pi}1\,dt=2\pi$. In senso orario sarebbe $-2\pi$. Il campo, qui, è sempre tangente alla circonferenza e concorde con il moto, e il lavoro è positivo.

## 7.2 Campi conservativi e potenziale

Per alcuni campi il lavoro dipende solo dal punto di partenza e da quello di arrivo, non dal cammino. Sono i campi che derivano da un potenziale, come la gravità: il lavoro per portare un oggetto da un punto a un altro dipende solo dalla differenza di quota.

:::def Campo conservativo e potenziale [teoria]
Un campo $F$ continuo sull'aperto $A$ è **conservativo** se esiste $U\in C^1(A)$ tale che $\nabla U=F$, cioè $U_x=P$, $U_y=Q$ (e $U_z=R$ nello spazio). La funzione $U$ si chiama **potenziale**; su un aperto connesso è unica a meno di una costante additiva.
:::

Per un campo conservativo il lavoro si calcola senza parametrizzare nulla. Lungo una curva $\gamma$ che va da $P_1$ a $P_2$, la regola della catena dà $\frac{d}{dt}U(\gamma(t))=\nabla U(\gamma(t))\cdot\gamma'(t)=F(\gamma(t))\cdot\gamma'(t)$, e integrando con il teorema fondamentale del calcolo si ottiene $\int_\gamma F\cdot dr=U(P_2)-U(P_1)$. Da qui escono le proprietà equivalenti.

:::thm Caratterizzazione dei campi conservativi [teoria]
Su un aperto connesso $A$ sono equivalenti: (1) $F$ è conservativo; (2) $\oint_\gamma F\cdot dr=0$ per ogni curva chiusa regolare a tratti contenuta in $A$; (3) il lavoro tra due punti non dipende dal cammino. In questo caso, per ogni curva da $P_1$ a $P_2$,

$$\int_\gamma F\cdot dr=U(P_2)-U(P_1).$$
:::

Il potenziale si trova integrando una componente alla volta. Nel piano si integra $P$ rispetto a $x$, aggiungendo una «costante» che può dipendere da $y$: $U=\int P\,dx+\varphi(y)$. Poi si deriva rispetto a $y$ e si impone $U_y=Q$: ne esce $\varphi'(y)$, e quindi $\varphi$. Se $\varphi'$ risultasse dipendere anche da $x$, il campo non sarebbe conservativo. Nello spazio si prosegue allo stesso modo con una funzione $\psi(z)$. Alla fine conviene sempre verificare che il gradiente di $U$ sia proprio $F$.

:::ex $F=(2xy+1,\ x^2+3y^2)$
Il campo è definito su tutto il piano e $P_y=2x=Q_x$, quindi (come vedremo tra poco) è conservativo. Integrando $P$ in $x$: $U=x^2y+x+\varphi(y)$. Derivando in $y$: $U_y=x^2+\varphi'(y)$, che deve valere $x^2+3y^2$, quindi $\varphi'=3y^2$ e $\varphi=y^3$. Il potenziale è $U=x^2y+x+y^3$, e il lavoro da $(0,0)$ a $(1,2)$, lungo qualunque curva, è $U(1,2)-U(0,0)=2+1+8=11$.
:::

All'esame questo è il modo di calcolare i lavori «brutti»: se la curva è complicata ma il campo è conservativo, bastano gli estremi. E se la curva è chiusa e il campo è conservativo, la circuitazione è zero.

## 7.3 Irrotazionale e conservativo

Come si riconosce un campo conservativo senza cercare il potenziale? Se $F=\nabla U$ con $U$ di classe $C^2$, il teorema di Schwarz dà $P_y=U_{xy}=U_{yx}=Q_x$: le derivate incrociate devono coincidere.

:::thm Condizione necessaria: irrotazionalità
Se $F\in C^1(A)$ è conservativo, allora è irrotazionale: $\operatorname{rot}F=0$. Nel piano questo vuol dire $P_y=Q_x$; nello spazio $R_y=Q_z$, $P_z=R_x$, $Q_x=P_y$.
:::

La condizione è facile da controllare, e serve soprattutto per dire di no: se il rotore non è nullo, il campo non è conservativo, e il lavoro va calcolato parametrizzando la curva (o con Green). Il viceversa è vero solo se il dominio non ha «buchi» attorno a cui il campo possa girare.

:::def Insieme semplicemente connesso [teoria]
Un aperto connesso $A$ è semplicemente connesso se ogni curva chiusa contenuta in $A$ si può restringere con continuità fino a un punto senza uscire da $A$. Nel piano vuol dire che $A$ non ha buchi.
:::

Sono semplicemente connessi il piano, lo spazio, i dischi, i semipiani e tutti gli insiemi convessi; non lo sono il piano senza l'origine e le corone circolari, dove una curva che gira attorno al buco non si può restringere senza attraversarlo. Nello spazio le cose sono diverse: $\mathbb R^3$ privato di un punto è semplicemente connesso (una curva può scavalcare il punto mancante), mentre $\mathbb R^3$ privato di una retta non lo è.

Negli appelli il dominio nello spazio è dato da disuguaglianze, e il modo sicuro di riconoscerlo è affettarlo con i piani $z=\text{costante}$. La distinzione che conta è tra **cavità** e **tunnel**. Una cavità è un pezzo tolto che resta chiuso dentro il solido, oppure un buco che si apre su una sola faccia, come una coppa scavata dall'alto: una curva che le gira attorno si sposta sopra o sotto e si restringe, e il dominio è semplicemente connesso. Il guscio $1<x^2+y^2+z^2<4$ e il cilindro $\{-1<z<1,\ x^2+y^2<4\}$ con una coppa $x^2+y^2\le z$ tolta dall'alto sono di questo tipo: nel secondo, per $z<0$ gli strati sono dischi pieni, e lì le curve si restringono. Un tunnel, invece, attraversa il solido da una faccia all'altra: se **ogni** strato è una corona, il buco va dal fondo al coperchio e il dominio non è semplicemente connesso. Sono tunnel il tubo $\{-1<z<1,\ 1<x^2+y^2<4\}$, la palla privata del cilindro $x^2+y^2\le1$ e la palla privata di un ellissoide che sporge sopra e sotto (per l'ellissoide si confrontano i semiassi con il raggio). Attenzione ai casi limite: in $\{0<z<1,\ z^2<x^2+y^2<4\}$ il buco è un cono con la punta sul piano $z=0$, ma quel piano non fa parte del dominio, ogni strato è una corona e il dominio ha un tunnel. Quando c'è un tunnel attorno all'asse $z$, il campo vortice $\left(\frac{-y}{x^2+y^2},\frac{x}{x^2+y^2},0\right)$ è il controesempio pronto: irrotazionale, con circuitazione $2\pi$ attorno al buco.

:::thm Irrotazionale su un semplicemente connesso [teoria]
Se $A$ è aperto e semplicemente connesso e $F\in C^1(A)$ è irrotazionale, allora $F$ è conservativo su $A$.
:::

L'esempio che mostra perché serve l'ipotesi sul dominio è il **campo vortice**

$$F=\left(\frac{-y}{x^2+y^2},\ \frac{x}{x^2+y^2}\right)\qquad\text{su }\mathbb R^2\setminus\{(0,0)\}.$$

È irrotazionale, perché $P_y=Q_x=\frac{y^2-x^2}{(x^2+y^2)^2}$. Ma sulla circonferenza unitaria antioraria, dove $x^2+y^2=1$, coincide con il campo $(-y,x)$ di 7.1, e la circuitazione vale $2\pi\neq0$. Quindi non è conservativo sul suo dominio, che ha un buco nell'origine. Su un semipiano che non contiene l'origine, invece, è conservativo (un potenziale è l'angolo polare $\theta$).

Il riassunto operativo è questo. Rotore non nullo: non conservativo. Rotore nullo su un dominio semplicemente connesso: conservativo, e si cerca il potenziale. Rotore nullo su un dominio con buchi: bisogna controllare la circuitazione attorno a ogni buco; se è zero attorno a tutti, il campo è conservativo.

## 7.4 Formula di Green

La formula di Green collega il lavoro lungo una curva chiusa nel piano all'integrale doppio del rotore sulla regione che la curva racchiude. Per enunciarla serve un verso di percorrenza preciso.

:::def Bordo orientato positivamente
Il bordo $\partial D$ di un dominio piano è orientato positivamente se, percorrendolo, il dominio resta a sinistra. Per un dominio senza buchi vuol dire senso antiorario; i bordi degli eventuali buchi vanno percorsi in senso orario.
:::

:::fig green
Bordo esterno in senso antiorario, bordo del buco in senso orario: chi cammina sul bordo ha sempre il dominio alla sua sinistra.
:::

:::thm Formula di Gauss–Green nel piano [teoria]
Sia $D\subset\mathbb R^2$ un dominio regolare (limitato, con bordo fatto di curve regolari a tratti), con $\partial D$ orientato positivamente, e siano $P,Q$ di classe $C^1$ su un aperto che contiene $D$. Allora

$$\oint_{\partial D}P\,dx+Q\,dy=\iint_D\big(Q_x-P_y\big)\,dx\,dy.$$
:::

In parole: la circuitazione sul bordo è uguale all'integrale del rotore sul dominio. L'intuizione è che il rotore misura quanto il campo gira attorno a ogni punto; sommando le piccole rotazioni di tutti i quadratini del dominio, i contributi sui lati interni si cancellano a coppie (ogni lato è percorso due volte in versi opposti) e resta solo il bordo esterno.

Prima di usare la formula vanno controllate due cose. La prima: la curva deve essere chiusa, e $P$ e $Q$ devono essere $C^1$ su tutto il dominio racchiuso; il campo vortice, per esempio, non è definito nell'origine, e Green non si applica al disco unitario (se lo si applicasse si troverebbe 0 invece di $2\pi$). La seconda: l'orientazione. Se la curva è percorsa in senso orario, la circuitazione è l'opposto dell'integrale doppio. Fatto questo, si calcola $Q_x-P_y$ e lo si integra sul dominio con i metodi del capitolo 5. Per $F=(-y,x)$ si ha $Q_x-P_y=2$, quindi la circuitazione sul bordo di qualunque dominio è il doppio della sua area: sul disco unitario $2\pi$, come trovato parametrizzando.

Con un campo che ha $Q_x-P_y=1$, Green calcola le aree con un integrale sul bordo:

$$\text{Area}(D)=\oint_{\partial D}x\,dy=-\oint_{\partial D}y\,dx=\frac12\oint_{\partial D}\big(x\,dy-y\,dx\big).$$

Per l'ellisse $\gamma(t)=(a\cos t,b\sin t)$ si ha $x\,y'-y\,x'=ab\cos^2t+ab\sin^2t=ab$, e l'area è $\frac12\int_0^{2\pi}ab\,dt=\pi ab$.

Quando la curva non è chiusa Green non si applica direttamente, ma si può usare lo stesso: si chiude la curva con un segmento, si applica Green al dominio ottenuto, e si sottrae il lavoro lungo il segmento aggiunto, che di solito è facile. È la strategia giusta quando il campo ha rotore semplice e la curva è scomoda da parametrizzare.

La stessa formula, applicata al campo ruotato $(-Q,P)$, dà il flusso attraverso il bordo, cioè quanto campo esce dal dominio. Se $n$ è la normale esterna, sul bordo percorso in senso antiorario si ha $F\cdot n\,ds=P\,dy-Q\,dx$, e Green trasforma questo integrale nell'integrale della divergenza.

:::thm Teorema della divergenza nel piano
Con le ipotesi della formula di Green, il flusso di $F=(P,Q)$ uscente da $D$, con $n$ versore normale esterno, è

$$\oint_{\partial D}F\cdot n\,ds=\iint_D\operatorname{div}F\,dx\,dy=\iint_D\big(P_x+Q_y\big)\,dx\,dy.$$
:::

Le due formule si distinguono dalla parola chiave: **circuitazione** o lavoro lungo il bordo vuol dire rotore $Q_x-P_y$; **flusso uscente** vuol dire divergenza $P_x+Q_y$. Per $F=(x^3,y^3)$ sul disco di raggio 2 la divergenza è $3(x^2+y^2)$, e in polari il flusso è $\int_0^{2\pi}\!\int_0^2 3r^3\,dr\,d\theta=24\pi$, senza toccare il bordo. Anche qui vale l'avvertenza sulle ipotesi: $F=\frac{(x,y)}{x^2+y^2}$ ha divergenza nulla fuori dall'origine, ma il suo flusso uscente dalla circonferenza unitaria è $2\pi$, perché l'origine sta dentro il disco.

:::exam
Quasi due quesiti per prova, e il lavoro di un campo conservativo è tra i tipi più chiesti di tutto lo scritto (14 appelli su 19). Le domande tipiche: trovare il potenziale di un campo o il valore dei parametri che lo rendono conservativo, calcolare un lavoro (con il potenziale se il campo è conservativo, parametrizzando altrimenti), e calcolare una circuitazione con Green su un triangolo, un rettangolo o un disco, facendo attenzione al verso. Negli appelli del 2023 torna più volte un Vero/Falso su un dominio dello spazio («irrotazionale su $D$ implica conservativo?»), da decidere distinguendo cavità e tunnel come in 7.3; e compare il flusso uscente nel piano, che si calcola con la divergenza e non con il rotore. Nei Vero/Falso torna sempre il campo vortice: irrotazionale non basta se il dominio ha un buco.
:::
