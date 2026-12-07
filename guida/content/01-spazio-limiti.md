---
n: 1
title: Lo spazio $\mathbb R^n$, limiti e continuità
short: $\mathbb R^n$, limiti, continuità
map: ℝⁿ, limiti, continuità
lead: Come si misura la vicinanza tra punti, che cosa vuol dire che una funzione di due variabili ha un limite, e come lo si dimostra o lo si smentisce in un esercizio d'esame.
weight: 0.8
family: diff
---

## 1.1 Norma, distanza e stime fondamentali

In Analisi 1 i punti stavano su una retta e la distanza tra due numeri era $|x-y|$. In Analisi 2 un punto ha più coordinate, $(x,y)$ nel piano o $(x,y,z)$ nello spazio, e la prima cosa da fare è decidere come si misura la distanza. Si usa quella che già conosci dalla geometria: la lunghezza del segmento, data da Pitagora. In formule, per $x=(x_1,\dots,x_n)$ e $y=(y_1,\dots,y_n)$ si definiscono il **prodotto scalare**, la **norma** e la **distanza**

$$x\cdot y=x_1y_1+\dots+x_ny_n,\qquad \|x\|=\sqrt{x\cdot x}=\sqrt{x_1^2+\dots+x_n^2},\qquad d(x,y)=\|x-y\|.$$

La norma è la lunghezza del vettore, la distanza è la norma della differenza. Nel piano la distanza dall'origine compare così spesso che le si dà un nome: $r=\sqrt{x^2+y^2}$. Un vettore di norma 1 si chiama **versore**: da ogni $v\neq0$ se ne ottiene uno dividendo per la sua lunghezza, $v/\|v\|$. Ti servirà nel capitolo 2, perché le derivate direzionali si fanno lungo versori.

La norma ha le proprietà che ti aspetti da una lunghezza: è positiva e si annulla solo nel vettore nullo, $\|\lambda x\|=|\lambda|\,\|x\|$, e vale la **disuguaglianza triangolare** $\|x+y\|\le\|x\|+\|y\|$ (un lato di un triangolo non supera la somma degli altri due). Il legame tra prodotto scalare e norme è la disuguaglianza più usata del corso.

:::thm Disuguaglianza di Cauchy–Schwarz [teoria]
Per ogni $x,y\in\mathbb R^n$

$$|x\cdot y|\le\|x\|\,\|y\|,$$

e vale l'uguaglianza se e solo se $x$ e $y$ sono paralleli.
:::

La dimostrazione è breve e vale la pena saperla, perché viene chiesta. Per ogni numero reale $t$ il vettore $x+ty$ ha norma al quadrato non negativa:

$$0\le\|x+ty\|^2=\|x\|^2+2t\,(x\cdot y)+t^2\|y\|^2.$$

A destra c'è un polinomio di secondo grado in $t$ che non diventa mai negativo, quindi il suo discriminante è minore o uguale a zero: $(x\cdot y)^2-\|x\|^2\|y\|^2\le0$, che è la tesi. Geometricamente dice che $x\cdot y=\|x\|\|y\|\cos\alpha$, dove $\alpha$ è l'angolo tra i due vettori, e un coseno non supera 1 in valore assoluto.

Da queste definizioni escono le poche stime che userai in quasi tutti i limiti. L'idea è sempre la stessa: quando $(x,y)\to(0,0)$ la quantità che tende a zero in modo «onesto» è $r$, quindi conviene maggiorare tutto con potenze di $r$. Poiché $x^2\le x^2+y^2$, si ha

$$|x|\le r,\qquad |y|\le r,\qquad\text{quindi}\qquad |x^ay^b|\le r^{a+b}.$$

Un monomio di grado $k$ è al più $r^k$. Per i prodotti misti c'è una stima un po' migliore: da $(|x|-|y|)^2\ge0$ segue $|xy|\le\frac12(x^2+y^2)=\frac{r^2}{2}$. Infine una frazione come $\frac{x^2}{x^2+y^2}$ è compresa tra 0 e 1, perché il numeratore è un pezzo del denominatore: quando la incontri, puoi semplicemente toglierla maggiorandola con 1. Attento a due errori frequenti: $\sqrt{x^2+y^2}$ non è $|x|+|y|$ (vale solo $r\le|x|+|y|\le\sqrt2\,r$), e le stime si fanno sui valori assoluti, perché $xy\le r^2/2$ da solo non dice nulla su quanto $xy$ può essere negativo.

## 1.2 Insiemi aperti, chiusi, limitati, compatti

Per parlare di «punti vicini a $x_0$» si usa la **palla** aperta di centro $x_0$ e raggio $r>0$,

$$B_r(x_0)=\{x\in\mathbb R^n:\ \|x-x_0\|<r\}.$$

Nel piano è un disco senza la circonferenza di bordo, nello spazio una sfera piena senza la superficie. Dato un insieme $E$, guardando che cosa contengono le palle molto piccole attorno a un punto si capisce che posizione ha il punto rispetto a $E$.

:::def Punti interni, esterni, di frontiera, di accumulazione [teoria]
Un punto $x_0$ è **interno** a $E$ se qualche palla $B_r(x_0)$ è tutta contenuta in $E$; è **esterno** se qualche palla non contiene alcun punto di $E$; è **di frontiera** se ogni palla, per quanto piccola, contiene sia punti di $E$ sia punti del complementare. La frontiera si indica con $\partial E$. Infine $x_0$ è **di accumulazione** per $E$ se ogni palla attorno a $x_0$ contiene punti di $E$ diversi da $x_0$; un punto di $E$ che non è di accumulazione si dice **isolato**.
:::

:::fig topologia
Ogni palla attorno a un punto di frontiera esce da $E$, per quanto piccola sia; attorno a un punto interno ce n'è almeno una che resta dentro.
:::

Con questi punti si classificano gli insiemi. $E$ è **aperto** se ogni suo punto è interno, cioè se non contiene nessun punto della propria frontiera. È **chiuso** se il complementare è aperto, il che equivale a dire che contiene tutta la sua frontiera. È **limitato** se sta dentro una palla abbastanza grande, $E\subseteq B_R(0)$. È **compatto** se è chiuso e limitato: è l'ipotesi del teorema di Weierstrass, ed è per questo che la incontrerai ogni volta che si cercano massimi e minimi assoluti.

Nota che «aperto» e «chiuso» non sono l'uno il contrario dell'altro. Un insieme può non essere né aperto né chiuso (se contiene solo una parte della frontiera), e ci sono due insiemi che sono entrambi: $\mathbb R^n$ e l'insieme vuoto, che non hanno frontiera. Un punto isolato fa parte della frontiera, quindi un insieme finito di punti è chiuso.

All'esame gli insiemi sono descritti da disuguaglianze, e il modo pratico di classificarli è questo. Si disegnano i bordi sostituendo ogni disuguaglianza con un'uguaglianza. Se le funzioni coinvolte sono continue, un insieme definito solo da disuguaglianze strette ($<$, $>$, $\neq$) è aperto, uno definito solo da disuguaglianze larghe o uguaglianze ($\le$, $\ge$, $=$) è chiuso; se ci sono entrambe, di solito non è né l'uno né l'altro, perché contiene un pezzo di bordo e non l'altro. Per la limitatezza basta trovare un cerchio che contenga tutto l'insieme; una retta o un ramo di parabola senza restrizioni lo rendono illimitato.

:::ex La corona $E=\{(x,y):\ 1\le x^2+y^2<4\}$
I bordi sono le circonferenze di raggio 1 e 2. La prima appartiene a $E$ (disuguaglianza larga), la seconda no (disuguaglianza stretta): $E$ contiene una parte della sua frontiera ma non tutta, quindi non è né aperto né chiuso. È limitato, perché sta nel disco di raggio 2, ma non è compatto, perché non è chiuso. La frontiera è l'unione delle due circonferenze.
:::

Un'ultima nozione, che serve a capire il significato di «chiuso». Una successione di punti $x_k$ converge a $x$ se $\|x_k-x\|\to0$, e questo succede se e solo se ogni coordinata converge alla coordinata corrispondente. Un insieme è chiuso esattamente quando contiene i limiti di tutte le sue successioni convergenti: non ci si può «avvicinare» a un punto esterno restando dentro.

## 1.3 Dominio e curve di livello

Una funzione di due variabili $f:A\subseteq\mathbb R^2\to\mathbb R$ ha per grafico una superficie, l'insieme dei punti $(x,y,f(x,y))$ dello spazio. Disegnare superfici a mano è difficile, quindi si lavora quasi sempre nel piano $xy$ con due strumenti: il dominio e le curve di livello.

Il **dominio naturale** è l'insieme dei punti in cui l'espressione ha senso. Si trova scrivendo una condizione per ogni pezzo della formula: denominatori diversi da zero, argomenti delle radici di indice pari maggiori o uguali a zero, argomenti dei logaritmi strettamente positivi, argomenti di $\arcsin$ e $\arccos$ in $[-1,1]$. Per ogni condizione disegni la curva di bordo e decidi da che parte stare provando un punto comodo, di solito l'origine. Il dominio è l'intersezione delle regioni, e un esercizio completo si chiude dicendo se è aperto, chiuso, limitato, compatto.

:::ex Dominio di $f(x,y)=\sqrt{4-x^2-y^2}+\ln(y-x^2)$
La radice chiede $x^2+y^2\le4$, il disco chiuso di raggio 2. Il logaritmo chiede $y>x^2$, la regione sopra la parabola con la parabola esclusa. Il dominio è la parte del disco che sta sopra la parabola: è limitato, contiene l'arco di circonferenza che lo chiude in alto ma non l'arco di parabola che lo chiude in basso, quindi non è né aperto né chiuso.
:::

L'**insieme di livello** $c$ è $L_c=\{(x,y)\in A:\ f(x,y)=c\}$, l'insieme dei punti in cui il grafico si trova all'altezza $c$. È la stessa idea delle linee di una carta topografica: dove le curve si addensano la superficie è ripida, dove si diradano è quasi piatta. Per $f(x,y)=x^2+y^2$ le curve di livello sono circonferenze di raggio $\sqrt c$ e il grafico è un paraboloide; per $\sqrt{x^2+y^2}$ sono circonferenze di raggio $c$ e il grafico è un cono; per $x^2-y^2$ sono iperboli, e per $c=0$ la coppia di rette $y=\pm x$, e il grafico è una sella; per $ax+by$ sono rette parallele e il grafico è un piano. Per funzioni di tre variabili gli insiemi di livello sono superfici.

Le curve di livello danno anche un primo indizio sui limiti. Se una funzione è costante su ogni retta per l'origine, ma con valori diversi su rette diverse, allora vicino all'origine prende tutti quei valori e non può avere limite. È esattamente il fenomeno che studiamo nella prossima sezione.

## 1.4 Il limite: definizione, restrizione, direzionali

In una variabile a un punto ci si avvicina solo da destra o da sinistra. Nel piano ci si avvicina da infinite direzioni, e anche lungo curve che girano attorno al punto. Il limite esiste quando la funzione si avvicina allo stesso valore **comunque** ci si avvicini: è una richiesta molto più forte che in Analisi 1, ed è la ragione per cui molti limiti in due variabili non esistono.

:::def Limite [teoria]
Sia $f:A\subseteq\mathbb R^n\to\mathbb R$ e sia $x_0$ un punto di accumulazione di $A$. Si dice che $\lim_{x\to x_0}f(x)=l$ se

$$\forall\varepsilon>0\ \ \exists\delta>0:\qquad x\in A,\ \ 0<\|x-x_0\|<\delta\ \Longrightarrow\ |f(x)-l|<\varepsilon.$$

Il limite vale $+\infty$ se per ogni $M$ esiste $\delta$ tale che $f(x)>M$ per gli stessi $x$.
:::

Leggila così: comunque fissi una tolleranza $\varepsilon$, c'è un'intera palla bucata attorno a $x_0$ in cui $f$ dista meno di $\varepsilon$ da $l$. La palla contiene punti in tutte le direzioni, ed è questo che rende il limite in più variabili esigente. Il valore $f(x_0)$ non conta, perché la condizione $\|x-x_0\|>0$ esclude il punto stesso; serve invece che $x_0$ sia di accumulazione, altrimenti vicino a $x_0$ non ci sarebbero punti su cui controllare. Restano veri, con le stesse dimostrazioni di Analisi 1, l'unicità del limite, le regole per somme, prodotti e quozienti e il **teorema del confronto**: se vicino a $x_0$ vale $|f(x)-l|\le g(x)$ e $g(x)\to0$, allora $f(x)\to l$. Il caso più usato è «limitata per infinitesima fa infinitesima».

Il secondo strumento è la restrizione.

:::thm Restrizione [teoria]
Se $\lim_{x\to x_0}f(x)=l$ e $C\subseteq A$ è un insieme di cui $x_0$ è ancora punto di accumulazione, allora anche la restrizione di $f$ a $C$ tende a $l$ per $x\to x_0$.
:::

È quasi ovvio (se la condizione vale su una palla, vale sui suoi punti che stanno in $C$), ma si usa al contrario ed è così che dimostri che un limite **non esiste**: se lungo due insiemi $C_1$ e $C_2$ trovi due limiti diversi, oppure lungo uno dei due il limite non esiste, allora il limite di $f$ non può esistere. Gli insiemi più comodi sono le rette per il punto. In un punto $x_0$ e lungo il versore $v$, il **limite direzionale** è il limite in una variabile $\lim_{t\to0}f(x_0+tv)$; nell'origine del piano equivale a percorrere le rette $y=mx$ e l'asse $y$.

Il punto delicato è che le rette non bastano. Prendi $f(x,y)=\dfrac{x^2y}{x^4+y^2}$. Lungo $y=mx$ vale $\dfrac{mx^3}{x^4+m^2x^2}=\dfrac{mx}{x^2+m^2}\to0$, e sull'asse $y$ la funzione è nulla: tutti i limiti direzionali sono 0. Lungo la parabola $y=x^2$, però, vale $\dfrac{x^4}{2x^4}=\dfrac12$. Il limite non esiste, anche se nessuna retta lo rivela. Quindi: per dimostrare che un limite non esiste basta trovare due percorsi in disaccordo, ma per dimostrare che esiste nessun numero di percorsi è sufficiente, e serve una stima che valga su tutta la palla.

## 1.5 Leggere i gradi e dimostrare che un limite non esiste

Quasi tutti i limiti d'esame sono nell'origine e si presentano nella forma $0/0$. Prima di calcolare conviene prevedere il risultato, perché la previsione ti dice se cercare due percorsi in disaccordo o una stima. La previsione si fa confrontando i gradi.

Se il limite è in un punto $(x_0,y_0)$ diverso dall'origine, la prima cosa è spostarlo nell'origine con $u=x-x_0$, $v=y-y_0$. Poi sostituisci gli infinitesimi equivalenti (con argomento che tende a zero): $\sin u\sim u$, $1-\cos u\sim\frac{u^2}{2}$, $e^u-1\sim u$, $\ln(1+u)\sim u$. A questo punto numeratore e denominatore sono, almeno nella parte che conta, polinomi, e se ne confrontano i gradi $p$ e $q$. Se $p>q$ il numeratore va a zero più in fretta e il limite è quasi sempre 0, da dimostrare con una stima; se $p=q$ il rapporto dipende di solito dalla direzione e il limite non esiste; se $p<q$ il limite è infinito o non esiste.

Quando il denominatore è sbilanciato, come $x^4+y^2$, il grado ordinario inganna e si usano i **pesi**: si dà a ogni variabile un peso in modo che tutti i termini del denominatore pesino uguale. In $x^4+y^2$ la $x$ pesa 1 e la $y$ pesa 2, così entrambi i termini pesano 4. Se anche il numeratore pesa 4, come $x^2y$, la curva che rivela il problema è quella che rispetta i pesi, $y=kx^2$. In generale, a pesi uguali il limite non esiste e la curva da provare è $y=kx^{\text{peso di }y/\text{peso di }x}$.

:::fig raggi
$f=\dfrac{xy}{x^2+y^2}$ sulla retta $y=mx$ vale $\dfrac{m}{1+m^2}$: una costante diversa su ogni retta. Gradi uguali, limite inesistente.
:::

La dimostrazione di non esistenza ha sempre la stessa forma: si provano gli assi, poi le rette $y=mx$; se il risultato dipende da $m$ si è finito; se tutte le rette danno lo stesso valore, si prova la curva suggerita dai pesi. Si conclude citando la restrizione: «lungo $C_1$ il limite vale $l_1$, lungo $C_2$ vale $l_2\neq l_1$, quindi il limite non esiste». Ecco quattro casi tipici, uno per comportamento: $\dfrac{x^3}{x^2+y^2}$ ha gradi 3 contro 2 e tende a 0, con la stima $|f|\le|x|$; $\dfrac{xy}{x^2+y^2}$ ha gradi 2 contro 2 e non ha limite, perché sulle rette vale $\frac{m}{1+m^2}$; $\dfrac{x^2y}{x^4+y^2}$ ha pesi 4 contro 4 e non ha limite, perché su $y=kx^2$ vale $\frac{k}{1+k^2}$; $\dfrac{1-\cos(x^2+y^2)}{(x^2+y^2)^2}$ diventa $\frac{r^4/2}{r^4}$ e tende a $\frac12$.

Ricorda che la lettura dei gradi è una previsione, non una dimostrazione, e che un solo percorso non dimostra niente: dà soltanto il candidato.

## 1.6 Dimostrare che un limite esiste: stime e polari

Per dimostrare che un limite esiste bisogna controllare tutti i punti vicini contemporaneamente, ed è qui che servono le stime di 1.1. Si trova prima il candidato $l$ (con i gradi o con un percorso qualsiasi), poi si maggiora $|f-l|$ con una funzione semplice che tende a zero, e si conclude con il confronto. Per maggiorare una frazione si ingrandisce il numeratore o si rimpicciolisce il denominatore, mai il contrario; oltre alle stime su $|x|$, $|y|$, $|xy|$ sono utili $|\sin u|\le|u|$ e $0\le1-\cos u\le\frac{u^2}{2}$. Per esempio, per $\dfrac{x^2y}{x^2+y^2}$ basta osservare che $\frac{x^2}{x^2+y^2}\le1$, quindi $|f|\le|y|\to0$.

Le **coordinate polari** sono lo stesso metodo scritto in un'altra forma. Posto $x=x_0+r\cos\theta$, $y=y_0+r\sin\theta$, la distanza dal punto è proprio $r$, e si scrive $|f-l|$ come funzione $F(r,\theta)$. Il limite vale $l$ se si trova una maggiorazione

$$|f(x,y)-l|=F(r,\theta)\le g(r)\qquad\text{con }g(r)\to0\text{ e }g\text{ indipendente da }\theta.$$

L'indipendenza da $\theta$ è il cuore del metodo: significa che la stima vale su tutta la palla di raggio $r$, non su una retta alla volta.

:::ex $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^3+y^3}{x^2+y^2}$
I gradi sono 3 contro 2, quindi il candidato è 0. In polari la funzione diventa $\dfrac{r^3(\cos^3\theta+\sin^3\theta)}{r^2}=r(\cos^3\theta+\sin^3\theta)$. Poiché $|\cos^3\theta+\sin^3\theta|\le|\cos\theta|^3+|\sin\theta|^3\le\cos^2\theta+\sin^2\theta=1$, si ha $|f|\le r$ per ogni $\theta$, e il limite vale 0.
:::

L'errore classico è fermarsi prima della stima. Per $\dfrac{x^2y}{x^4+y^2}$ le polari danno $\dfrac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta}$, che per ogni $\theta$ fissato tende a zero. Ma il denominatore si avvicina a zero quando $\sin\theta$ è piccolo, cioè vicino all'asse $x$, e nessuna funzione della sola $r$ sta sopra a tutto: hai calcolato soltanto i limiti direzionali, e sappiamo già che il limite non esiste.

## 1.7 Continuità, funzioni a tratti, Weierstrass

:::def Continuità [teoria]
$f:A\to\mathbb R$ è continua in $x_0\in A$ se $x_0$ è isolato oppure se $\displaystyle\lim_{x\to x_0}f(x)=f(x_0)$. È continua su $A$ se lo è in ogni punto di $A$.
:::

Somme, prodotti, quozienti (dove il denominatore non si annulla) e composizioni di funzioni continue sono continue. Ne segue che polinomi, esponenziali, logaritmi, funzioni trigonometriche, radici e tutte le loro combinazioni sono continue dove sono definite: nella pratica, la continuità va studiata solo nei punti in cui la formula cambia.

All'esame il caso tipico è una funzione definita a tratti: una formula $g(x,y)$ per $(x,y)\neq(0,0)$ e un valore $a$ nell'origine, a volte con un parametro. Fuori dall'origine $f$ coincide con $g$, che è continua perché è combinazione di funzioni continue. Nell'origine si calcola $\lim_{(x,y)\to(0,0)}g(x,y)$ con i metodi delle due sezioni precedenti, e $f$ è continua se e solo se il limite esiste **e vale $a$**. Se $a$ dipende da un parametro, il parametro va scelto in modo che $a$ sia uguale al limite; se il limite non esiste, nessun valore del parametro rende $f$ continua.

:::ex $f(x,y)=\dfrac{3y\sqrt{|xy|}}{|y|^3+2|x|}$ per $(x,y)\neq(0,0)$, $f(0,0)=0$
Sugli assi $f$ vale 0, quindi l'unico candidato compatibile con la continuità è 0. Il denominatore contiene $|y|^3$ e $|x|$: con i pesi, $y$ pesa 1 e $x$ pesa 3, e il denominatore pesa 3. Il numeratore pesa $1+\frac{3+1}{2}=3$, lo stesso: c'è da aspettarsi che il limite non esista, lungo la curva $x=y^3$. Infatti per $y>0$ si ha $3y\sqrt{y^4}=3y^3$ al numeratore e $3y^3$ al denominatore, cioè $f=1$. Lungo $x=y^3$ il limite è $1\neq0$: $f$ non è continua nell'origine.
:::

Le funzioni continue sui compatti hanno una proprietà che userai nel capitolo 3 come punto di partenza.

:::thm Teorema di Weierstrass [teoria]
Sia $K\subset\mathbb R^n$ non vuoto, chiuso e limitato, e sia $f:K\to\mathbb R$ continua. Allora $f$ ammette massimo e minimo assoluti su $K$.
:::

Ognuna delle tre ipotesi è necessaria, e saperlo mostrare con un controesempio è una tipica domanda di teoria. Senza la chiusura: $x^2+y^2$ sul disco aperto $x^2+y^2<1$ si avvicina a 1 senza raggiungerlo, quindi non ha massimo. Senza la limitatezza: $f(x,y)=x$ sul semipiano $x\ge0$ cresce senza limite. Senza la continuità: $\frac{1}{x^2+y^2}$ con $f(0,0)=0$ sul disco chiuso è illimitata vicino all'origine. Il teorema, poi, garantisce che massimo e minimo esistono ma non dice dove sono, ed è una condizione sufficiente, non necessaria: $e^{-x^2-y^2}$ ha massimo su tutto $\mathbb R^2$, che non è limitato.

:::exam
In media poco meno di un quesito per prova. Quasi sempre è una funzione a tratti: si chiede se è continua nell'origine, o per quale valore del parametro lo è; a volte il limite è in un punto diverso dall'origine, e conviene traslarlo in $(0,0)$ prima di tutto. Leggi i gradi (o i pesi) prima di fare qualunque conto: decidono se cercare due percorsi in disaccordo o una stima uniforme. Nei Vero/Falso di teoria tornano Weierstrass con le sue ipotesi, anche in forma contronominale (una funzione continua senza massimo su un insieme: l'insieme non è compatto), e la differenza tra «tutti i limiti direzionali coincidono» e «il limite esiste».
:::
