---
n: 1
title: Lo spazio $\mathbb R^n$, limiti e continuità
short: $\mathbb R^n$, limiti, continuità
map: ℝⁿ, limiti, continuità
lead: Come si misura la vicinanza tra punti, quali insiemi si incontrano e che cosa vuol dire che una funzione di più variabili ha un limite.
weight: 1.4
family: diff
---

## 1.1 Norma, distanza e stime fondamentali

In Analisi 2 un punto ha più coordinate: $(x,y)\in\mathbb R^2$, $(x,y,z)\in\mathbb R^3$, in generale $x=(x_1,\dots,x_n)\in\mathbb R^n$. Tutto il capitolo si regge su una sola idea: **misurare quanto due punti sono vicini**.

:::def Prodotto scalare, norma, distanza

$$x\cdot y=x_1y_1+\dots+x_ny_n,\qquad \|x\|=\sqrt{x_1^2+\dots+x_n^2},\qquad d(x,y)=\|x-y\|.$$

La norma è la lunghezza del vettore, la distanza è la lunghezza del segmento tra due punti. Nel piano la distanza dall'origine si indica con $r=\sqrt{x^2+y^2}$. Un **versore** è un vettore di norma 1; da ogni $v\ne0$ se ne ottiene uno con $v/\|v\|$.
:::

:::thm Disuguaglianza di Cauchy–Schwarz e proprietà della norma [teoria]

$$|x\cdot y|\le\|x\|\,\|y\|,$$

con uguaglianza solo se $x$ e $y$ sono paralleli. Inoltre: $\|x\|\ge0$ e $\|x\|=0$ solo per $x=0$; $\|\lambda x\|=|\lambda|\,\|x\|$; $\|x+y\|\le\|x\|+\|y\|$ (disuguaglianza triangolare).

Perché vale Cauchy–Schwarz: per ogni $t\in\mathbb R$ si ha $0\le\|x+ty\|^2=\|x\|^2+2t\,x\cdot y+t^2\|y\|^2$. Un polinomio di secondo grado in $t$ che non è mai negativo ha discriminante $\le0$: $(x\cdot y)^2-\|x\|^2\|y\|^2\le0$.
:::

Le stime seguenti sono gli attrezzi di quasi tutti i limiti del corso. Servono a sostituire un'espressione complicata con una potenza di $r$, che tende a 0 quando $(x,y)\to(0,0)$.

| Stima | Perché vale | A cosa serve |
|---|---|---|
| $\lvert x\rvert\le r,\ \lvert y\rvert\le r$ | $x^2\le x^2+y^2$ | un monomio di grado $k$ è al massimo $r^k$: $\lvert x^ay^b\rvert\le r^{a+b}$ |
| $\lvert xy\rvert\le r^2/2$ | $(\lvert x\rvert-\lvert y\rvert)^2\ge0$ | termini misti come $xy$, $x^2y^2$ |
| $\dfrac{x^2}{x^2+y^2}\le1$ | il numeratore è un pezzo del denominatore | eliminare una frazione limitata |
| $r\le\lvert x\rvert+\lvert y\rvert\le\sqrt2\,r$ | si elevano al quadrato i membri | denominatori con valori assoluti |

:::warn
$\sqrt{x^2+y^2}$ non è $|x|+|y|$. E le stime si fanno sui valori assoluti: serve $|xy|\le r^2/2$, non $xy\le r^2/2$.
:::

## 1.2 Insiemi aperti, chiusi, limitati, compatti

Per dire "vicino a un punto" si usa la **palla** di centro $x_0$ e raggio $r>0$:

$$B_r(x_0)=\{x\in\mathbb R^n:\ \|x-x_0\|<r\}.$$

Nel piano è un disco senza bordo, nello spazio una sfera piena senza bordo. Guardando che cosa contengono le palle piccole attorno a un punto, lo si classifica rispetto a un insieme $E$.

:::def Punti interni, esterni, di frontiera, di accumulazione [teoria]
- $x_0$ è **interno** a $E$ se esiste una palla $B_r(x_0)$ tutta contenuta in $E$.
- $x_0$ è **esterno** a $E$ se esiste una palla $B_r(x_0)$ che non contiene punti di $E$.
- $x_0$ è **di frontiera** se ogni palla $B_r(x_0)$ contiene sia punti di $E$ sia punti fuori da $E$. L'insieme dei punti di frontiera si indica con $\partial E$.
- $x_0$ è **di accumulazione** per $E$ se ogni palla $B_r(x_0)$ contiene punti di $E$ diversi da $x_0$. Un punto di $E$ che non è di accumulazione si dice **isolato**.
:::

:::fig topologia
Ogni palla attorno a un punto di frontiera esce da $E$, per quanto piccola sia.
:::

:::def Aperto, chiuso, limitato, compatto [teoria]
- $E$ è **aperto** se ogni suo punto è interno.
- $E$ è **chiuso** se il complementare è aperto; equivalentemente, se contiene tutta la sua frontiera.
- $E$ è **limitato** se sta dentro una palla: $E\subseteq B_R(0)$ per qualche $R$.
- $E$ è **compatto** se è chiuso e limitato.
:::

:::method Riconoscere un insieme descritto da disuguaglianze
1. Disegna i bordi: sostituisci ogni disuguaglianza con un'uguaglianza.
2. Se le funzioni sono continue: solo disuguaglianze strette ($<$, $>$, $\ne$) danno un aperto; solo disuguaglianze larghe ($\le$, $\ge$, $=$) danno un chiuso; se sono miste, di solito l'insieme non è né aperto né chiuso.
3. Per la limitatezza cerca un cerchio che contenga l'insieme. Una retta o una parabola senza restrizioni lo rendono illimitato.
:::

:::ex $E=\{(x,y):\ 1\le x^2+y^2<4\}$
+ I bordi sono le circonferenze $x^2+y^2=1$ (inclusa, disuguaglianza larga) e $x^2+y^2=4$ (esclusa, disuguaglianza stretta).
+ $E$ contiene una parte della frontiera e non l'altra: non è aperto né chiuso.
+ Sta nel disco di raggio 2: è limitato. Non è compatto perché non è chiuso.
= Corona né aperta né chiusa, limitata, non compatta; $\partial E$ è formata dalle due circonferenze.
:::

:::warn
"Aperto" e "chiuso" non sono contrari: un insieme può non essere né l'uno né l'altro, e $\mathbb R^n$ e $\emptyset$ sono entrambe le cose. Un punto isolato sta nella frontiera: $\{(0,0)\}$ è chiuso.
:::

Una successione di punti $x_k\in\mathbb R^n$ converge a $x$ se $\|x_k-x\|\to0$, il che equivale a dire che ogni coordinata converge alla coordinata corrispondente. Un insieme è chiuso se e solo se contiene i limiti delle sue successioni convergenti.

## 1.3 Dominio e curve di livello

Una funzione di due variabili $f:A\subseteq\mathbb R^2\to\mathbb R$ ha per grafico la superficie $z=f(x,y)$ in $\mathbb R^3$. Disegnare superfici è difficile, quindi si lavora nel piano con due strumenti: il dominio e le curve di livello.

:::def Dominio naturale e insiemi di livello
Il dominio naturale è l'insieme dei punti in cui l'espressione ha senso. L'insieme di livello $c$ è

$$L_c=\{(x,y)\in A:\ f(x,y)=c\},$$

cioè i punti in cui il grafico è ad altezza $c$: è la stessa idea delle curve di una carta topografica. Per $f$ di tre variabili gli insiemi di livello sono superfici.
:::

:::method Trovare il dominio
1. Scrivi una condizione per ogni pezzo: denominatore $\ne0$; radice di indice pari, argomento $\ge0$; logaritmo, argomento $>0$; $\arcsin$ e $\arccos$, argomento in $[-1,1]$.
2. Per ogni condizione disegna la curva di bordo e scegli il lato giusto provando un punto comodo, per esempio l'origine.
3. Interseca le regioni. Concludi dicendo se il dominio è aperto, chiuso, limitato, compatto.
:::

:::ex Dominio di $f(x,y)=\sqrt{4-x^2-y^2}+\ln(y-x^2)$
+ Radice: $x^2+y^2\le4$, disco chiuso di raggio 2.
+ Logaritmo: $y>x^2$, la regione sopra la parabola, parabola esclusa.
+ Intersezione: i punti del disco che stanno sopra la parabola.
= Insieme limitato, né aperto né chiuso: contiene l'arco di circonferenza ma non l'arco di parabola.
:::

| Funzione | Curve di livello $f=c$ | Grafico |
|---|---|---|
| $x^2+y^2$ | circonferenze di raggio $\sqrt c$ | paraboloide |
| $\sqrt{x^2+y^2}$ | circonferenze di raggio $c$ | cono |
| $x^2-y^2$ | iperboli; per $c=0$ le rette $y=\pm x$ | sella |
| $ax+by$ | rette parallele | piano |

Le curve di livello raccontano la forma del grafico: dove si addensano la superficie è ripida. Se sono **rette per l'origine**, la funzione dipende solo dalla direzione: è il segnale che il limite nell'origine non esiste, come vedremo tra poco.

## 1.4 Il limite: definizione, restrizione, direzionali

In una variabile ci si avvicina a $x_0$ solo da destra o da sinistra. Nel piano ci si avvicina a un punto da infinite direzioni e lungo infinite curve. Il limite esiste quando la funzione si avvicina allo stesso valore **comunque** ci si avvicini.

:::def Limite [teoria]
Sia $f:A\subseteq\mathbb R^n\to\mathbb R$ e $x_0$ di accumulazione per $A$. Si scrive $\lim_{x\to x_0}f(x)=l$ se

$$\forall\varepsilon>0\ \ \exists\delta>0:\quad x\in A,\ 0<\|x-x_0\|<\delta\ \Rightarrow\ |f(x)-l|<\varepsilon.$$

La condizione riguarda tutti i punti di una palla attorno a $x_0$, non quelli di una retta. Il valore $f(x_0)$ non conta, perché si chiede $\|x-x_0\|>0$. Il limite $+\infty$ si definisce allo stesso modo, con $f(x)>M$ al posto di $|f(x)-l|<\varepsilon$.
:::

Valgono, con le stesse dimostrazioni di Analisi 1, l'unicità del limite, le regole per somme, prodotti e quozienti e il teorema del confronto.

:::thm Confronto
Se vicino a $x_0$ vale $|f(x)-l|\le g(x)$ e $g(x)\to0$, allora $f(x)\to l$. Caso più usato: una funzione limitata per una che tende a 0 tende a 0.
:::

:::thm Restrizione [teoria]
Se $\lim_{x\to x_0}f(x)=l$ e $C\subseteq A$ è un insieme di cui $x_0$ è punto di accumulazione, allora anche la restrizione di $f$ a $C$ tende a $l$.
:::

La restrizione si usa al contrario, per dimostrare che un limite **non** esiste: se lungo due insiemi $C_1$ e $C_2$ (due rette, una retta e una parabola) si trovano limiti diversi, oppure lungo uno il limite non esiste, allora il limite di $f$ non esiste.

:::def Limite direzionale
Dato un versore $v$, il limite direzionale in $x_0$ è $\lim_{t\to0}f(x_0+tv)$, un limite in una variabile. Nell'origine del piano si usano $v=(\cos\theta,\sin\theta)$, oppure le rette $y=mx$ e l'asse $y$.
:::

:::warn Tutte le rette non bastano
$f(x,y)=\dfrac{x^2y}{x^4+y^2}$. Lungo $y=mx$ vale $\dfrac{mx^3}{x^4+m^2x^2}=\dfrac{mx}{x^2+m^2}\to0$, e sull'asse $y$ vale 0: tutti i limiti direzionali sono 0. Ma lungo la parabola $y=x^2$ vale $\dfrac{x^4}{2x^4}=\dfrac12$. Il limite in $(0,0)$ non esiste.
:::

## 1.5 Leggere i gradi e dimostrare che un limite non esiste

Quasi tutti i limiti d'esame sono nell'origine e hanno la forma $0/0$. Prima di calcolare conviene **prevedere** il risultato confrontando i gradi di numeratore e denominatore.

:::method Lettura dei gradi
1. Se il limite è in $(x_0,y_0)$, porta il punto nell'origine con $u=x-x_0$, $v=y-y_0$.
2. Sostituisci gli infinitesimi equivalenti (con argomento che tende a 0): $\sin u\sim u$, $1-\cos u\sim u^2/2$, $e^u-1\sim u$, $\ln(1+u)\sim u$.
3. Confronta il grado $p$ del numeratore con il grado $q$ del denominatore: se $p>q$ il limite è probabilmente 0 (va dimostrato con una stima); se $p=q$ di solito non esiste; se $p<q$ di solito è infinito o non esiste.
4. Se il denominatore è sbilanciato, come $x^4+y^2$, dai **pesi** diversi alle variabili: qui $x$ pesa 1 e $y$ pesa 2, così ogni termine pesa 4. Se numeratore e denominatore pesano uguale, la curva che rivela il problema è $y=kx^2$.
:::

:::method Dimostrare che il limite non esiste
1. Prova gli assi $y=0$ e $x=0$.
2. Prova le rette $y=mx$: se il risultato dipende da $m$, il limite non esiste.
3. Se tutte le rette danno lo stesso valore, prova la curva suggerita dai pesi: $y=kx^2$, $x=ky^2$, $y=kx^3$.
4. Concludi con la restrizione: "lungo $C_1$ il limite vale $l_1$, lungo $C_2$ vale $l_2\ne l_1$, quindi il limite non esiste".
:::

:::fig raggi
$f=\dfrac{xy}{x^2+y^2}$ su $y=mx$ vale $\dfrac{m}{1+m^2}$: una costante diversa su ogni retta. Gradi uguali (2 e 2), limite inesistente.
:::

| Limite in $(0,0)$ | Gradi | Esito |
|---|---|---|
| $\dfrac{x^3}{x^2+y^2}$ | 3 contro 2 | 0, con la stima $\lvert f\rvert\le\lvert x\rvert$ |
| $\dfrac{xy}{x^2+y^2}$ | 2 contro 2 | non esiste: $\frac{m}{1+m^2}$ dipende da $m$ |
| $\dfrac{x^2y}{x^4+y^2}$ | pesi 4 contro 4 | non esiste: su $y=kx^2$ vale $\frac{k}{1+k^2}$ |
| $\dfrac{1-\cos(x^2+y^2)}{(x^2+y^2)^2}$ | $\frac{r^4/2}{r^4}$ | $\frac12$ |

:::warn
Un percorso solo non dimostra niente: dà soltanto il candidato. E la lettura dei gradi è una previsione, non una dimostrazione.
:::

## 1.6 Dimostrare che un limite esiste: stime e polari

Per dimostrare che il limite esiste bisogna controllare tutti i punti vicini insieme, non una curva alla volta. Lo strumento è il confronto: si cerca una funzione semplice che sta sopra $|f-l|$ e tende a 0.

:::method Stima diretta
1. Trova il candidato $l$, con i gradi o con un percorso.
2. Maggiora $|f-l|$ un pezzo alla volta con le stime di 1.1 e con $|\sin u|\le|u|$, $0\le1-\cos u\le u^2/2$.
3. Arriva a una funzione che tende a 0 (per esempio $r$ o $|x|$) e concludi con il confronto.
:::

:::method Coordinate polari, fatte bene
1. Poni $x=x_0+r\cos\theta$, $y=y_0+r\sin\theta$ e scrivi $|f-l|=F(r,\theta)$.
2. Trova una maggiorazione $F(r,\theta)\le g(r)$ con $g(r)\to0$ **che non dipende da $\theta$**.
3. Allora il limite è $l$.
:::

:::ex $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^3+y^3}{x^2+y^2}$
+ Gradi: 3 contro 2, candidato 0.
+ In polari: $\dfrac{r^3(\cos^3\theta+\sin^3\theta)}{r^2}=r(\cos^3\theta+\sin^3\theta)$.
+ Stima uniforme: $|\cos^3\theta+\sin^3\theta|\le|\cos\theta|^3+|\sin\theta|^3\le\cos^2\theta+\sin^2\theta=1$.
= $|f|\le r\to0$ per ogni $\theta$: il limite vale 0.
:::

:::warn Polari senza stima uniforme
Per $\dfrac{x^2y}{x^4+y^2}$ le polari danno $\dfrac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta}$, che per ogni $\theta$ fissato tende a 0. Eppure il limite non esiste: senza una maggiorazione indipendente da $\theta$ hai calcolato solo i limiti direzionali.
:::

Per maggiorare una frazione si ingrandisce il numeratore o si rimpicciolisce il denominatore, mai il contrario.

## 1.7 Continuità, funzioni a tratti, Weierstrass

:::def Continuità [teoria]
$f$ è continua in $x_0\in A$ se $x_0$ è isolato oppure se $\lim_{x\to x_0}f(x)=f(x_0)$. È continua su $A$ se lo è in ogni punto di $A$.
:::

:::thm Funzioni combinate
Somme, prodotti, quozienti con denominatore non nullo e composizioni di funzioni continue sono continue. Quindi polinomi, esponenziali, logaritmi, funzioni trigonometriche, radici e loro combinazioni sono continue nel loro dominio.
:::

All'esame compare quasi sempre una funzione definita a tratti: una formula $g(x,y)$ fuori dall'origine e un valore $a$ nell'origine.

:::method Continuità di una funzione a tratti
1. Fuori dall'origine $f=g$ è continua perché è combinazione di funzioni continue.
2. Nell'origine calcola $\lim_{(x,y)\to(0,0)}g(x,y)$ con i metodi di 1.5 e 1.6.
3. $f$ è continua in $(0,0)$ se e solo se il limite esiste **e vale $a$**. Se $a$ dipende da un parametro, il parametro va scelto uguale al limite.
:::

:::ex $f(x,y)=\dfrac{3y\sqrt{|xy|}}{|y|^3+2|x|}$ per $(x,y)\ne(0,0)$, $f(0,0)=0$: è continua?
+ Sugli assi $f=0$: il candidato è 0.
+ Pesi: al denominatore compaiono $|y|^3$ e $|x|$, quindi $x$ pesa 3 e $y$ pesa 1. Il numeratore pesa $1+\frac{3+1}{2}=3$, come il denominatore: prova la curva $x=y^3$.
+ Su $x=y^3$ con $y>0$: numeratore $3y\sqrt{y^4}=3y^3$, denominatore $3y^3$, quindi $f=1$.
= Lungo $x=y^3$ il limite è $1\ne0$: $f$ non è continua in $(0,0)$.
:::

:::thm Teorema di Weierstrass [teoria]
Sia $K\subset\mathbb R^n$ non vuoto, chiuso e limitato, e $f:K\to\mathbb R$ continua. Allora $f$ ha massimo e minimo assoluti su $K$.
:::

Ogni ipotesi serve. Se manca, la tesi può cadere:

| Ipotesi che manca | Controesempio | Che cosa succede |
|---|---|---|
| $K$ chiuso | $x^2+y^2$ sul disco aperto $x^2+y^2<1$ | si avvicina a 1 senza raggiungerlo: niente massimo |
| $K$ limitato | $f=x$ sul semipiano $x\ge0$ | cresce senza limite |
| $f$ continua | $\frac{1}{x^2+y^2}$, con $f(0,0)=0$, sul disco chiuso | illimitata vicino all'origine |

:::warn
Weierstrass dice che massimo e minimo esistono, non dove sono: per trovarli serve il capitolo 3. Ed è una condizione sufficiente, non necessaria: $e^{-x^2-y^2}$ ha massimo su tutto $\mathbb R^2$, che non è limitato.
:::
