## insiemi
titolo: Insiemi aperti, chiusi, compatti
cap: 1
sec: 1.1 1.2 1.3

### In breve
Prima dei limiti serve sapere dove si lavora: come si misura la distanza fra due punti e che tipo di insieme è il dominio.

### La teoria
- Norma $\|x\|=\sqrt{x_1^2+\dots+x_n^2}$, distanza $\|x-y\|$, palla aperta $B_r(x_0)=\{x:\|x-x_0\|<r\}$.
- Cauchy–Schwarz: $|x\cdot y|\le\|x\|\,\|y\|$. Disuguaglianza triangolare: $\|x+y\|\le\|x\|+\|y\|$.
- Un punto è **interno** se una palla attorno a lui sta tutta nell'insieme. L'insieme è **aperto** se tutti i punti sono interni, **chiuso** se contiene la sua frontiera, **limitato** se sta dentro una palla, **compatto** se è chiuso e limitato.

### In pratica
Il dominio si trova mettendo a sistema le condizioni (radicando $\ge0$, denominatore $\ne0$, argomento del logaritmo $>0$) e disegnandole. Disuguaglianze strette danno un insieme aperto, larghe un insieme chiuso. Le curve di livello sono gli insiemi $f(x,y)=c$.

### Attenzione
Aperto e chiuso non sono contrari: $\mathbb R^n$ è entrambi, $[0,1)$ non è nessuno dei due. Un insieme chiuso ma illimitato, come un semipiano, non è compatto.

## limiti-negare
titolo: Limiti: quando non esistono
cap: 1
sec: 1.4 1.5

### In breve
Il limite esiste solo se ogni cammino verso il punto dà lo stesso valore. Per dire che non esiste basta trovarne due diversi.

### La teoria
- $\lim_{x\to x_0}f(x)=\ell$ significa: per ogni $\varepsilon>0$ esiste $\delta>0$ tale che $0<\|x-x_0\|<\delta\Rightarrow|f(x)-\ell|<\varepsilon$.
- **Restrizione:** se il limite esiste, lo stesso valore si ottiene lungo ogni curva che arriva al punto.
- Il contrario è falso: lo stesso limite su tutte le rette non basta a dire che il limite esiste.

### In pratica
1. Prova le rette $y=mx$. Se il risultato dipende da $m$, il limite non esiste.
2. Se tutte le rette danno $0$, prova una parabola ($y=x^2$ oppure $x=y^2$).
3. Guarda i gradi: numeratore e denominatore dello stesso grado di solito vogliono dire «non esiste».

**Esempio.** $\dfrac{xy}{x^2+y^2}$ lungo $y=mx$ vale $\dfrac{m}{1+m^2}$: dipende da $m$, quindi il limite nell'origine non esiste.

### Attenzione
$\dfrac{x^2y}{x^4+y^2}$ vale $0$ su ogni retta ma $\tfrac12$ sulla parabola $y=x^2$: le rette da sole non provano mai che il limite esiste.

## limiti-esistere
titolo: Limiti: dimostrare che esistono
cap: 1
sec: 1.6

### In breve
Per provare che un limite esiste serve una stima che non dipenda dal cammino.

### La teoria
- **Confronto:** se $|f|\le g\,h$ con $g$ limitata e $h\to0$, allora $f\to0$.
- **Polari** $x=\rho\cos\theta,\ y=\rho\sin\theta$: se $|f|\le\omega(\rho)$ con $\omega(\rho)\to0$ indipendente da $\theta$, il limite in $(0,0)$ è $0$.
- Stime utili: $|x|\le\sqrt{x^2+y^2}$ e $|xy|\le\tfrac12(x^2+y^2)$.

### In pratica
**Esempio.** Per $\dfrac{x^3}{x^2+y^2}$ nell'origine:

$$\left|\frac{x^3}{x^2+y^2}\right|=|x|\cdot\frac{x^2}{x^2+y^2}\le|x|\to0.$$

Il secondo fattore è limitato da $1$, quindi il limite vale $0$.

### Attenzione
Controllare le rette non è una dimostrazione. La stima deve valere in un intorno del punto e non deve dipendere dall'angolo.

## continuita
titolo: Continuità e teorema di Weierstrass
cap: 1
sec: 1.7

### In breve
Una funzione è continua in un punto se il limite coincide con il valore. Su un insieme compatto una funzione continua ha sempre massimo e minimo.

### La teoria
- $f$ è continua in $x_0$ se $\lim_{x\to x_0}f(x)=f(x_0)$. Somme, prodotti, quozienti (con denominatore $\ne0$) e composizioni di funzioni continue sono continue.
- **Weierstrass:** se $f$ è continua su un compatto $K$, esistono il massimo e il minimo assoluti di $f$ su $K$.
- Le tre ipotesi servono tutte: $f(x)=x$ su $(0,1)$ (non chiuso) o su $[0,+\infty)$ (non limitato) non ha massimo.

### In pratica
Per una funzione a tratti: fuori dal punto di raccordo è continua perché è elementare. Nel punto di raccordo si calcola il limite (percorsi per negarlo, stima o polari per provarlo) e lo si confronta con il valore assegnato.

### Attenzione
Weierstrass garantisce che massimo e minimo esistono. Non dice dove sono né come trovarli.

## derivate
titolo: Derivate parziali e direzionali
cap: 2
sec: 2.1 2.2

### In breve
La derivata parziale è la pendenza lungo un asse, la direzionale la pendenza lungo una direzione qualunque. Il gradiente le riassume tutte.

### La teoria
- $f_x(x_0,y_0)=\lim_{t\to0}\dfrac{f(x_0+t,y_0)-f(x_0,y_0)}{t}$: si deriva in $x$ tenendo $y$ fermo. Il gradiente è $\nabla f=(f_x,f_y)$.
- Derivata direzionale lungo il versore $v$: $\partial_vf(x_0)=\lim_{t\to0}\dfrac{f(x_0+tv)-f(x_0)}{t}$.
- Se $f$ è differenziabile, $\partial_vf=\nabla f\cdot v$. Il gradiente indica la direzione di massima crescita, e quella crescita massima vale $\|\nabla f\|$.

### In pratica
Fuori dal punto di raccordo si deriva con le regole. Nel punto di raccordo di una funzione a tratti si usa la definizione, per esempio $f_x(0,0)=\lim_{h\to0}\dfrac{f(h,0)-f(0,0)}{h}$.

### Attenzione
La formula $\nabla f\cdot v$ vale solo se $f$ è differenziabile: con le sole derivate parziali può essere falsa.

## differenziabilita
titolo: Differenziabilità e implicazioni
cap: 2
sec: 2.3 2.4

### In breve
Differenziabile vuol dire che, vicino al punto, la funzione si approssima bene con un piano. È la proprietà più forte della catena.

### La teoria
- $f$ è differenziabile in $x_0$ se $\displaystyle\lim_{h\to0}\frac{f(x_0+h)-f(x_0)-\nabla f(x_0)\cdot h}{\|h\|}=0$.
- **Differenziale totale:** se le derivate parziali esistono e sono continue in un intorno di $x_0$ ($f\in C^1$), allora $f$ è differenziabile.
- La catena: $C^1\Rightarrow$ differenziabile $\Rightarrow$ continua e con tutte le derivate direzionali. **Nessuna freccia si inverte.**

### In pratica
Per una funzione a tratti nell'origine: (1) calcola $f_x(0,0)$ e $f_y(0,0)$; (2) scrivi il limite qui sopra con $h=(h,k)$; (3) se vale $0$ è differenziabile, altrimenti no.

### Attenzione
Con le derivate parziali esistenti una funzione può non essere nemmeno continua: $\dfrac{xy}{x^2+y^2}$ con $f(0,0)=0$ ha $f_x(0,0)=f_y(0,0)=0$ ma non è continua nell'origine.

## piano-tangente
titolo: Piano tangente
cap: 2
sec: 2.5

### In breve
È il piano che approssima il grafico in un punto in cui $f$ è differenziabile.

### La teoria
- $z=f(x_0,y_0)+f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0)$.
- Il vettore normale al grafico è $(-f_x,-f_y,1)$.
- Esiste solo se $f$ è differenziabile nel punto.

### In pratica
**Esempio.** $f=x^2y$ in $(1,2)$: $f=2$, $f_x=2xy=4$, $f_y=x^2=1$. Quindi $z=2+4(x-1)+(y-2)=4x+y-4$.

### Attenzione
Il termine $f(x_0,y_0)$ si dimentica spesso. Per una superficie di livello $F(x,y,z)=0$ la normale è $\nabla F$.

## a-tratti
titolo: Funzione a tratti nell'origine
cap: 2
sec: 2.6

### In breve
È il quesito più frequente del capitolo 2: una funzione con una formula fuori dall'origine e un valore assegnato nell'origine. Si chiede se è continua, derivabile, differenziabile.

### La teoria
- Per un rapporto di polinomi omogenei il **grado totale** è il grado del numeratore meno quello del denominatore (il denominatore si annulla solo nell'origine).
- Grado totale $0$: di solito non è continua, perché il limite dipende dalla direzione.
- Grado totale $>0$: tende a $0$, quindi con $f(0,0)=0$ è continua.
- Grado totale $1$: continua ma, se non è lineare, **non** differenziabile. Grado totale $>1$: differenziabile.

### In pratica
1. Leggi il grado e decidi la continuità (conferma con $y=mx$ o con una stima).
2. Calcola $f_x(0,0)$ e $f_y(0,0)$ con la definizione.
3. Per la differenziabilità studia $\dfrac{f(h,k)-f_xh-f_yk}{\sqrt{h^2+k^2}}$.

### Attenzione
Le proprietà sono a catena: se non è continua non può essere differenziabile. Controlla la continuità per prima.

## schwarz
titolo: Derivate seconde e funzioni composte
cap: 2
sec: 2.7

### In breve
Le derivate seconde formano l'Hessiana. Schwarz dice quando le derivate miste sono uguali, la regola della catena deriva le funzioni composte.

### La teoria
- **Schwarz:** se $f\in C^2$ in un intorno di $x_0$, allora $f_{xy}=f_{yx}$ e l'Hessiana è simmetrica.
- **Catena:** $\dfrac{d}{dt}f(x(t),y(t))=f_x\,x'(t)+f_y\,y'(t)$.
- Taylor al secondo ordine: $f(x_0+h)=f(x_0)+\nabla f\cdot h+\tfrac12\,h^TH_fh+o(\|h\|^2)$.

### In pratica
Per $f(x(t),y(t))$ calcola $f_x$ e $f_y$ nel punto $(x(t),y(t))$ e moltiplica per $x'(t)$ e $y'(t)$.

### Attenzione
Senza la continuità delle derivate seconde le derivate miste possono essere diverse.

## fermat
titolo: Punti critici e teorema di Fermat
cap: 3
sec: 3.1

### In breve
Dove cercare gli estremi: dove il gradiente si annulla, oppure dove la funzione non è derivabile.

### La teoria
- **Fermat:** se $x_0$ è interno, di massimo o minimo locale e $f$ è derivabile in $x_0$, allora $\nabla f(x_0)=0$.
- I punti con $\nabla f=0$ si dicono **critici**: la condizione è necessaria, non sufficiente. Un punto critico che non è un estremo è una **sella**.
- Altri candidati: i punti in cui $f$ non è derivabile (valori assoluti, radici) e i punti di frontiera.

### In pratica
Risolvi $\nabla f=0$ **fattorizzando**: dividere per $x$ fa perdere la soluzione $x=0$. Poi classifica i punti con l'Hessiana (scheda successiva).

### Attenzione
$x^2-y^2$ ha gradiente nullo nell'origine, che non è né massimo né minimo. E $|x|+y^2$ ha il minimo nell'origine, dove il gradiente non esiste.

## hessiana
titolo: Hessiana e forme quadratiche
cap: 3
sec: 3.2 3.3

### In breve
In un punto critico il segno della forma quadratica data dall'Hessiana decide il tipo di punto.

### La teoria
- $H=\begin{pmatrix}f_{xx}&f_{xy}\\f_{xy}&f_{yy}\end{pmatrix}$, con $\det H=f_{xx}f_{yy}-f_{xy}^2$.
- $\det H>0$ e $f_{xx}>0$: minimo locale. $\det H>0$ e $f_{xx}<0$: massimo locale.
- $\det H<0$: sella. $\det H=0$: il test non decide.
- Nell'origine l'Hessiana si legge dai termini di grado $2$: con $ax^2+2bxy+cy^2$ vale $\begin{pmatrix}2a&2b\\2b&2c\end{pmatrix}$.

### In pratica
**Esempio.** $f=x^3+y^3-3xy$. Il gradiente è $(3x^2-3y,\ 3y^2-3x)$ e i punti critici sono $(0,0)$ e $(1,1)$. Qui $\det H=36xy-9$: in $(0,0)$ vale $-9$ (sella), in $(1,1)$ vale $27$ con $f_{xx}=6>0$ (minimo).

### Attenzione
Con un parametro, la forma $ax^2+2bxy+cy^2$ è definita se $ac-b^2>0$: coefficienti positivi non bastano se il termine misto è grande.

## casi-dubbi
titolo: Casi dubbi e valori assoluti
cap: 3
sec: 3.4

### In breve
Se $\det H=0$ o la funzione contiene moduli, l'Hessiana non basta: si studia direttamente il segno di $f(x)-f(x_0)$.

### La teoria
- Con $\det H=0$ guarda $\Delta=f(x)-f(x_0)$ vicino al punto. $\Delta\ge0$ ovunque: minimo. $\Delta\le0$: massimo. Due curve su cui ha segno opposto: sella.
- Tre esempi nell'origine con $\det H=0$: $x^4+y^4$ minimo, $x^2-y^4$ sella, $x^2+y^3$ sella.
- Con i moduli: dividi il piano in regioni, togli i moduli e controlla a parte le curve dove un modulo si annulla.

### In pratica
Per negare un estremo basta una curva su cui $\Delta$ cambia segno.

### Attenzione
Le rette ingannano come nei limiti: $x^2-3xy^2+2y^4$ è positiva su ogni retta, ma si fattorizza come $(x-y^2)(x-2y^2)$ ed è negativa tra le parabole $x=y^2$ e $x=2y^2$.

## assoluti
titolo: Massimo e minimo assoluti
cap: 3
sec: 3.5

### In breve
Su un compatto si raccolgono tutti i candidati e si confrontano i valori.

### La teoria
- Weierstrass garantisce massimo e minimo se $f$ è continua e $K$ è chiuso e limitato.
- Candidati: (1) i punti critici interni, (2) i punti interni di non derivabilità, (3) i punti del bordo, studiando ogni pezzo con una parametrizzazione, vertici compresi.
- Massimo e minimo sono il valore più grande e quello più piccolo tra tutti i candidati.

### In pratica
Parametrizzazioni del bordo: segmento $P+t(Q-P)$ con $t\in[0,1]$; circonferenza $(x_0+R\cos t,\ y_0+R\sin t)$; ellisse $(a\cos t,\ b\sin t)$; grafico $(t,g(t))$. Poi si studia $g(t)=f(x(t),y(t))$: $g'(t)=0$ più gli estremi di $t$.

**Trucchi.** Sulla circonferenza $x^2+y^2=r^2$ la funzione $ax+by$ ha massimo $r\sqrt{a^2+b^2}$. Su $x^2+y^2=1$ vale $xy=\tfrac12\sin2t$.

### Attenzione
L'Hessiana qui non serve: un punto critico interno può non essere né il massimo né il minimo assoluto. Non dimenticare i vertici.

## jacobiana
titolo: Jacobiana e regola della catena
cap: 4
sec: 4.1 4.2

### In breve
La jacobiana è il «gradiente» delle funzioni a valori vettoriali. Con lei la regola della catena diventa un prodotto di matrici.

### La teoria
- Per $F:\mathbb R^n\to\mathbb R^m$, $J_F$ è la matrice $m\times n$ la cui riga $i$ è $\nabla F_i$.
- Catena: $J_{G\circ F}(x)=J_G(F(x))\,J_F(x)$. L'ordine dei fattori conta.
- Il determinante della jacobiana è il fattore che compare nei cambi di variabile.

### In pratica
Scrivi $J_F$, calcola $J_G$ nel punto $F(x)$, moltiplica le due matrici.

### Attenzione
$J_G$ si calcola in $F(x)$, non in $x$. Le dimensioni delle matrici devono combaciare.

## polari
titolo: Coordinate polari ed ellittiche
cap: 4
sec: 4.3

### In breve
Si cambiano le variabili quando il dominio o la funzione sono circolari.

### La teoria
- Polari: $x=\rho\cos\theta,\ y=\rho\sin\theta$, con $dx\,dy=\rho\,d\rho\,d\theta$.
- Con centro in $(x_0,y_0)$: $x=x_0+\rho\cos\theta,\ y=y_0+\rho\sin\theta$.
- Ellittiche: $x=a\rho\cos\theta,\ y=b\rho\sin\theta$, con $dx\,dy=ab\,\rho\,d\rho\,d\theta$.

### In pratica
Il cerchio $x^2+y^2\le R^2$ diventa $0\le\rho\le R$, $0\le\theta\le2\pi$. Il semicerchio $y\ge0$ ha $\theta\in[0,\pi]$. Il cerchio $x^2+y^2\le2x$ ha $0\le\rho\le2\cos\theta$ con $\theta\in[-\tfrac\pi2,\tfrac\pi2]$.

### Attenzione
Si dimentica spesso il fattore $\rho$ (oppure $ab\rho$).

## cilindriche
titolo: Coordinate cilindriche e sferiche
cap: 4
sec: 4.4

### In breve
Servono per gli integrali tripli di solidi con simmetria circolare.

### La teoria
- Cilindriche: $x=\rho\cos\theta,\ y=\rho\sin\theta,\ z=z$, con $dV=\rho\,d\rho\,d\theta\,dz$.
- Sferiche: $x=r\sin\varphi\cos\theta,\ y=r\sin\varphi\sin\theta,\ z=r\cos\varphi$, con $\varphi\in[0,\pi]$ misurato dall'asse $z$ e $dV=r^2\sin\varphi\,dr\,d\varphi\,d\theta$.

### In pratica
Cilindriche per cilindri, coni e paraboloidi attorno all'asse $z$. Sferiche per sfere e per coni di apertura costante ($\varphi$ costante).

### Attenzione
Il fattore è $r^2\sin\varphi$, non $r^2\cos\varphi$.

## grad-div-rot
titolo: Gradiente, divergenza, rotore
cap: 4
sec: 4.5

### In breve
Tre operatori che trasformano un campo in un altro: conta sapere cosa prendono e cosa restituiscono.

### La teoria
- $\nabla f=(f_x,f_y,f_z)$: da una funzione scalare a un campo vettoriale.
- $\operatorname{div}F=\partial_xF_1+\partial_yF_2+\partial_zF_3$: da un campo vettoriale a uno **scalare**.
- $\operatorname{rot}F=\nabla\times F$: da un campo a un campo (nel piano si usa lo scalare $\partial_xF_2-\partial_yF_1$).
- $\operatorname{rot}(\nabla f)=0$ e $\operatorname{div}(\operatorname{rot}F)=0$ (campi $C^2$).

### In pratica
Controlla sempre i tipi: gradiente di uno scalare, divergenza e rotore di un campo vettoriale.

### Attenzione
Divergenza e rotore non si calcolano per una funzione scalare.

## doppi-normali
titolo: Integrali doppi sui domini normali
cap: 5
sec: 5.1 5.2

### In breve
L'integrale doppio si calcola come due integrali semplici (Fubini), purché il dominio sia descritto bene.

### La teoria
- Normale rispetto a $x$: $a\le x\le b$, $g_1(x)\le y\le g_2(x)$. Rispetto a $y$: $c\le y\le d$, $h_1(y)\le x\le h_2(y)$.
- **Fubini:** $\iint_Df\,dx\,dy=\displaystyle\int_a^b\!\Big(\int_{g_1(x)}^{g_2(x)}f\,dy\Big)dx$.
- Gli estremi dell'integrale interno possono dipendere solo dalla variabile esterna; quelli dell'esterno sono numeri.

### In pratica
1. Disegna il dominio. 2. Scegli l'ordine: se l'integrale interno non si fa (per esempio con $e^{x^2}$), scambia. 3. Scrivi gli estremi e integra.

### Attenzione
Dopo lo scambio dell'ordine ridisegna il dominio: gli estremi si riscrivono tutti.

## doppi-variabili
titolo: Cambio di variabili e polari
cap: 5
sec: 5.3

### In breve
Con un cambio di variabili un dominio complicato diventa un rettangolo.

### La teoria
- $\iint_Df\,dx\,dy=\iint_{D'}f(x(u,v),y(u,v))\,|\det J|\,du\,dv$.
- In polari: $\iint_Df\,dx\,dy=\iint f(\rho\cos\theta,\rho\sin\theta)\,\rho\,d\rho\,d\theta$.

### In pratica
Si usano con cerchi, corone, settori o quando compare $x^2+y^2$.

**Esempio.** $\displaystyle\iint_{x^2+y^2\le1}(x^2+y^2)\,dx\,dy=\int_0^{2\pi}\!\!\int_0^1\rho^3\,d\rho\,d\theta=\frac\pi2.$

### Attenzione
Si usa il modulo del determinante, e non si dimentica $\rho$. Se il cerchio non è centrato, gli estremi di $\rho$ dipendono da $\theta$.

## tripli
titolo: Integrali tripli
cap: 5
sec: 5.4 5.5

### In breve
Si riducono a un integrale semplice più uno doppio, scegliendo se tagliare il solido per fili o per strati.

### La teoria
- **Per fili:** $\iiint_Vf\,dV=\displaystyle\iint_D\Big(\int_{z_1(x,y)}^{z_2(x,y)}f\,dz\Big)dx\,dy$.
- **Per strati:** $\displaystyle\int_a^b\Big(\iint_{D_z}f\,dx\,dy\Big)dz$, dove $D_z$ è la sezione a quota $z$.
- Il volume è $\iiint_V1\,dV$. Cilindriche e sferiche portano i loro fattori ($\rho$ e $r^2\sin\varphi$).

### In pratica
Per strati se la sezione a quota $z$ è semplice (cerchio, corona). Per fili se il solido sta fra due grafici.

### Attenzione
Disegna la sezione prima di scegliere gli estremi.

## simmetrie
titolo: Simmetrie, masse e baricentri
cap: 5
sec: 5.6

### In breve
Guardare le simmetrie prima di calcolare può far sparire un integrale.

### La teoria
- Se $D$ è simmetrico rispetto all'asse $y$ e $f$ è dispari in $x$, allora $\iint_Df=0$. Se $f$ è pari, l'integrale è il doppio di quello sulla metà.
- Massa $M=\iint_D\delta$, baricentro $x_G=\tfrac1M\iint_Dx\,\delta$, $y_G=\tfrac1M\iint_Dy\,\delta$.
- Una figura simmetrica ha il baricentro sull'asse di simmetria.

### In pratica
Con densità costante il baricentro è la media delle coordinate sul dominio. Controlla prima se una coordinata del baricentro è già nulla per simmetria.

### Attenzione
La simmetria dell'insieme deve combinare con la parità della funzione.

## curve-lunghezza
titolo: Curve e lunghezza
cap: 6
sec: 6.1 6.2

### In breve
Una curva è una funzione del tempo; la sua lunghezza è l'integrale della velocità.

### La teoria
- $\gamma(t)=(x(t),y(t))$ con $t\in[a,b]$; la velocità è $\gamma'(t)$. La curva è **regolare** se $\gamma'\ne0$.
- Lunghezza: $L=\displaystyle\int_a^b\|\gamma'(t)\|\,dt$. Per un grafico $y=g(x)$: $\displaystyle\int\sqrt{1+g'(x)^2}\,dx$.
- La lunghezza non dipende dalla parametrizzazione né dal verso.

### In pratica
Per la circonferenza $(R\cos t,R\sin t)$ si ha $\|\gamma'\|=R$ e la lunghezza è $2\pi R$.

### Attenzione
Se la curva è percorsa più volte, la formula conta ogni giro.

## curvilineo1
titolo: Integrale curvilineo di prima specie
cap: 6
sec: 6.3

### In breve
Somma i valori di una funzione lungo una curva, pesati dalla lunghezza.

### La teoria
- $\displaystyle\int_\gamma f\,ds=\int_a^bf(\gamma(t))\,\|\gamma'(t)\|\,dt$.
- Con $f=1$ dà la lunghezza; con $f$ densità dà la massa del filo.
- Non dipende dal verso di percorrenza.

### In pratica
1. Parametrizza la curva. 2. Calcola $\|\gamma'\|$. 3. Sostituisci $\gamma(t)$ in $f$. 4. Integra.

### Attenzione
Non è il lavoro: qui $ds$ è uno scalare e non c'è nessun prodotto scalare con un campo.

## lavoro
titolo: Lavoro di un campo lungo una curva
cap: 7
sec: 7.1

### In breve
Il lavoro misura quanto il campo spinge lungo il percorso.

### La teoria
- $\displaystyle\int_\gamma F\cdot dr=\int_a^bF(\gamma(t))\cdot\gamma'(t)\,dt$. Nel piano: $\int F_1\,dx+F_2\,dy$.
- Se si inverte il verso di percorrenza, il lavoro cambia segno.

### In pratica
Parametrizza, scrivi $F(\gamma(t))$ e $\gamma'(t)$, fai il prodotto scalare e integra.

### Attenzione
Il verso conta: una curva chiusa percorsa in senso orario dà il segno opposto.

## conservativo
titolo: Campi conservativi e potenziale
cap: 7
sec: 7.2

### In breve
Un campo è conservativo se è il gradiente di una funzione, il potenziale: allora il lavoro dipende solo dagli estremi.

### La teoria
- $F=\nabla U$ per qualche $U$: $F$ è **conservativo**.
- Il lavoro da $A$ a $B$ vale $U(B)-U(A)$, e lungo una curva chiusa vale $0$.
- Per trovare $U$: integra $U_x=F_1$ in $x$ (con $+c(y)$), poi imponi $U_y=F_2$ per trovare $c(y)$.

### In pratica
**Esempio.** $F=(2xy,\ x^2+1)$. Da $U_x=2xy$ si ha $U=x^2y+c(y)$. Poi $U_y=x^2+c'(y)=x^2+1$ dà $c=y$, quindi $U=x^2y+y$.

### Attenzione
Se il lavoro su una curva chiusa è diverso da $0$, il campo non è conservativo. Il potenziale è definito a meno di una costante.

## irrotazionale
titolo: Irrotazionale e conservativo
cap: 7
sec: 7.3

### In breve
Irrotazionale è una condizione facile da verificare, ma non sempre basta per essere conservativo.

### La teoria
- Conservativo $\Rightarrow$ irrotazionale: nel piano $\partial_yF_1=\partial_xF_2$, in $\mathbb R^3$ $\operatorname{rot}F=0$.
- Il contrario vale se il dominio è **semplicemente connesso**, cioè senza buchi.
- Controesempio: $F=\Big(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\Big)$ su $\mathbb R^2\setminus\{0\}$ è irrotazionale, ma il lavoro sulla circonferenza unitaria vale $2\pi$.

### In pratica
Con un parametro $\alpha$ si impone $\partial_yF_1=\partial_xF_2$ e si risolve per $\alpha$. Poi si controlla il dominio.

### Attenzione
Irrotazionale non basta se il dominio ha un buco in cui il campo non è definito.

## green
titolo: Formula di Green
cap: 7
sec: 7.4

### In breve
Trasforma il lavoro lungo il bordo di una regione del piano in un integrale doppio sulla regione.

### La teoria
- Con il bordo $\partial D$ percorso in senso **antiorario**: $\displaystyle\oint_{\partial D}F_1\,dx+F_2\,dy=\iint_D(\partial_xF_2-\partial_yF_1)\,dx\,dy$.
- Area di $D$: $\tfrac12\displaystyle\oint_{\partial D}(x\,dy-y\,dx)$.
- Flusso uscente nel piano: $\displaystyle\oint_{\partial D}F\cdot n\,ds=\iint_D\operatorname{div}F\,dx\,dy$.

### In pratica
Se il lavoro lungo il bordo è difficile, calcola l'integrale doppio di $\partial_xF_2-\partial_yF_1$: spesso è una costante e resta l'area.

### Attenzione
Orientazione antioraria, e il campo deve essere $C^1$ in tutta la regione, senza buchi in cui non è definito.

## superfici-param
titolo: Superfici parametriche e normale
cap: 8
sec: 8.1

### In breve
Una superficie si descrive con due parametri; la normale si ottiene con il prodotto vettoriale delle derivate.

### La teoria
- $\sigma(u,v)=(x(u,v),y(u,v),z(u,v))$ con $(u,v)\in D$.
- Vettore normale $N=\sigma_u\times\sigma_v$, versore $n=N/\|N\|$.
- Parametrizzazioni note: grafico $(x,y,g(x,y))$; cilindro $(R\cos\theta,R\sin\theta,z)$; sfera $(R\sin\varphi\cos\theta,R\sin\varphi\sin\theta,R\cos\varphi)$; cono $(\rho\cos\theta,\rho\sin\theta,\rho)$.

### In pratica
Scegli la parametrizzazione dalla forma della superficie. Per un grafico $z=g(x,y)$ la normale è $N=(-g_x,-g_y,1)$.

### Attenzione
Il verso della normale decide l'orientazione e quindi il segno del flusso.

## superfici-integrali
titolo: Area e integrali di superficie
cap: 8
sec: 8.2

### In breve
Si integra su una superficie trasformando tutto in un integrale doppio sui parametri.

### La teoria
- Elemento d'area: $d\sigma=\|\sigma_u\times\sigma_v\|\,du\,dv$, e $\displaystyle\iint_\Sigma f\,d\sigma=\iint_Df(\sigma(u,v))\,\|\sigma_u\times\sigma_v\|\,du\,dv$.
- Grafico $z=g(x,y)$: $d\sigma=\sqrt{1+g_x^2+g_y^2}\,dx\,dy$.
- Sfera di raggio $R$: $d\sigma=R^2\sin\varphi\,d\varphi\,d\theta$. Cilindro: $R\,d\theta\,dz$. Cono $z=\rho$: $\sqrt2\,\rho\,d\rho\,d\theta$.

### In pratica
Spesso il fattore dell'area si semplifica con quello dell'integrando e resta l'area del dominio piano. Per la sfera: $\int_0^{2\pi}\!\int_0^\pi R^2\sin\varphi\,d\varphi\,d\theta=4\pi R^2$.

### Attenzione
Il dominio $D$ vive nei parametri (o nel piano $xy$ per un grafico), non sulla superficie.

## flusso
titolo: Flusso, divergenza e Stokes
cap: 8
sec: 8.3 8.4 8.5

### In breve
Il flusso conta quanto campo attraversa una superficie orientata. Gauss e Stokes lo riportano a un integrale triplo o a un lavoro.

### La teoria
- Flusso: $\displaystyle\iint_\Sigma F\cdot n\,d\sigma=\iint_DF(\sigma)\cdot(\sigma_u\times\sigma_v)\,du\,dv$.
- **Gauss:** su un solido $V$ con bordo orientato verso l'esterno, $\displaystyle\iint_{\partial V}F\cdot n\,d\sigma=\iiint_V\operatorname{div}F\,dV$.
- **Stokes:** $\displaystyle\oint_{\partial\Sigma}F\cdot dr=\iint_\Sigma\operatorname{rot}F\cdot n\,d\sigma$, con orientazioni compatibili (regola della mano destra).

### In pratica
Su una superficie chiusa Gauss trasforma il flusso in un integrale triplo di $\operatorname{div}F$. Per il lavoro su una curva chiusa si può usare Stokes con una superficie qualunque che abbia quella curva per bordo.

### Attenzione
Su una superficie chiusa la normale è quella **esterna**.

## cauchy
titolo: Problema di Cauchy: esistenza e unicità
cap: 9
sec: 9.1

### In breve
Il problema di Cauchy è un'equazione con un dato iniziale. Si chiede se la soluzione esiste, se è unica e fin dove vive.

### La teoria
- $y'=f(x,y)$, $y(x_0)=y_0$.
- Se $f$ e $f_y$ sono continue in un aperto che contiene $(x_0,y_0)$, esiste una soluzione **unica** (locale).
- Se $f$ è solo continua c'è almeno una soluzione, ma l'unicità può cadere: $y'=\sqrt{|y|}$, $y(0)=0$ ha le soluzioni $y=0$ e $y=\tfrac{x^2}4$ per $x\ge0$.
- Le soluzioni possono esplodere in tempo finito: $y'=y^2$, $y(0)=1$ ha $y=\dfrac1{1-x}$.

### In pratica
Controlla dove $f$ e $f_y$ sono continue. Dove vale l'unicità, due soluzioni distinte non si incontrano.

### Attenzione
Esistenza locale non vuol dire soluzione definita su tutto $\mathbb R$.

## separabili
titolo: Equazioni a variabili separabili
cap: 9
sec: 9.2

### In breve
Si possono separare le variabili e integrare i due membri.

### La teoria
- Forma $y'=a(x)\,b(y)$.
- Se $b(y_0)=0$, $y\equiv y_0$ è una soluzione costante (si perde quando si divide).
- Per $b(y)\ne0$: $\displaystyle\int\frac{dy}{b(y)}=\int a(x)\,dx$.

### In pratica
**Esempio.** $y'=xy$. Soluzione costante $y\equiv0$. Altrimenti $\ln|y|=\tfrac{x^2}2+c$, cioè $y=Ce^{x^2/2}$; con $C=0$ si ritrova anche $y\equiv0$.

### Attenzione
Non dimenticare le soluzioni costanti né l'intervallo su cui la soluzione è definita.

## lineari1
titolo: Equazioni lineari del primo ordine
cap: 9
sec: 9.3

### In breve
Il caso più meccanico: c'è una formula, e il resto è fare bene l'integrale.

### La teoria
- $y'+a(x)y=b(x)$. Con $A(x)=\int a(x)\,dx$: $y=e^{-A(x)}\Big(c+\displaystyle\int b(x)\,e^{A(x)}\,dx\Big)$.
- Soluzione = soluzione dell'omogenea $(c\,e^{-A})$ più una soluzione particolare.
- Le soluzioni formano uno spazio affine di dimensione $1$.

### In pratica
Per $y'+3y=f(x)$ il fattore integrante è $e^{3x}$ e $(e^{3x}y)'=e^{3x}f(x)$.

### Attenzione
Il segno dell'esponente è $e^{-A}$. La costante $c$ sta dentro la parentesi, moltiplicata dal fattore $e^{-A}$.

## lineari2
titolo: Lineari del secondo ordine omogenee
cap: 9
sec: 9.4

### In breve
Si risolve con l'equazione caratteristica: le radici dicono la forma della soluzione.

### La teoria
- $y''+py'+qy=0$ ha equazione caratteristica $\lambda^2+p\lambda+q=0$.
- $\Delta>0$: $y=c_1e^{\lambda_1x}+c_2e^{\lambda_2x}$. $\Delta=0$: $y=(c_1+c_2x)e^{\lambda x}$. $\Delta<0$, con $\lambda=\alpha\pm i\beta$: $y=e^{\alpha x}(c_1\cos\beta x+c_2\sin\beta x)$.
- Le soluzioni formano uno spazio di dimensione $2$.

### In pratica
Scrivi il polinomio caratteristico, trova le radici, scegli la forma dei tre casi e imponi le condizioni iniziali.

### Attenzione
Con radice doppia il secondo termine ha il fattore $x$. Con radici complesse, $\alpha$ è la parte reale e $\beta$ quella immaginaria.

## somiglianza
titolo: Non omogenee e risonanza
cap: 9
sec: 9.5

### In breve
Alla soluzione dell'omogenea si somma una soluzione particolare, scelta con il metodo di somiglianza.

### La teoria
- $y=y_{\text{omog}}+y_p$.
- Termine noto $P(x)e^{\mu x}$: prova $y_p=Q(x)e^{\mu x}$ con $\deg Q=\deg P$.
- **Risonanza:** se $\mu$ è radice del polinomio caratteristico con molteplicità $m$, moltiplica per $x^m$.
- Per $\cos\omega x$ o $\sin\omega x$ prova $A\cos\omega x+B\sin\omega x$; se $\pm i\omega$ sono radici, moltiplica per $x$.

### In pratica
**Esempio.** $y''-y=e^x$. Qui $\mu=1$ è radice semplice, quindi $y_p=Axe^x$. Si ha $y_p''-y_p=2Ae^x$, dunque $A=\tfrac12$.

### Attenzione
Controlla la risonanza prima di scegliere la forma di $y_p$. Poi sostituisci nell'equazione e confronta i coefficienti.

## serie-num
titolo: Serie numeriche e condizione necessaria
cap: 10
sec: 10.1

### In breve
Una serie converge se le somme parziali hanno limite finito. Il primo controllo è sempre il termine generale.

### La teoria
- **Condizione necessaria:** se $\sum a_n$ converge, allora $a_n\to0$. Non basta: $\sum\frac1n$ diverge.
- Geometrica: $\sum_{n=0}^{\infty}q^n=\dfrac1{1-q}$ se $|q|<1$; diverge se $|q|\ge1$.
- Telescopica: $\sum(b_n-b_{n+1})$ ha somme parziali $b_0-b_{N+1}$.

### In pratica
Se $a_n\not\to0$ la serie non converge: è il primo controllo.

### Attenzione
La formula della geometrica parte da $n=0$. Se la serie parte da $n=1$, sottrai il primo termine.

## criteri
titolo: Criteri per serie a termini positivi
cap: 10
sec: 10.2

### In breve
Si confronta la serie con una di cui conosci il carattere.

### La teoria
- **Confronto asintotico:** se $a_n\sim b_n$, le due serie hanno lo stesso carattere.
- **Rapporto:** se $\frac{a_{n+1}}{a_n}\to\ell$, converge per $\ell<1$, diverge per $\ell>1$, nulla se $\ell=1$. **Radice:** analogo con $\sqrt[n]{a_n}$.
- Armonica generalizzata: $\sum\frac1{n^p}$ converge se e solo se $p>1$. E $\sum\frac1{n(\ln n)^p}$ converge se e solo se $p>1$.

### In pratica
Scrivi $a_n$ tenendo il termine dominante e confrontalo con $\frac1{n^p}$.

### Attenzione
Sono criteri per termini **positivi**: se i segni cambiano, valuta prima la convergenza assoluta.

## assoluta
titolo: Convergenza assoluta e Leibniz
cap: 10
sec: 10.3

### In breve
Per le serie con segni alterni si guarda prima il valore assoluto, poi Leibniz.

### La teoria
- Se $\sum|a_n|$ converge, anche $\sum a_n$ converge (convergenza **assoluta**).
- **Leibniz:** se $b_n\ge0$ è decrescente e $b_n\to0$, la serie $\sum(-1)^nb_n$ converge.
- Convergente ma non assolutamente: convergenza **semplice**, come $\sum\frac{(-1)^n}{n}$.

### In pratica
1. Studia $\sum|a_n|$ con i criteri per i termini positivi. 2. Se non converge, prova Leibniz. 3. Concludi: assoluta, semplice o non converge.

### Attenzione
Leibniz richiede entrambe le condizioni: $b_n$ decrescente **e** infinitesima.

## potenze
titolo: Serie di potenze
cap: 10
sec: 10.4

### In breve
È l'argomento che esce con più sicurezza: si chiede il raggio di convergenza e l'insieme di convergenza.

### La teoria
- $\sum a_n(x-x_0)^n$ converge per $|x-x_0|<R$ e non converge per $|x-x_0|>R$.
- $R=\lim\Big|\dfrac{a_n}{a_{n+1}}\Big|$ oppure $R=\dfrac1{\lim\sqrt[n]{|a_n|}}$.
- Agli estremi $x_0\pm R$ si controlla a mano. Dentro l'intervallo si può derivare e integrare termine a termine.

### In pratica
1. Calcola $R$. 2. Sostituisci i due estremi e studia le due serie numeriche che ne escono. 3. Scrivi l'insieme di convergenza, con le parentesi giuste. Se compare $x^{2n}$ poni $t=x^2$: il raggio in $x$ è $\sqrt{R_t}$.

### Attenzione
L'insieme di convergenza si decide agli estremi: non fermarti al raggio.

## taylor
titolo: Taylor e sviluppi notevoli
cap: 10
sec: 10.5

### In breve
Gli sviluppi notevoli permettono di scrivere in serie quasi ogni funzione dell'esame partendo da pochi modelli.

### La teoria
- $e^x=\sum\frac{x^n}{n!}$, $\ \sin x=\sum\frac{(-1)^nx^{2n+1}}{(2n+1)!}$, $\ \cos x=\sum\frac{(-1)^nx^{2n}}{(2n)!}$, tutti per ogni $x$.
- $\dfrac1{1-x}=\sum x^n$ per $|x|<1$. $\ln(1+x)=\sum\frac{(-1)^{n+1}x^n}{n}$ per $|x|<1$, e anche per $x=1$.
- I coefficienti di Taylor sono $a_n=\dfrac{f^{(n)}(x_0)}{n!}$.

### In pratica
Per sviluppare una funzione parti da uno sviluppo noto e poi sostituisci, moltiplica per una potenza di $x$, deriva o integra.

### Attenzione
$\ln(1+x)$ converge in $x=1$ (Leibniz) ma non in $x=-1$ (armonica).
