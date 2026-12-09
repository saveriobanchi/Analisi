---
n: 2
title: Derivate e differenziabilità
short: Derivate e differenziale
map: Derivate e differenziale
lead: Derivate parziali e direzionali, gradiente, differenziabilità e piano tangente: che cosa garantisce che cosa, e come si risolve il quesito della funzione a tratti che compare in quasi ogni prova.
weight: 2
family: diff
---

## 2.1 Derivate parziali

Il modo più semplice di derivare una funzione di due variabili è ridursi a una variabile sola: si blocca $y$ al valore $y_0$, si guarda $x\mapsto f(x,y_0)$ come una normale funzione di Analisi 1 e la si deriva. Geometricamente si sta tagliando il grafico con il piano verticale $y=y_0$ e si misura la pendenza della curva che si ottiene.

:::def Derivate parziali e gradiente
Sia $(x_0,y_0)$ un punto interno al dominio di $f$. Le derivate parziali sono

$$f_x(x_0,y_0)=\lim_{t\to0}\frac{f(x_0+t,y_0)-f(x_0,y_0)}{t},\qquad f_y(x_0,y_0)=\lim_{t\to0}\frac{f(x_0,y_0+t)-f(x_0,y_0)}{t},$$

quando questi limiti esistono finiti. Se esistono entrambe, $f$ si dice **derivabile** nel punto e il vettore $\nabla f(x_0,y_0)=(f_x,f_y)$ si chiama **gradiente**. In $\mathbb R^n$ le derivate parziali sono $n$, una per coordinata.
:::

Nella pratica ci sono due situazioni molto diverse. Nei punti «normali», dove la formula di $f$ è fatta di funzioni elementari, si usano le regole di derivazione di Analisi 1 trattando l'altra variabile come una costante: per $f=x^2y+e^{xy}$ si ha $f_x=2xy+ye^{xy}$ e $f_y=x^2+xe^{xy}$. Nei punti «speciali» le regole non si possono usare, e si torna alla definizione. Sono speciali l'origine di una funzione definita a tratti, i punti in cui si annulla l'argomento di un valore assoluto o di una radice, e in generale ogni punto in cui la formula delle derivate perde senso.

Per esempio $f(x,y)=\sqrt{|xy|}$ nell'origine. La formula di $\frac{\partial}{\partial x}\sqrt{|xy|}$ lì non ha senso, ma la definizione funziona benissimo: sull'asse $x$ la funzione è identicamente nulla, $f(t,0)=0$, quindi il rapporto incrementale è $\frac{0-0}{t}=0$ e $f_x(0,0)=0$. Allo stesso modo $f_y(0,0)=0$, e $\nabla f(0,0)=(0,0)$. Tieni a mente questo esempio: tra poco vedremo che, pur avendo gradiente nullo, questa funzione non ha piano tangente nell'origine.

## 2.2 Derivate direzionali e gradiente

Le derivate parziali misurano la pendenza solo lungo i due assi. Per sapere come cambia $f$ muovendosi in una direzione qualsiasi si usa la derivata direzionale, che è lo stesso rapporto incrementale fatto lungo un versore.

:::def Derivata direzionale [teoria]
Sia $v$ un versore, $\|v\|=1$, e $x_0$ un punto interno al dominio. La derivata di $f$ in $x_0$ nella direzione $v$ è

$$\frac{\partial f}{\partial v}(x_0)=\lim_{t\to0}\frac{f(x_0+tv)-f(x_0)}{t}.$$

Le derivate parziali sono i casi $v=(1,0)$ e $v=(0,1)$.
:::

Il versore deve avere norma 1 perché la derivata misuri una pendenza vera: con un vettore lungo il doppio, a parità di $t$ ci si sposta del doppio e il rapporto raddoppia. Calcolare un limite per ogni direzione sarebbe faticoso, ma per le funzioni che chiameremo differenziabili (sezione 2.3) basta il gradiente.

:::thm Formula del gradiente [teoria]
Se $f$ è differenziabile in $x_0$, allora ha derivata in ogni direzione e

$$\frac{\partial f}{\partial v}(x_0)=\nabla f(x_0)\cdot v\qquad\text{per ogni versore }v.$$
:::

Per esempio, per $f=x^2y$ nel punto $(1,2)$ e nella direzione di $(3,4)$: il vettore $(3,4)$ ha norma 5, quindi il versore è $v=(\frac35,\frac45)$; il gradiente è $(2xy,x^2)=(4,1)$; la derivata direzionale è $4\cdot\frac35+1\cdot\frac45=\frac{16}{5}$. Gli errori in questo calcolo sono sempre due: dimenticare di normalizzare la direzione, e usare la formula in un punto in cui $f$ non è differenziabile. In un punto speciale si torna al limite della definizione.

La formula ha anche una conseguenza geometrica importante. Per Cauchy–Schwarz $\nabla f\cdot v=\|\nabla f\|\cos\alpha$, dove $\alpha$ è l'angolo tra $v$ e il gradiente. Al variare della direzione il valore massimo si ha per $\alpha=0$, il minimo per $\alpha=\pi$, e il valore è zero per $\alpha=\pm\frac\pi2$.

:::thm Significato geometrico del gradiente [teoria]
Se $f$ è differenziabile in $x_0$ e $\nabla f(x_0)\neq0$, allora $\nabla f(x_0)$ indica la direzione di massima crescita di $f$, e la pendenza massima vale $\|\nabla f(x_0)\|$; $-\nabla f(x_0)$ è la direzione di massima decrescita; il gradiente è perpendicolare alla curva di livello che passa per $x_0$.
:::

:::fig gradiente
In ogni punto il gradiente è perpendicolare alla curva di livello e punta verso i valori più alti.
:::

L'ultima affermazione si capisce così: lungo la curva di livello $f$ è costante, quindi la derivata nella direzione tangente alla curva è nulla, e per la formula questo vuol dire che la tangente è perpendicolare al gradiente. Nelle domande a risposta multipla si traduce spesso in «la direzione in cui $f$ cresce più rapidamente è…» oppure «il valore massimo della derivata direzionale è…»: la risposta è $\nabla f/\|\nabla f\|$ e $\|\nabla f\|$.

## 2.3 Differenziabilità

In una variabile, una funzione derivabile ha la proprietà che il suo grafico, ingrandito attorno a un punto, assomiglia sempre più alla retta tangente. In due variabili l'analogo è che il grafico, ingrandito, assomigli a un piano, e deve assomigliargli in tutte le direzioni contemporaneamente. Le derivate parziali controllano solo due direzioni, ed è per questo che da sole non bastano: l'esempio $\sqrt{|xy|}$ ha derivate nulle lungo gli assi ma lungo la bisettrice sale come $|t|$, con uno spigolo.

:::def Differenziabilità [teoria]
$f$ è differenziabile in $(x_0,y_0)$ se è derivabile in quel punto e

$$\lim_{(h,k)\to(0,0)}\frac{f(x_0+h,y_0+k)-f(x_0,y_0)-f_x(x_0,y_0)\,h-f_y(x_0,y_0)\,k}{\sqrt{h^2+k^2}}=0.$$

La funzione lineare $df(x_0,y_0)(h,k)=f_x\,h+f_y\,k$ si chiama **differenziale**. In forma compatta: $f(x_0+h)=f(x_0)+\nabla f(x_0)\cdot h+o(\|h\|)$.
:::

Il numeratore è l'errore che si commette sostituendo $f$ con il suo candidato piano tangente; la definizione chiede che questo errore vada a zero più in fretta della distanza $\sqrt{h^2+k^2}$ dal punto. È un limite in due variabili, e si studia con gli strumenti del capitolo 1. Se il limite è zero, la funzione si comporta bene in tutti i sensi.

:::thm Conseguenze della differenziabilità
Se $f$ è differenziabile in $x_0$, allora in $x_0$ è continua, ha derivata in ogni direzione con $\frac{\partial f}{\partial v}=\nabla f\cdot v$, e il suo grafico ha piano tangente.
:::

Verificare la definizione ogni volta sarebbe pesante. Per la quasi totalità delle funzioni che incontri c'è un criterio più comodo, che guarda le derivate parziali invece della funzione.

:::thm Teorema del differenziale totale [teoria]
Se le derivate parziali di $f$ esistono in un intorno di $x_0$ e sono continue in $x_0$, allora $f$ è differenziabile in $x_0$. In particolare ogni funzione di classe $C^1$ è differenziabile.
:::

È il motivo per cui polinomi, esponenziali, funzioni trigonometriche e loro combinazioni sono differenziabili in tutti i punti in cui le formule delle derivate hanno senso: le loro parziali sono funzioni elementari, quindi continue. La condizione è però solo sufficiente: esistono funzioni differenziabili le cui derivate non sono continue, e una è nella prossima sezione.

Nei punti speciali, invece, la definizione va usata. Conviene procedere in quest'ordine, fermandosi appena qualcosa fallisce: se $f$ non è continua nel punto non può essere differenziabile; se una derivata parziale non esiste non può essere differenziabile; altrimenti si studia il limite del rapporto della definizione, dimostrando che tende a zero con una stima, oppure trovando una direzione lungo cui non tende a zero. C'è anche una scorciatoia per il no: se in qualche direzione la derivata direzionale calcolata con la definizione è diversa da $\nabla f\cdot v$, la formula del gradiente fallisce e $f$ non è differenziabile.

:::ex $f=\sqrt{|xy|}$ è differenziabile nell'origine?
È continua, perché $\sqrt{|xy|}\le\sqrt{r^2/2}=r/\sqrt2\to0=f(0,0)$, e ha gradiente nullo, come abbiamo visto in 2.1. Il rapporto della definizione è $\dfrac{\sqrt{|hk|}}{\sqrt{h^2+k^2}}$; lungo $k=h$ vale $\dfrac{|h|}{\sqrt2\,|h|}=\dfrac1{\sqrt2}$, che non tende a zero. La funzione è continua e derivabile ma non differenziabile: il grafico ha uno spigolo lungo la bisettrice.
:::

## 2.4 La mappa delle implicazioni

Molte domande Vero/Falso sono del tipo «se $f$ ha la proprietà A, allora ha la proprietà B». Le implicazioni vere sono poche e conviene averle in mente come una mappa: $C^1$ implica differenziabile; differenziabile implica continua, derivabile e con tutte le derivate direzionali date dalla formula del gradiente. Tutto il resto è falso.

:::fig implicazioni
Si legge seguendo le frecce. La freccia rossa barrata è l'errore più frequente: le derivate parziali, da sole, non garantiscono neppure la continuità.
:::

La differenza con Analisi 1 è proprio qui: in una variabile «derivabile» implica «continua», in più variabili no. «Derivabile» vuol dire soltanto che esistono le due derivate parziali, che guardano due rette; la proprietà forte, quella che dà continuità e piano tangente, è la differenziabilità. Ogni freccia che manca ha un controesempio nell'origine, tutti con $f(0,0)=0$, e vale la pena conoscerli perché sono gli stessi che le prove riutilizzano.

| Implicazione falsa | Controesempio | Perché |
|---|---|---|
| derivabile $\Rightarrow$ continua | $\dfrac{xy}{x^2+y^2}$ | è nulla sugli assi, quindi le parziali valgono 0; ma su $y=mx$ vale $\frac{m}{1+m^2}$ |
| continua $\Rightarrow$ derivabile | $\sqrt{x^2+y^2}$ | $f(t,0)=\lvert t\rvert$ non è derivabile in 0 |
| tutte le direzionali $\Rightarrow$ continua | $\dfrac{x^2y}{x^4+y^2}$ | $\frac{\partial f}{\partial v}=\frac{v_1^2}{v_2}$ (0 se $v_2=0$), ma su $y=x^2$ vale $\frac12$ |
| continua con tutte le direzionali $\Rightarrow$ differenziabile | $\dfrac{x^2y}{x^2+y^2}$ | $\frac{\partial f}{\partial v}=v_1^2v_2$, mentre $\nabla f\cdot v=0$ |
| differenziabile $\Rightarrow$ $C^1$ | $(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2}}$ | $\lvert f\rvert\le r^2$ dà la differenziabilità, ma $f_x$ oscilla vicino all'origine |

Un caso che compare spesso nei Vero/Falso è il valore assoluto di una funzione differenziabile $g$. Se $g(x_0)\neq0$, vicino a $x_0$ la funzione $|g|$ coincide con $g$ oppure con $-g$, ed è differenziabile. Se $g(x_0)=0$ ma $\nabla g(x_0)\neq0$, $|g|$ non è differenziabile: lungo ogni direzione in cui $g$ cresce, $|g|$ ha uno spigolo come $|t|$, e la derivata direzionale non esiste. Se infine $g(x_0)=0$ e $\nabla g(x_0)=0$, allora $|g|$ è differenziabile con gradiente nullo, perché $|g(x)|=o(\|x-x_0\|)$. Così $|x+y|$ non è differenziabile nell'origine, mentre $|xy|$ lo è.

## 2.5 Piano tangente

Se $f$ è differenziabile in $(x_0,y_0)$, il piano che approssima il grafico è quello che passa per il punto $(x_0,y_0,f(x_0,y_0))$ e ha nelle due direzioni degli assi le pendenze $f_x$ e $f_y$.

:::def Piano tangente al grafico [teoria]
Se $f$ è differenziabile in $(x_0,y_0)$, il piano tangente al grafico nel punto $(x_0,y_0,f(x_0,y_0))$ è

$$z=f(x_0,y_0)+f_x(x_0,y_0)\,(x-x_0)+f_y(x_0,y_0)\,(y-y_0).$$

Un vettore normale al grafico in quel punto è $(f_x,\,f_y,\,-1)$, o il suo opposto.
:::

La formula si scrive in tre passi: la quota $f(x_0,y_0)$ del punto di tangenza, le due derivate parziali valutate nel punto, e la sostituzione, in cui ogni pendenza moltiplica la propria differenza. Per $f(x,y)=x^2+xy$ in $(1,1)$ la quota è 2, le derivate sono $f_x=2x+y=3$ e $f_y=x=1$, e il piano è $z=2+3(x-1)+(y-1)$, cioè $z=3x+y-2$. Le opzioni delle risposte multiple sono quasi sempre scritte in forma sviluppata, quindi conviene sviluppare alla fine e controllare che il punto $(1,1,2)$ soddisfi l'equazione.

Il piano tangente è anche l'approssimazione lineare di $f$ vicino al punto, $f(x,y)\approx f(x_0,y_0)+f_x\,\Delta x+f_y\,\Delta y$, che è proprio quello che dice la definizione di differenziabilità. E ricorda che senza differenziabilità il piano non esiste: per $\sqrt{|xy|}$ la formula darebbe il piano $z=0$, che non è tangente al grafico.

## 2.6 Il quesito della funzione a tratti

In quasi tutte le prove c'è una funzione definita come $g(x,y)$ per $(x,y)\neq(0,0)$ e come $a$ nell'origine, con la domanda: è continua? derivabile? differenziabile? Le tre proprietà si studiano in quest'ordine, perché ognuna serve alla successiva e un fallimento chiude il discorso.

Per la **continuità** si calcola il limite di $g$ nell'origine con il capitolo 1 e lo si confronta con $a$; se non esiste o è diverso da $a$, $f$ non è continua e quindi neppure differenziabile. Per la **derivabilità** si calcolano

$$f_x(0,0)=\lim_{t\to0}\frac{f(t,0)-a}{t},\qquad f_y(0,0)=\lim_{t\to0}\frac{f(0,t)-a}{t},$$

e conviene annotare i valori, perché le opzioni spesso propongono proprio il gradiente nell'origine. Per la **differenziabilità** si studia il rapporto della definizione: per il sì serve una stima che lo porti a zero, per il no basta una direzione lungo cui non tende a zero, di solito la bisettrice $k=h$ (se lì il rapporto tende a zero per caso, prova $k=2h$ o $k=-h$). Attento al valore $a$: se è diverso dal limite di $g$, i rapporti incrementali $\frac{f(t,0)-a}{t}$ esplodono e le derivate parziali di solito non esistono.

L'esito si può prevedere prima di fare i conti, e il motivo è l'omogeneità. Una funzione si dice omogenea di grado $\alpha$ se $f(tx,ty)=t^\alpha f(x,y)$ per $t>0$: in polari si scrive $f=r^\alpha\,h(\theta)$. Se una tale funzione, non identicamente nulla e con $f(0,0)=0$, ha $\alpha\le0$, non è continua nell'origine; se $\alpha>0$ è continua; se $\alpha=1$ ha tutte le derivate direzionali, $\frac{\partial f}{\partial v}(0,0)=f(v)$, ma è differenziabile solo se è lineare; se $\alpha>1$ è differenziabile con gradiente nullo. Le funzioni d'esame sono quasi sempre di questo tipo, o lo diventano dopo aver sostituito gli equivalenti. Con $a=0$, sia $d$ la differenza tra il grado del numeratore e quello del denominatore (dopo aver sostituito gli infinitesimi equivalenti, e con i pesi se servono). Per le altre vale la stessa regola in forma approssimata. Se $d\le0$ di solito $f$ non è continua, come $\frac{(x+y)^2}{x^2+y^2}$. Se $0<d<1$ è continua ma non differenziabile, come $|xy|^{1/3}$, che ha grado $\frac23$: il rapporto della definizione si comporta come $r^{-1/3}$ ed esplode. Se $d=1$ è continua e derivabile, ma differenziabile quasi mai, perché il rapporto della definizione ha grado zero e dipende dalla direzione: è il caso di $\sqrt{|xy|}$ e dell'esempio che segue. Se $d>1$ è differenziabile con gradiente nullo, e lo si dimostra con una stima del tipo $|f|\le Cr^d$: per esempio $\frac{x^2y^2}{\sqrt{x^2+y^2}}\le\frac{r^4}{r}=r^3$.

:::ex $f=\dfrac{x^5}{(x^2+3y^2)^2}$ con $f(0,0)=0$
Continuità: $|x^5|\le r^5$ e $(x^2+3y^2)^2\ge(x^2+y^2)^2=r^4$, quindi $|f|\le r\to0$ e $f$ è continua. Derivate: $f(t,0)=\frac{t^5}{t^4}=t$, quindi $f_x(0,0)=1$; $f(0,t)=0$, quindi $f_y(0,0)=0$. Il gradiente è $(1,0)$. Differenziabilità: lungo la bisettrice $f(t,t)=\frac{t^5}{16t^4}=\frac{t}{16}$, mentre il candidato piano dà $1\cdot t$; il rapporto è $\dfrac{t/16-t}{\sqrt2\,|t|}=\mp\dfrac{15}{16\sqrt2}$, che non tende a zero. Quindi $f$ è continua, derivabile con $\nabla f(0,0)=(1,0)$, ma non differenziabile.
:::

## 2.7 Funzioni composte, derivate seconde, Schwarz

Quando ci si muove lungo una curva $\gamma(t)=(x(t),y(t))$, i valori $g(t)=f(\gamma(t))$ formano una funzione di una variabile, e la sua derivata si calcola con la regola della catena: la velocità di variazione di $f$ è la derivata direzionale nella direzione del moto, moltiplicata per la velocità.

:::thm Regola della catena lungo una curva
Se $f$ è differenziabile e $\gamma$ è derivabile, $g(t)=f(\gamma(t))$ è derivabile e

$$g'(t)=\nabla f(\gamma(t))\cdot\gamma'(t)=f_x(\gamma(t))\,x'(t)+f_y(\gamma(t))\,y'(t).$$
:::

Per $f=xy$ lungo $\gamma(t)=(t^2,t^3)$ si ha $\nabla f=(y,x)=(t^3,t^2)$ sulla curva e $\gamma'=(2t,3t^2)$, quindi $g'(t)=2t^4+3t^4=5t^4$; il controllo diretto, $g(t)=t^5$, conferma. La stessa regola, scritta con le matrici, è il contenuto della sezione 4.2. Una conseguenza utile: se $\gamma$ sta su una curva di livello, $g$ è costante e $\nabla f\cdot\gamma'=0$, che è un altro modo di vedere che il gradiente è perpendicolare alle curve di livello.

Se le derivate parziali esistono ovunque sono a loro volta funzioni, e si possono derivare di nuovo. Le quattro derivate seconde si raccolgono nella **matrice Hessiana**

$$H_f(x_0)=\begin{pmatrix}f_{xx}&f_{xy}\\ f_{yx}&f_{yy}\end{pmatrix},\qquad f_{xy}=\frac{\partial}{\partial y}\Big(\frac{\partial f}{\partial x}\Big),$$

e $f$ si dice di classe $C^2$ se tutte esistono e sono continue. Nella pratica le due derivate miste coincidono sempre, e il teorema seguente dice quando lo si può dare per scontato.

:::thm Teorema di Schwarz [teoria]
Se le derivate miste $f_{xy}$ e $f_{yx}$ esistono in un intorno di $x_0$ e sono continue in $x_0$, allora $f_{xy}(x_0)=f_{yx}(x_0)$. In particolare, se $f\in C^2$ la matrice Hessiana è simmetrica.
:::

Senza l'ipotesi di continuità la tesi può cadere: $f=\dfrac{xy(x^2-y^2)}{x^2+y^2}$, con $f(0,0)=0$, ha $f_x(0,y)=-y$ e $f_y(x,0)=x$, quindi $f_{xy}(0,0)=-1$ mentre $f_{yx}(0,0)=1$.

L'Hessiana serve soprattutto per l'approssimazione di secondo ordine. Se $f\in C^2$ vicino a $x_0$,

$$f(x_0+h)=f(x_0)+\nabla f(x_0)\cdot h+\tfrac12\,h^{T}H_f(x_0)\,h+o(\|h\|^2).$$

Nei punti in cui il gradiente si annulla il termine lineare sparisce e a decidere come si comporta $f$ vicino al punto è il termine con l'Hessiana. È l'idea su cui si regge tutto il capitolo 3.

:::exam
È il capitolo più presente nello scritto: in media due quesiti per prova. Il quesito della funzione a tratti (continua? derivabile? differenziabile? quanto vale il gradiente nell'origine?) si risolve con i tre passi di 2.6, nell'ordine; una variante frequente è il prodotto di un valore assoluto per un fattore, che decide tutto a seconda che il fattore si annulli o no dove si annulla il modulo. Le derivate direzionali e il piano tangente sono conti veloci, purché tu normalizzi la direzione e controlli la differenziabilità prima di usare $\nabla f\cdot v$. Quando le opzioni sono dei versori, si calcola il gradiente una volta e si fa il prodotto scalare con ciascuna: i vettori di norma diversa da 1 sono trappole. Negli appelli del 2023 e d'inizio 2024 tornano anche il piano tangente comune a due superfici e la derivata di $f$ lungo una curva. Nei Vero/Falso tornano le frecce mancanti della mappa di 2.4: «derivabile implica continua» è falso.
:::
