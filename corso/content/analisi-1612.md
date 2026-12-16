# Compito del 16 dicembre 2026: i tredici quesiti
# Ogni quesito: intestazione con i campi, riga "---", poi la spiegazione.
# tua = risposta data (vuota se non data), giusta = risposta corretta, giorno = il giorno del piano che la rinforza.

@q 1
tipo: vf
cap: 1
tema: Limite che non esiste (stesso grado)
testo: $\displaystyle\lim_{(x,y)\to(0,2)}\frac{x\,(y-2)}{x^2+(y-2)^2}=1$
tua: F
giusta: F
giorno: 3
---
**Falso.** Numeratore e denominatore hanno lo stesso grado in $(x,\,y-2)$: di solito vuol dire che il limite non esiste.
+ Poni $u=y-2$: serve il limite di $\dfrac{xu}{x^2+u^2}$ in $(0,0)$.
+ Lungo la retta $u=mx$ il quoziente vale $\dfrac{m}{1+m^2}$, che dipende da $m$.
= Con $m=0$ vale $0$, con $m=1$ vale $\frac12$: due valori diversi, il limite non esiste e non può valere $1$.

@q 2
tipo: vf
cap: 5
tema: Scambio dell'ordine di integrazione
testo: Sia $D:=\{(x,y)\in\mathbb R^2:\ 0\le y\le 2,\ 0\le x\le \frac{y^2}{2}\}$ e sia $f:D\to\mathbb R$ continua. Allora $\displaystyle\iint_D f(x,y)\,dx\,dy=\int_0^2\Big(\int_{\sqrt{2x}}^{2}f(x,y)\,dy\Big)dx$.
tua: V
giusta: V
giorno: 11
---
**Vero.** Il dominio sta fra l'asse $y$ e la parabola $x=\frac{y^2}{2}$, sotto la retta $y=2$.
+ La $x$ va da $0$ fino al valore massimo di $\frac{y^2}2$, cioè $\frac{2^2}{2}=2$.
+ Per ogni $x$ fissato la $y$ parte dalla parabola, $y=\sqrt{2x}$, e arriva alla retta $y=2$.
= Gli estremi della formula sono quelli giusti. Controllo: l'area vale $\frac43$ in entrambi gli ordini.

@q 3
tipo: vf
cap: 9
tema: Risonanza nel metodo di somiglianza
testo: L'equazione differenziale $y''+9y=\cos(3t)$ ammette una soluzione particolare della forma $y_p(t)=A\sin(3t)+B\cos(3t)$, con $A,B\in\mathbb R$ costanti.
tua: V
giusta: F
giorno: 19
---
**Falso.** Qui si è perso un punto, e la regola si impara in un minuto.
+ Il polinomio caratteristico di $y''+9y=0$ è $\lambda^2+9$, con radici $\lambda=\pm3i$.
+ Il termine noto è $\cos(3t)$: la sua frequenza è $\pm3i$, la stessa delle radici. È **risonanza**.
+ In risonanza la forma da cercare si moltiplica per $t$: $y_p=t\,(A\sin3t+B\cos3t)$.
+ Controllo: $A\sin3t+B\cos3t$ risolve già l'omogenea, quindi $y''+9y=0\ne\cos3t$ per ogni $A,B$.
= La forma proposta non può funzionare. Una soluzione vera è $y_p=\frac16\,t\sin3t$.
:::ricorda
Prima si calcolano le radici di $\chi(\lambda)$. Se il termine noto è $e^{\mu t}\cos\nu t$ (o seno) e $\mu\pm i\nu$ è una radice, si moltiplica per $t$.
:::

@q 4
tipo: vf
cap: 7
tema: Circuitazione attorno a una singolarità
testo: Sia $\vec F(x,y)=\Big(\dfrac{-y}{9x^2+4y^2},\ \dfrac{x}{9x^2+4y^2}\Big)$ definito su $\mathbb R^2\setminus\{(0,0)\}$ e sia $\vec\gamma$ l'ellisse di equazione $\dfrac{x^2}{4}+\dfrac{y^2}{9}=1$, percorsa una volta in senso antiorario. Allora $\displaystyle\int_{\vec\gamma}\langle\vec F,\vec T\rangle\,ds=\dfrac{\pi}{6}$.
tua:
giusta: F
giorno: 15
---
**Falso**: l'integrale vale $\frac{\pi}{3}$. Lasciare in bianco ha dato $0$ punti. Rispondere sarebbe valso $+1$.
+ Sull'ellisse $x=2\cos t$, $y=3\sin t$, e il denominatore è costante: $9x^2+4y^2=36\cos^2t+36\sin^2t=36$.
+ $\vec\gamma'(t)=(-2\sin t,\ 3\cos t)$ e $\vec F=\dfrac{(-3\sin t,\ 2\cos t)}{36}$.
+ $\langle\vec F,\vec\gamma'\rangle=\dfrac{6\sin^2t+6\cos^2t}{36}=\dfrac16$.
= $\displaystyle\int_0^{2\pi}\frac16\,dt=\frac{\pi}{3}\ne\frac{\pi}{6}$.
:::ricorda
Il campo è irrotazionale ($\partial_xQ=\partial_yP$), ma non conservativo su $\mathbb R^2\setminus\{(0,0)\}$: la circuitazione intorno al buco non è $0$. Scorciatoia: per $\dfrac{(-y,\,x)}{\alpha x^2+\beta y^2}$ la circuitazione antioraria attorno all'origine vale $\dfrac{2\pi}{\sqrt{\alpha\beta}}$; qui $\dfrac{2\pi}{6}=\dfrac\pi3$.
:::

@q 5
tipo: vf
cap: 3
tema: Hessiana nulla e sella
testo: La funzione $f(x,y)=x^4-y^4$ ha in $(0,0)$ un punto critico con matrice hessiana nulla, e $(0,0)$ è un punto di sella per $f$.
tua: V
giusta: V
giorno: 8
---
**Vero.**
+ $\nabla f=(4x^3,\,-4y^3)$ si annulla in $(0,0)$, e l'hessiana $\operatorname{diag}(12x^2,\,-12y^2)$ è nulla lì: il test dell'hessiana non decide.
+ Si guarda $f$ direttamente: sull'asse $x$ vale $x^4>0$, sull'asse $y$ vale $-y^4<0$.
= In ogni intorno ci sono valori sopra e sotto $f(0,0)=0$: è una sella.

@q 6
tipo: vf
cap: 2
tema: Derivata direzionale con il gradiente
testo: Sia $A$ aperto di $\mathbb R^2$, sia $f:A\to\mathbb R$ differenziabile in $P\in A$ con $\dfrac{\partial f}{\partial y}(P)=2$. Se, posto $\vec v=\Big(\dfrac1{\sqrt2},-\dfrac1{\sqrt2}\Big)$, si ha $\dfrac{\partial f}{\partial\vec v}(P)=0$, allora $\dfrac{\partial f}{\partial x}(P)=2$.
tua: V
giusta: V
giorno: 4
---
**Vero.** Se $f$ è differenziabile in $P$, la derivata direzionale è il prodotto scalare con il gradiente.
+ $\dfrac{\partial f}{\partial\vec v}(P)=\nabla f(P)\cdot\vec v=\dfrac{f_x(P)-f_y(P)}{\sqrt2}$.
+ Questo vale $0$, quindi $f_x(P)=f_y(P)$.
= Poiché $f_y(P)=2$, anche $f_x(P)=2$.

@q 7
tipo: mc
cap: 3
tema: Punti critici e loro natura
testo: Si consideri la funzione $f(x,y)=2x^3+3y^2-6xy-12x$ su $\mathbb R^2$. Allora vale che
o1: ha un punto di massimo relativo in $(-1,-1)$, un punto di minimo relativo in $(2,2)$ e $f(2,2)=-20$
o2: ha minimo assoluto su $\mathbb R^2$, in cui $f$ vale $-20$
o3: ha un punto di minimo relativo in $(2,2)$ e un punto di sella in $(-1,-1)$
o4: Nessuna delle precedenti
tua: 3
giusta: 3
giorno: 8
---
**Opzione 3.**
+ $f_x=6x^2-6y-12$ e $f_y=6y-6x$. Da $f_y=0$ segue $y=x$.
+ Sostituendo, $6x^2-6x-12=0$, cioè $x^2-x-2=0$: $x=2$ oppure $x=-1$. Punti critici $(2,2)$ e $(-1,-1)$.
+ Hessiana $\begin{pmatrix}12x&-6\\-6&6\end{pmatrix}$, con determinante $72x-36$.
+ In $(2,2)$: determinante $108>0$ e $f_{xx}=24>0$, minimo relativo, con $f(2,2)=16+12-24-24=-20$.
= In $(-1,-1)$ il determinante è $-108<0$: sella. Il minimo assoluto non c'è, perché $f\to-\infty$ per $x\to-\infty$ con $y=0$.

@q 8
tipo: mc
cap: 10
tema: Insieme di convergenza di una serie di potenze
testo: Si consideri la serie di potenze $\displaystyle\sum_{n=1}^{+\infty}\frac{n}{n^2+2}\,\frac{(x-1)^n}{3^n}$. Allora vale che
o1: Il raggio di convergenza è $R=\frac13$
o2: La serie converge assolutamente in $[-2,4]$
o3: Il più ampio insieme di convergenza puntuale è $(-2,4]$
o4: Nessuna delle precedenti
tua: 4
giusta: 4
giorno: 21
---
**Opzione 4.** Tutte e tre le affermazioni sono false.
+ Il coefficiente è $a_n=\dfrac{n}{(n^2+2)\,3^n}$ e il rapporto $\dfrac{a_{n+1}}{a_n}\to\dfrac13$: il raggio è $R=3$ (non $\frac13$) e il centro è $1$. L'intervallo aperto è $(-2,4)$.
+ In $x=4$ la serie è $\sum\dfrac{n}{n^2+2}\sim\sum\dfrac1n$: diverge.
+ In $x=-2$ è $\sum(-1)^n\dfrac{n}{n^2+2}$: a segni alterni, con termini che tendono a $0$ decrescendo (Leibniz). Converge, ma non assolutamente.
= Convergenza puntuale: $[-2,4)$. Convergenza assoluta: $(-2,4)$. Nessuna delle opzioni 1, 2, 3 è questa.

@q 9
tipo: mc
cap: 6
tema: Integrale curvilineo di prima specie
testo: Sia $\vec\gamma:[0,3]\to\mathbb R^3$ la curva $\vec\gamma(t)=\big(t,\ t^2,\ \tfrac23t^3\big)$. Detta $J=\displaystyle\int_{\vec\gamma}x\,ds$, vale che
o1: $J=45$
o2: $J=\dfrac{81}{2}$
o3: $J=0$
o4: Nessuna delle precedenti
tua: 2
giusta: 1
giorno: 13
---
**Opzione 1.** Il punto è l'elemento di lunghezza $ds=|\vec\gamma'(t)|\,dt$.
+ $\vec\gamma'(t)=(1,\ 2t,\ 2t^2)$, quindi $|\vec\gamma'|^2=1+4t^2+4t^4=(1+2t^2)^2$.
+ La radice sparisce: $|\vec\gamma'|=1+2t^2$, cioè $ds=(1+2t^2)\,dt$.
+ Sulla curva $x=t$, quindi $J=\displaystyle\int_0^3t\,(1+2t^2)\,dt=\Big[\frac{t^2}{2}+\frac{t^4}{2}\Big]_0^3$.
= $J=\frac92+\frac{81}2=45$.
:::attenzione
L'opzione $\frac{81}2$ è ciò che resta se come velocità si prende $2t^2$ al posto di $1+2t^2$: $\int_0^3t\cdot2t^2\,dt=\frac{81}{2}$, e manca il pezzo $\int_0^3t\,dt=\frac92$. Quando sotto radice c'è un quadrato perfetto, la velocità è tutta l'espressione, non una parte.
:::

@q 10
tipo: mc
cap: 9
tema: Equazione del secondo ordine con risonanza
testo: L'equazione differenziale $y''+2y'-3y=8e^{-3t}$
o1: ammette come soluzione $y(t)=(2-2t)\,e^{-3t}$
o2: non ammette soluzioni limitate in $[0,+\infty)$
o3: ammette soluzioni limitate in $(-\infty,0]$
o4: Nessuna delle precedenti
tua: 1
giusta: 1
giorno: 19
---
**Opzione 1.**
+ Polinomio caratteristico $\lambda^2+2\lambda-3=(\lambda+3)(\lambda-1)$: radici $-3$ e $1$.
+ Il termine noto è $e^{-3t}$ e $-3$ è una radice semplice: serve il fattore $t$, $y_p=K\,t\,e^{-3t}$, con $K=\dfrac{8}{2\mu+a}=\dfrac{8}{-6+2}=-2$.
+ Integrale generale: $y=c_1e^{-3t}+c_2e^{t}-2t\,e^{-3t}$.
+ Con $c_1=2$ e $c_2=0$ si ottiene $(2-2t)\,e^{-3t}$: l'opzione 1 è vera.
= L'opzione 2 è falsa ($c_2=0$ dà una soluzione che tende a $0$). La 3 è falsa ($-2t\,e^{-3t}$ esplode per $t\to-\infty$, e $e^t$ da sola non basta a compensarla).

@q 11
tipo: mc
cap: 5
tema: Integrale in coordinate polari
testo: Calcolare $I=\displaystyle\iint_D\frac{x-y}{(x^2+y^2)^{3/2}}\,dx\,dy$, dove $D=\{(x,y)\in\mathbb R^2:\ 1\le x^2+y^2\le e^4,\ 0\le x\le y\}$.
o1: $I=1-\sqrt2$
o2: $I=e^2-1$
o3: $I=2-2\sqrt2$
o4: Nessuna delle precedenti
tua: 2
giusta: 3
giorno: 11
---
**Opzione 3.** È un integrale in polari: la potenza di $x^2+y^2$ e il dominio fatto di cerchi e rette per l'origine lo dicono. Il giorno 11 lo spiega passo per passo.
+ Dominio: $1\le\rho\le e^2$ e $\frac\pi4\le\theta\le\frac\pi2$.
+ Integranda per $\rho$: $\dfrac{\rho(\cos\theta-\sin\theta)}{\rho^3}\cdot\rho=\dfrac{\cos\theta-\sin\theta}{\rho}$.
+ Parte radiale: $\displaystyle\int_1^{e^2}\frac{d\rho}{\rho}=2$. Parte angolare: $\displaystyle\int_{\pi/4}^{\pi/2}(\cos\theta-\sin\theta)\,d\theta=1-\sqrt2$.
= $I=2\,(1-\sqrt2)=2-2\sqrt2$.

@q 12
tipo: mc
cap: 7
tema: Campo conservativo con parametri
testo: Siano $a,b\in\mathbb R$ e si consideri il campo vettoriale $\vec F_{a,b}:\mathbb R^2\to\mathbb R^2$, $\vec F_{a,b}(x,y)=\big(ye^x+axy^2+3x^2,\ e^x+bx^2y\big)$. Allora vale che
o1: $\vec F_{a,b}$ è conservativo su $\mathbb R^2$ se e solo se $b=0$
o2: Per $a=b=1$, il lavoro di $\vec F_{1,1}$ lungo $\vec\gamma(t)=(t\cos t,\ t\sin t)$, $t\in[0,2\pi]$, vale $(2\pi)^3$
o3: Per $a=b=2$, un potenziale di $\vec F_{2,2}$ è $U(x,y)=ye^x+2x^2y^2+x^3+y^3$
o4: Nessuna delle precedenti
tua: 2
giusta: 2
giorno: 14
---
**Opzione 2.**
+ Rotore: $\partial_xQ-\partial_yP=(e^x+2bxy)-(e^x+2axy)=2xy\,(b-a)$. Il campo è conservativo su $\mathbb R^2$ se e solo se $a=b$. L'opzione 1 è falsa.
+ Per $a=b=1$ un potenziale è $U=ye^x+\frac{x^2y^2}{2}+x^3$: infatti $U_x=ye^x+xy^2+3x^2$ e $U_y=e^x+x^2y$.
+ Il lavoro è $U(\vec\gamma(2\pi))-U(\vec\gamma(0))$, con $\vec\gamma(2\pi)=(2\pi,0)$ e $\vec\gamma(0)=(0,0)$.
= $U(2\pi,0)-U(0,0)=(2\pi)^3-0$. L'opzione 2 è vera. La 3 è falsa: per $a=b=2$ il potenziale è $ye^x+x^2y^2+x^3$, senza $y^3$.

@q 13
tipo: mc
cap: 5
tema: Integrale triplo in coordinate cilindriche
testo: Sia $V:=\{(x,y,z)\in\mathbb R^3:\ 2(x^2+y^2)\le z\le 3-\sqrt{x^2+y^2}\}$. Calcolare $I=\displaystyle\iiint_Vz\,dx\,dy\,dz$.
o1: $I=\dfrac{25\pi}{12}$
o2: $I=\dfrac{4\pi}{3}$
o3: $I=\dfrac{3\pi}{4}$
o4: Nessuna delle precedenti
tua:
giusta: 1
giorno: 12
---
**Opzione 1.** Il solido ha un asse di simmetria, l'asse $z$: coordinate cilindriche, con $dx\,dy\,dz=\rho\,d\rho\,d\theta\,dz$.
+ Le due superfici sono $z=2\rho^2$ e $z=3-\rho$. Si incontrano dove $2\rho^2=3-\rho$, cioè $2\rho^2+\rho-3=0$, con $\rho=1$ (l'altra radice è negativa).
+ Il solido sta sopra il paraboloide e sotto il cono: $0\le\rho\le1$, $2\rho^2\le z\le3-\rho$, $0\le\theta\le2\pi$.
+ $\displaystyle I=2\pi\int_0^1\rho\Big[\frac{z^2}{2}\Big]_{2\rho^2}^{3-\rho}d\rho=\pi\int_0^1\rho\,\big((3-\rho)^2-4\rho^4\big)\,d\rho$.
+ $\displaystyle\int_0^1(9\rho-6\rho^2+\rho^3-4\rho^5)\,d\rho=\frac92-2+\frac14-\frac23=\frac{25}{12}$.
= $I=\dfrac{25\pi}{12}$.
