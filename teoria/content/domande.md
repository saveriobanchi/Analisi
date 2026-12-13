## 1
{{blocco 1.2 Punti interni}}
**Insiemi.** $E$ è **aperto** se ogni suo punto è interno; è **chiuso** se il complementare è aperto, cioè se contiene la sua frontiera; è **limitato** se è contenuto in una palla; in $\mathbb R^n$ è **compatto** se è chiuso e limitato.
{{blocco 1.1 Disuguaglianza}}
**Da ricordare.** Aperto e chiuso non sono contrari: $\mathbb R^n$ e $\varnothing$ sono sia aperti sia chiusi, e $[0,1)$ non è né aperto né chiuso.

## 2
{{blocco 1.4 Limite}}
{{blocco 1.4 Restrizione}}
**Per dimostrare che il limite non esiste** bastano due percorsi con risultati diversi (due rette, oppure una retta e una parabola), o un percorso lungo il quale il limite non esiste. Esempio: $\dfrac{xy}{x^2+y^2}$ lungo $y=mx$ vale $\dfrac{m}{1+m^2}$, che dipende da $m$.

**Per dimostrare che esiste** nessun percorso basta, nemmeno tutte le rette: serve una stima. Se $|f|\le g\cdot h$ con $g$ limitata e $h\to0$, allora $f\to0$; oppure in polari $|f(\rho,\theta)|\le\omega(\rho)$ con $\omega(\rho)\to0$ indipendente da $\theta$.

## 3
{{blocco 1.7 Continuità}}
**Funzione a tratti.** Fuori dai punti di raccordo la continuità viene dalle funzioni elementari. Nel punto di raccordo $x_0$ si calcola il limite, con i percorsi per negarlo e con una stima o le polari per provarlo, e lo si confronta con $f(x_0)$: la funzione è continua se e solo se i due valori coincidono. Nell'origine, per una funzione definita come $g(x,y)$ fuori dall'origine e $c$ nell'origine, si studia se $\displaystyle\lim_{(x,y)\to(0,0)}g=c$.

## 4
{{blocco 1.7 Teorema di Weierstrass}}
**Le tre ipotesi servono tutte.** Senza «chiuso»: $f(x)=x$ su $(0,1)$ non ha né massimo né minimo. Senza «limitato»: $f(x)=x$ su $[0,+\infty)$ non ha massimo. Senza «continua»: $f(x)=x$ per $0\le x<1$ e $f(1)=0$, su $[0,1]$, non ha massimo.

**Cosa non dice.** Garantisce che massimo e minimo esistano, non dove siano né come trovarli: per questo c'è la procedura sui candidati (domanda 11).

## 5
{{blocco 2.2 Derivata direzionale}}
{{blocco 2.2 Formula del gradiente}}
{{blocco 2.2 Significato geometrico}}
**Da ricordare.** La formula $\frac{\partial f}{\partial v}=\nabla f\cdot v$ richiede la differenziabilità: «derivabile» non basta. La funzione $\dfrac{x^2y}{x^4+y^2}$ (con $f(0,0)=0$) ha tutte le derivate direzionali nell'origine, ma per $v_2\ne0$ vale $\frac{\partial f}{\partial v}=\frac{v_1^2}{v_2}$, mentre $\nabla f(0,0)\cdot v=0$.

## 6
{{blocco 2.3 Differenziabilità}}
{{blocco 2.3 Teorema del differenziale totale}}
{{blocco 2.5 Piano tangente}}
**Da ricordare.** Il teorema dà una condizione sufficiente, non necessaria: $(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2}}$ è differenziabile nell'origine senza essere di classe $C^1$.

## 7
**La mappa.** Le implicazioni vere sono poche: $C^1\Rightarrow$ differenziabile, e differenziabile $\Rightarrow$ continua, derivabile, con tutte le derivate direzionali date dalla formula del gradiente. Tutto il resto è falso, e ogni freccia che manca ha un controesempio nell'origine (con $f(0,0)=0$).
{{blocco 2.3 Conseguenze}}

| Implicazione falsa | Controesempio |
|---|---|
| derivabile $\Rightarrow$ continua | $\dfrac{xy}{x^2+y^2}$: nulla sugli assi, ma su $y=mx$ vale $\frac{m}{1+m^2}$ |
| continua $\Rightarrow$ derivabile | $\sqrt{x^2+y^2}$: $f(t,0)=\lvert t\rvert$ non è derivabile in $0$ |
| tutte le direzionali $\Rightarrow$ continua | $\dfrac{x^2y}{x^4+y^2}$: su $y=x^2$ vale $\frac12$ |
| continua con tutte le direzionali $\Rightarrow$ differenziabile | $\dfrac{x^2y}{x^2+y^2}$: $\frac{\partial f}{\partial v}=v_1^2v_2$, mentre $\nabla f\cdot v=0$ |
| differenziabile $\Rightarrow$ $C^1$ | $(x^2+y^2)\sin\dfrac{1}{\sqrt{x^2+y^2}}$: le derivate parziali oscillano vicino all'origine |

**La differenza con Analisi 1.** In una variabile «derivabile» implica «continua»; in più variabili no, perché «derivabile» guarda solo due rette.

## 8
{{blocco 2.7 Teorema di Schwarz}}
**Da ricordare.** Senza la continuità delle derivate seconde le miste possono essere diverse: $f=\dfrac{xy(x^2-y^2)}{x^2+y^2}$, con $f(0,0)=0$, ha nell'origine le due derivate miste uguali a $1$ e a $-1$.

## 9
{{blocco 3.1 Teorema di Fermat}}
**Perché non è sufficiente.** $\nabla f=0$ è solo una condizione necessaria: $f=x^2-y^2$ ha $\nabla f(0,0)=0$ ma l'origine è una sella, e in una variabile $x^3$ ha $f'(0)=0$ senza estremo. Inoltre un estremo può stare dove $f$ non è derivabile (come $|x|$ in $0$) o sulla frontiera: i candidati sono sempre tre liste, cioè i punti critici interni, i punti di non derivabilità e i punti di frontiera.

## 10
{{blocco 3.3 Condizione sufficiente}}
**Con $\det H=0$ il test non decide.** $x^4+y^4$, $-x^4-y^4$ e $x^4-y^4$ hanno tutte $H(0,0)=0$ e sono rispettivamente un minimo, un massimo e una sella: si studia direttamente il segno di $f-f(x_0)$.

## 11
**Procedura.**
1. $f$ è continua su $K$ chiuso e limitato: per Weierstrass massimo e minimo assoluti esistono.
2. Si raccolgono i candidati: i punti critici che stanno *dentro* $K$ (quelli fuori si scartano), gli eventuali punti interni in cui $f$ non è derivabile, e i punti della frontiera. La frontiera si divide in pezzi semplici e ciascuno si parametrizza (un segmento diventa $y=y_0$ con $x\in[a,b]$, una circonferenza $x=R\cos t$, $y=R\sin t$), studiando la funzione di una variabile che ne risulta; i vertici si aggiungono sempre.
3. Si confrontano i valori di $f$ nei candidati: il più grande è il massimo assoluto, il più piccolo il minimo assoluto.

L'Hessiana non serve: un punto critico interno può essere il minimo assoluto oppure no. **Esempio.** $f=x^2+y^2-2x$ sul disco $x^2+y^2\le4$: dentro c'è $(1,0)$ con $f=-1$; sul bordo $f=4-4\cos t$ va da $0$ a $8$. Minimo assoluto $-1$ in $(1,0)$, massimo assoluto $8$ in $(-2,0)$.

## 12
{{blocco 4.1 Matrice jacobiana}}
{{blocco 4.2 Regola della catena}}
**Da ricordare.** Le righe sono le componenti, le colonne le variabili; nel prodotto $J_G\,J_F$ l'ordine è quello delle composizioni, e le dimensioni tornano: $(p\times m)(m\times n)$.

## 13
**Polari nel piano.** $x=\rho\cos\theta$, $y=\rho\sin\theta$, con $\rho\ge0$ e $\theta\in[0,2\pi)$, e $dx\,dy=\rho\,d\rho\,d\theta$.
{{blocco 4.4 Coordinate cilindriche}}
**Da ricordare.** Il fattore davanti al differenziale è il modulo del determinante jacobiano: $\rho$ per le polari e le cilindriche, $r^2\sin\varphi$ per le sferiche. Dimenticarlo è l'errore più frequente.

## 14
{{blocco 4.5 Gradiente, divergenza, rotore}}
**Dominio e codominio.** $\nabla f$ prende uno scalare $f:\mathbb R^n\to\mathbb R$ e dà un campo vettoriale in $\mathbb R^n$. $\operatorname{div}F$ prende un campo $F:\mathbb R^n\to\mathbb R^n$ e dà una funzione scalare. $\operatorname{rot}F$ prende un campo in $\mathbb R^3$ e dà un campo in $\mathbb R^3$ (nel piano è lo scalare $Q_x-P_y$).
{{blocco 4.5 Rotore del gradiente}}

## 15
{{blocco 5.1 Teorema di Fubini}}
{{blocco 5.2 Dominio normale}}
{{blocco 5.2 Formula di riduzione}}
**Da ricordare.** Si disegna il dominio e si sceglie l'ordine in cui gli estremi interni non si spezzano e in cui l'integrando ha una primitiva elementare.

## 16
{{blocco 5.3 Cambiamento di variabili}}
**In pratica.** In polari $\displaystyle\iint_Df\,dx\,dy=\iint_{D'}f(\rho\cos\theta,\rho\sin\theta)\,\rho\,d\rho\,d\theta$: si usano per cerchi, settori e corone. In coordinate ellittiche $x=a\rho\cos\theta$, $y=b\rho\sin\theta$ il fattore è $ab\,\rho$.

## 17
{{blocco 5.4 Integrazione per fili}}
{{blocco 4.4 Coordinate cilindriche}}
**Quale scegliere.** Per fili se il solido sta tra due grafici sopra un dominio $D$; per strati se le sezioni $E_z$ sono semplici; cilindriche se c'è simmetria attorno all'asse $z$; sferiche per sfere e settori sferici.

## 18
{{blocco 5.6 Massa e baricentro}}
{{blocco 5.6 Simmetrie}}
**Da ricordare.** Se $D$ è simmetrico rispetto all'asse $y$ e la densità è pari in $x$, allora $\bar x=0$: l'integrale di $x\,\mu$ è dispari e si annulla, senza fare conti.

## 19
{{blocco 6.1 Curva}}
{{blocco 6.2 Lunghezza}}

## 20
**Curva cartesiana.** Per $y=g(x)$ con $x\in[a,b]$ si ha $\gamma'=(1,g'(x))$, quindi $\displaystyle L=\int_a^b\sqrt{1+g'(x)^2}\,dx$.

**Curva in polari.** Per $\rho=\rho(\theta)$ con $\theta\in[\theta_1,\theta_2]$ si ha $x'^2+y'^2=\rho^2+\rho'^2$, quindi $\displaystyle L=\int_{\theta_1}^{\theta_2}\sqrt{\rho(\theta)^2+\rho'(\theta)^2}\,d\theta$.

**Da ricordare.** Sono due casi della formula generale $L=\int\lVert\gamma'\rVert\,dt$. Sotto radice può comparire un quadrato perfetto con il valore assoluto (come $2\lvert\cos\frac\theta2\rvert$): il valore assoluto si toglie solo dove il segno è fisso.

## 21
{{blocco 6.3 Integrale curvilineo di prima specie}}
**Come si calcola.** Si parametrizza la curva, si calcola $\lVert\gamma'(t)\rVert$, si sostituisce in $f(\gamma(t))\,\lVert\gamma'(t)\rVert$ e si integra in $t$.
{{blocco 6.3 Massa e baricentro}}

## 22
{{blocco 7.1 Integrale curvilineo di seconda specie}}
{{blocco 7.1 Dipendenza}}

## 23
{{blocco 7.2 Campo conservativo}}
{{blocco 7.2 Caratterizzazione}}
{{blocco 7.3 Condizione necessaria}}
{{blocco 7.3 Insieme semplicemente}}
{{blocco 7.3 Irrotazionale su}}
**Il controesempio da conoscere.** $F=\left(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\right)$ su $\mathbb R^2\setminus\{(0,0)\}$ è irrotazionale ma non conservativo: la circuitazione sul cerchio unitario vale $2\pi$. Il dominio ha un buco, quindi non è semplicemente connesso.

**Il potenziale.** Si integra $U_x=P$ rispetto a $x$, aggiungendo una funzione $h(y)$, e si impone $U_y=Q$ per trovare $h$.

## 24
{{blocco 7.4 Bordo orientato}}
{{blocco 7.4 Formula di Gauss}}
**Un'applicazione.** Con $P=-\frac y2$ e $Q=\frac x2$ si ha $Q_x-P_y=1$, quindi l'area di $D$ è $\frac12\oint_{\partial D}(x\,dy-y\,dx)$. Per l'ellisse $x=a\cos t$, $y=b\sin t$ viene $\frac12\int_0^{2\pi}ab\,dt=\pi ab$.

## 25
{{blocco 8.1 Superficie}}
{{blocco 8.2 Area}}
{{blocco 8.3 Flusso}}

## 26
{{blocco 8.4 Teorema della divergenza}}
**A che cosa serve.** Per un flusso uscente da una superficie chiusa è spesso più facile integrare $\operatorname{div}F$ sul volume. Se la superficie non è chiusa, la si chiude con altre facce e si sottrae il flusso che si è aggiunto.

## 27
{{blocco 8.5 Teorema di Stokes}}
**Il legame con Green.** Se $S$ è una regione piana nel piano $z=0$ con $n=k$, allora $\operatorname{rot}F\cdot n=Q_x-P_y$ e $\partial S=\partial D$: Stokes diventa $\oint_{\partial D}P\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dx\,dy$, cioè la formula di Green. Green è Stokes nel piano.

## 28
{{blocco 9.1 Esistenza e unicità}}
{{blocco 9.1 Esistenza globale}}
**Le ipotesi servono.** $y'=\sqrt{|y|}$ con $y(0)=0$: il secondo membro è continuo ma non lipschitziano in $y=0$, e ci sono almeno due soluzioni, $y\equiv0$ e $y=\frac{t^2}{4}$ per $t\ge0$.

**La soluzione è solo locale.** $y'=y^2$ con $y(0)=1$ ha soluzione $y=\frac{1}{1-t}$, che esplode in $t=1$: esiste solo in un intervallo vicino a $t_0$. Per le equazioni lineari questo non succede.

## 29
**Variabili separabili** $y'=a(t)\,b(y)$.
1. Si cercano le soluzioni costanti: gli zeri $\bar y$ di $b$.
2. Si separano le variabili e si integra: $\displaystyle\int\frac{dy}{b(y)}=\int a(t)\,dt+C$.
3. Si ricava $y$, quando è possibile, e si impone la condizione iniziale. Se $y_0$ è uno zero di $b$, la soluzione è la costante $y\equiv y_0$.

{{blocco 9.3 Formula risolutiva}}
**Da ricordare.** $A$ è una qualsiasi primitiva di $a(t)$: nel conto si può scegliere quella senza costante.

## 30
{{blocco 9.4 Struttura delle soluzioni dell'omogenea}}
**L'equazione caratteristica** $\lambda^2+a\lambda+b=0$ dà tre casi per l'integrale generale dell'omogenea:

| Radici | Integrale generale |
|---|---|
| $\lambda_1\ne\lambda_2$ reali | $c_1e^{\lambda_1t}+c_2e^{\lambda_2t}$ |
| $\lambda$ doppia | $(c_1+c_2t)\,e^{\lambda t}$ |
| $\alpha\pm i\beta$ | $e^{\alpha t}(c_1\cos\beta t+c_2\sin\beta t)$ |

{{blocco 9.5 Struttura delle soluzioni della non omogenea}}
{{blocco 9.5 Metodo di somiglianza}}
**Da ricordare.** Risonanza: se $\mu+i\nu$ è già radice dell'equazione caratteristica, $k=1$ (o $2$ se è doppia) e la soluzione particolare si moltiplica per $t^k$.

## 31
{{blocco 10.1 Condizione necessaria}}
{{blocco 10.2 Confronto e confronto asintotico}}
{{blocco 10.2 Criteri del rapporto}}
**Le serie di riferimento.** La geometrica $\sum q^n$ converge se e solo se $|q|<1$, con somma $\frac{1}{1-q}$ se parte da $n=0$. L'armonica generalizzata $\sum\frac{1}{n^p}$ converge se e solo se $p>1$.

**Da ricordare.** La condizione necessaria non è sufficiente: $\sum\frac1n$ ha $a_n\to0$ ma diverge.

## 32
{{blocco 10.3 Criterio di Leibniz}}
{{blocco 10.3 Convergenza assoluta}}
**La differenza.** $\sum\frac{(-1)^n}{n}$ converge per il criterio di Leibniz, ma $\sum\frac1n$ diverge: la prima converge solo semplicemente. Se invece converge $\sum|a_n|$, la serie converge assolutamente, e quindi anche semplicemente.

## 33
{{blocco 10.4 Raggio di convergenza}}
{{blocco 10.4 Convergenza in un punto}}
**Gli estremi.** Dentro $|x-x_0|<R$ c'è convergenza assoluta, fuori non c'è convergenza. Per $x=x_0\pm R$ il raggio non dice niente: si sostituisce ciascun estremo e si studia la serie numerica che ne risulta, un estremo alla volta (Leibniz, confronto, condizione necessaria).

## 34
{{blocco 10.5 Serie di Taylor}}
**Gli sviluppi notevoli** (centro $0$):

| Funzione | Serie | Vale per |
|---|---|---|
| $e^x$ | $\displaystyle\sum_{n\ge0}\frac{x^n}{n!}$ | $x\in\mathbb R$ |
| $\sin x$ | $\displaystyle\sum_{n\ge0}(-1)^n\frac{x^{2n+1}}{(2n+1)!}$ | $x\in\mathbb R$ |
| $\cos x$ | $\displaystyle\sum_{n\ge0}(-1)^n\frac{x^{2n}}{(2n)!}$ | $x\in\mathbb R$ |
| $\dfrac{1}{1-x}$ | $\displaystyle\sum_{n\ge0}x^n$ | $\lvert x\rvert<1$ |
| $\ln(1+x)$ | $\displaystyle\sum_{n\ge1}(-1)^{n+1}\frac{x^n}{n}$ | $-1<x\le1$ |
| $\arctan x$ | $\displaystyle\sum_{n\ge0}(-1)^n\frac{x^{2n+1}}{2n+1}$ | $-1\le x\le1$ |

{{blocco 10.4 Derivazione}}
