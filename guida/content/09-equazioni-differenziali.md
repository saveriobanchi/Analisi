---
n: 9
title: Equazioni differenziali
short: Equazioni differenziali
map: Equazioni differenziali
lead: Che cos'è un problema di Cauchy e quando ha una sola soluzione, come si studiano le soluzioni senza risolvere l'equazione, e come si risolvono le equazioni a variabili separabili, le lineari del primo ordine e le lineari del secondo ordine a coefficienti costanti.
weight: 1.7
family: ode
---

## 9.1 Problema di Cauchy, esistenza e unicità

Un'equazione differenziale è un'equazione in cui l'incognita è una funzione $y(t)$ e compaiono le sue derivate. L'**ordine** è quello della derivata più alta. Un'equazione del primo ordine in forma normale si scrive

$$y'=f(t,y),$$

e una sua **soluzione** è una funzione $y$ derivabile su un intervallo $I$ tale che $y'(t)=f(t,y(t))$ per ogni $t\in I$. L'insieme di tutte le soluzioni, scritto con le sue costanti arbitrarie, si chiama **integrale generale**.

C'è un modo geometrico di leggere l'equazione che aiuta molto. In ogni punto $(t,y)$ del piano l'equazione prescrive una pendenza, $f(t,y)$; disegnando un trattino con quella pendenza in tanti punti si ottiene il campo delle pendenze, e una soluzione è una curva che in ogni suo punto ha esattamente la pendenza del trattino.

:::fig pendenze
Campo delle pendenze di $y'=y+t$: ogni trattino ha la pendenza $y+t$ del suo punto e le soluzioni seguono i trattini. Quella blu, $y=e^t-t-1$, è l'unica che passa per l'origine.
:::

Dalla figura si vede che per ogni punto passa una soluzione, e una sola. Scegliere il punto di partenza è il **problema di Cauchy**: trovare la soluzione che soddisfa $y(t_0)=y_0$. Per un'equazione del secondo ordine servono due condizioni, la posizione $y(t_0)=y_0$ e la velocità $y'(t_0)=y_1$, come in meccanica servono posizione e velocità iniziali per determinare il moto.

:::thm Esistenza e unicità locale [teoria]
Sia $f$ continua su un aperto $A\subseteq\mathbb R^2$ e localmente lipschitziana in $y$ (basta che $\frac{\partial f}{\partial y}$ sia continua su $A$), e sia $(t_0,y_0)\in A$. Allora esiste $\delta>0$ tale che il problema di Cauchy $y'=f(t,y)$, $y(t_0)=y_0$ ha una e una sola soluzione definita in $[t_0-\delta,\ t_0+\delta]$.
:::

Il teorema garantisce la soluzione solo vicino a $t_0$, e non per caso: le soluzioni possono smettere di esistere. Per le equazioni lineari, invece, non succede.

:::thm Esistenza globale per le lineari [teoria]
Se $a(t)$ e $b(t)$ sono continue su un intervallo $I$, ogni soluzione di $y'+a(t)\,y=b(t)$ è definita su tutto $I$. Lo stesso vale per le equazioni lineari di ordine superiore con coefficienti continui.
:::

Le ipotesi del teorema locale servono davvero, e i due controesempi da conoscere ne mostrano i limiti. L'equazione $y'=\sqrt{|y|}$ con $y(0)=0$ ha almeno due soluzioni: la costante $y\equiv0$ e la funzione che vale 0 per $t<0$ e $\frac{t^2}{4}$ per $t\ge0$. L'unicità cade perché $\sqrt{|y|}$ non è lipschitziana vicino a $y=0$ (la sua derivata esplode). L'equazione $y'=y^2$ con $y(0)=1$ ha la soluzione $y=\frac{1}{1-t}$, che esiste solo per $t<1$ ed esplode in tempo finito: l'equazione non è lineare, e la crescita quadratica fa scappare la soluzione all'infinito.

L'unicità ha una conseguenza che si usa continuamente: **due soluzioni diverse non possono incontrarsi**, perché nel punto di incontro il problema di Cauchy avrebbe due soluzioni. Per le equazioni autonome, quelle della forma $y'=g(y)$ in cui $t$ non compare, questo permette di disegnare le soluzioni senza risolvere nulla. Ogni zero $c$ di $g$ dà una soluzione costante $y\equiv c$, perché la sua derivata è zero e $g(c)=0$. Una soluzione che parte tra due zeri consecutivi di $g$ resta tra di essi per sempre, perché non può attraversare le soluzioni costanti. E il segno di $y'$ è il segno di $g(y)$: la soluzione cresce dove $g>0$ e decresce dove $g<0$. Per esempio $y'=y(1-y)$ con $y(0)=\frac12$: gli zeri sono 0 e 1, la soluzione parte tra i due, ci resta, ed è crescente perché lì $y(1-y)>0$; per $t\to+\infty$ si avvicina a 1. Domande come «la soluzione è crescente?» o «la soluzione è limitata?» si risolvono così, in una riga.

## 9.2 Equazioni a variabili separabili

Un'equazione è a variabili separabili se il secondo membro è il prodotto di una funzione di $t$ e di una funzione di $y$:

$$y'=a(t)\,b(y).$$

L'idea è portare tutto ciò che dipende da $y$ a sinistra e tutto ciò che dipende da $t$ a destra, e integrare. Prima però vanno trovate le **soluzioni costanti**: ogni $\bar y$ con $b(\bar y)=0$ dà la soluzione $y\equiv\bar y$, e separando le variabili (cioè dividendo per $b(y)$) queste soluzioni si perderebbero. Dove $b(y)\neq0$ si divide e si integra:

$$\frac{y'}{b(y)}=a(t)\qquad\Longrightarrow\qquad\int\frac{dy}{b(y)}=\int a(t)\,dt+C.$$

Si ricava poi $y$ in funzione di $t$ e di $C$, quando è possibile, e si impone la condizione iniziale per trovare $C$; se il dato iniziale $y_0$ è uno zero di $b$, la soluzione è semplicemente la costante. L'ultimo passo, che molti dimenticano, è l'intervallo: la soluzione del problema di Cauchy vive sul più grande intervallo che contiene $t_0$ su cui la formula ha senso. Se $b$ è $C^1$ vale l'unicità, e quindi le soluzioni non costanti non toccano mai quelle costanti: hanno segno fisso rispetto a esse.

:::ex $y'=2t\,y^2$ con $y(0)=1$
L'unica soluzione costante è $y\equiv0$, che non soddisfa $y(0)=1$. Separando, $\int\frac{dy}{y^2}=\int2t\,dt$, cioè $-\frac1y=t^2+C$, da cui $y=-\frac{1}{t^2+C}$. Con $y(0)=1$ si ha $-\frac1C=1$, quindi $C=-1$ e $y=\frac{1}{1-t^2}$. La formula non ha senso in $t=\pm1$, e l'intervallo che contiene $t_0=0$ è $(-1,1)$: la soluzione esplode in tempo finito in entrambe le direzioni.
:::

Le equazioni separabili sono anche il caso tipico in cui le opzioni propongono soluzioni con intervalli diversi: due risposte possono avere la stessa formula e differire solo per l'intervallo di definizione.

## 9.3 Lineari del primo ordine

Un'equazione lineare del primo ordine è

$$y'+a(t)\,y=b(t),$$

con $a$ e $b$ continue su un intervallo $I$. Si chiama lineare perché $y$ e $y'$ compaiono solo alla prima potenza, senza essere moltiplicate tra loro. Il trucco per risolverla è trasformare il primo membro nella derivata di un prodotto. Se $A(t)$ è una primitiva di $a(t)$, moltiplicando l'equazione per $e^{A(t)}$ il primo membro diventa $y'e^{A}+a\,y\,e^{A}=\big(y\,e^{A}\big)'$, quindi $\big(y\,e^{A}\big)'=b\,e^{A}$. Integrando e dividendo per $e^{A}$ si ottiene la formula.

:::thm Formula risolutiva delle lineari del primo ordine [teoria]
Sia $y'+a(t)\,y=b(t)$ con $a,b$ continue su un intervallo $I$, e sia $A(t)$ una primitiva di $a(t)$. L'integrale generale è

$$y(t)=e^{-A(t)}\left(\int b(t)\,e^{A(t)}\,dt+C\right),\qquad C\in\mathbb R,$$

e ogni soluzione è definita su tutto $I$.
:::

La formula ha sempre la stessa struttura, $y=C\,e^{-A(t)}+y_p(t)$: l'integrale generale dell'equazione omogenea (quella con $b=0$) più una soluzione particolare. La stessa struttura tornerà al secondo ordine. Nel calcolo gli errori più frequenti sono due: il segno di $a$, perché la formula vale con l'equazione scritta come $y'+a\,y=b$ (se è data come $y'=y+t$, allora $a=-1$); e la costante $C$, che va aggiunta all'integrale prima di moltiplicare per $e^{-A}$, altrimenti si perde il termine $Ce^{-A}$.

:::ex $y'=y+t$ con $y(0)=0$
Nella forma giusta l'equazione è $y'-y=t$, quindi $a=-1$, $A=-t$, $e^{A}=e^{-t}$. Per parti, $\int t\,e^{-t}\,dt=-t\,e^{-t}-e^{-t}$. La formula dà $y=e^{t}\big(-t\,e^{-t}-e^{-t}+C\big)=C\,e^t-t-1$. Con $y(0)=C-1=0$ si ha $C=1$, e la soluzione è $y=e^t-t-1$, definita su tutto $\mathbb R$: è la curva blu della figura in 9.1.
:::

Un'equazione che si riconduce alle lineari è quella di **Bernoulli**, $y'+a(t)\,y=b(t)\,y^\alpha$ con $\alpha\neq0,1$: con la nuova incognita $z=y^{1-\alpha}$ diventa lineare in $z$.

## 9.4 Lineari del secondo ordine omogenee

Nel corso le equazioni del secondo ordine sono lineari a coefficienti costanti,

$$y''+a\,y'+b\,y=0,$$

con $a$ e $b$ reali (se c'è un coefficiente davanti a $y''$ si divide per esso). Prima di risolverle conviene sapere che forma ha l'insieme delle soluzioni.

:::thm Struttura delle soluzioni dell'omogenea [teoria]
Le soluzioni di $y''+a\,y'+b\,y=0$ formano uno spazio vettoriale di dimensione 2: se $y_1$ e $y_2$ sono due soluzioni linearmente indipendenti, tutte le soluzioni sono $c_1y_1+c_2y_2$ con $c_1,c_2\in\mathbb R$. Il problema di Cauchy con $y(t_0)$ e $y'(t_0)$ assegnati ha una e una sola soluzione, definita su tutto $\mathbb R$.
:::

Che la combinazione di due soluzioni sia ancora una soluzione si vede sostituendo, perché l'equazione è lineare. Che ne bastino due dipende dal fatto che una soluzione è determinata da due numeri, $y(t_0)$ e $y'(t_0)$. Resta da trovare due soluzioni indipendenti, e l'idea è cercarle esponenziali: sostituendo $y=e^{\lambda t}$ si ottiene $e^{\lambda t}(\lambda^2+a\lambda+b)=0$, quindi $e^{\lambda t}$ è soluzione esattamente quando $\lambda$ risolve l'**equazione caratteristica**

$$\lambda^2+a\lambda+b=0.$$

Ci sono tre casi, secondo il segno del discriminante. Se le radici sono reali e distinte, $\lambda_1\neq\lambda_2$, le due soluzioni sono $e^{\lambda_1t}$ e $e^{\lambda_2t}$, e l'integrale generale è $c_1e^{\lambda_1t}+c_2e^{\lambda_2t}$: per $y''-3y'+2y=0$ le radici sono 1 e 2, e $y=c_1e^t+c_2e^{2t}$. Se c'è una radice reale doppia $\lambda$, l'esponenziale dà una sola soluzione, e la seconda è $t\,e^{\lambda t}$: l'integrale generale è $(c_1+c_2t)\,e^{\lambda t}$, come per $y''+2y'+y=0$, che dà $(c_1+c_2t)e^{-t}$. Se le radici sono complesse coniugate $\alpha\pm i\beta$, prendendo parte reale e immaginaria di $e^{(\alpha+i\beta)t}$ si ottengono due soluzioni reali, e l'integrale generale è

$$y=e^{\alpha t}\big(c_1\cos\beta t+c_2\sin\beta t\big);$$

per $y''+4y=0$ le radici sono $\pm2i$ e $y=c_1\cos2t+c_2\sin2t$. Le soluzioni oscillano, e l'ampiezza cresce, decresce o resta costante secondo il segno di $\alpha$: è questo che decide domande come «tutte le soluzioni tendono a zero per $t\to+\infty$?» (vero se e solo se tutte le radici hanno parte reale negativa).

## 9.5 Non omogenee: metodo di somiglianza

L'equazione non omogenea $y''+a\,y'+b\,y=g(t)$ si risolve in due pezzi, perché le sue soluzioni hanno la stessa struttura già vista al primo ordine.

:::thm Struttura delle soluzioni della non omogenea [teoria]
Le soluzioni di $y''+a\,y'+b\,y=g(t)$ sono tutte e sole le funzioni

$$y=c_1y_1+c_2y_2+y_p,$$

dove $c_1y_1+c_2y_2$ è l'integrale generale dell'omogenea associata e $y_p$ è una qualsiasi soluzione particolare della non omogenea. Se $g=g_1+g_2$, una soluzione particolare è $y_{p,1}+y_{p,2}$, dove ciascuna risolve l'equazione con il proprio termine noto (principio di sovrapposizione).
:::

La ragione è la linearità: la differenza di due soluzioni della non omogenea risolve l'omogenea. Per lo stesso motivo una combinazione $\alpha y_O+\beta y_P$, con $y_O$ soluzione dell'omogenea e $y_P$ della non omogenea, risolve la non omogenea se e solo se $\beta=1$: è un Vero/Falso frequente.

Resta da trovare una soluzione particolare. Quando il termine noto è un polinomio, un esponenziale, un seno o un coseno, o un prodotto di questi, si cerca $y_p$ **della stessa forma**, con coefficienti da determinare: le derivate di queste funzioni sono ancora funzioni dello stesso tipo, quindi sostituendo si ottengono equazioni algebriche per i coefficienti. Se $g$ è un polinomio di grado $m$, si cerca un polinomio completo di grado $m$; se è $P_m(t)\,e^{\mu t}$, si cerca $Q_m(t)\,e^{\mu t}$ con $Q_m$ completo dello stesso grado; se è $e^{\alpha t}(P\cos\beta t+Q\sin\beta t)$, si cerca $e^{\alpha t}(R\cos\beta t+S\sin\beta t)$, con il seno **e** il coseno anche se nel termine noto ne compare uno solo.

C'è un'eccezione, la **risonanza**. Se l'esponente del termine noto ($\mu$, oppure $\alpha+i\beta$, oppure 0 per un polinomio) è radice dell'equazione caratteristica, la forma «naturale» risolve l'omogenea, e sostituendola si ottiene zero: non può dare il termine noto. In quel caso la forma va moltiplicata per $t^k$, dove $k$ è la molteplicità della radice (1 o 2).

:::thm Metodo di somiglianza [teoria]
Se il termine noto è $g(t)=e^{\mu t}\big(p(t)\cos\nu t+q(t)\sin\nu t\big)$ con $p,q$ polinomi di grado al più $m$, si cerca una soluzione particolare della forma $y_p=t^k\,e^{\mu t}\big(P(t)\cos\nu t+Q(t)\sin\nu t\big)$, con $P,Q$ polinomi completi di grado $m$ a coefficienti incogniti, dove $k$ è la molteplicità di $\mu+i\nu$ come radice dell'equazione caratteristica ($k=0$ se non è radice).
:::

Il procedimento completo: si risolve l'omogenea e si annotano le radici; si sceglie la forma di $y_p$, confrontando l'esponente del termine noto con le radici per decidere se c'è risonanza; si calcolano $y_p'$ e $y_p''$, si sostituisce e si trovano i coefficienti confrontando i termini simili; si scrive l'integrale generale; e solo alla fine si impongono le condizioni iniziali, sull'integrale generale completo.

:::ex $y''-y=e^t$
L'omogenea ha equazione caratteristica $\lambda^2-1=0$, con radici $\pm1$, e integrale generale $c_1e^t+c_2e^{-t}$. Il termine noto è $e^{1\cdot t}$, e 1 è radice semplice: c'è risonanza, e si cerca $y_p=A\,t\,e^t$. Le derivate sono $y_p'=A(1+t)e^t$ e $y_p''=A(2+t)e^t$; sostituendo, $y_p''-y_p=2A\,e^t$, che deve valere $e^t$, quindi $A=\frac12$. L'integrale generale è $y=c_1e^t+c_2e^{-t}+\frac12\,t\,e^t$.
:::

I due errori classici sono cercare $y_p=Ae^t$ in risonanza (sostituendo si ottiene $0=e^t$, che è impossibile e segnala proprio il problema) e imporre le condizioni iniziali sulla sola parte omogenea, dimenticando $y_p$.

:::exam
Quasi due quesiti per prova. I più frequenti: la forma della soluzione particolare con il metodo di somiglianza, con attenzione alla risonanza (il tipo più chiesto del capitolo, in 12 appelli su 19), l'integrale generale di un'equazione del secondo ordine, il problema di Cauchy per una lineare del primo ordine o una separabile, con l'intervallo su cui vive la soluzione, il valore di un parametro per cui le soluzioni sono limitate o tendono a zero, e lo studio qualitativo di un'equazione autonoma: soluzioni costanti, monotonia, limiti, esplosione in tempo finito. Negli appelli del 2023 e del 2024 compare anche una domanda del tipo «esiste una soluzione di $y''-2y'+y=0$ con $y'=y+e^t$?»: si scrive l'integrale generale e si controlla se le costanti si possono scegliere.
:::
