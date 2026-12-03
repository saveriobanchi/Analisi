---
n: 9
title: Equazioni differenziali
short: Equazioni differenziali
map: Equazioni differenziali
lead: Che cos'è un problema di Cauchy e quando ha una sola soluzione; come si risolvono le equazioni a variabili separabili, le lineari del primo ordine e le lineari del secondo ordine a coefficienti costanti.
weight: 1.8
family: ode
---

## 9.1 Problema di Cauchy, esistenza e unicità

Un'equazione differenziale lega una funzione incognita $y(t)$ alle sue derivate. L'**ordine** è quello della derivata più alta. Del primo ordine in forma normale si scrive

$$y'=f(t,y).$$

Una **soluzione** è una funzione $y$ derivabile su un intervallo $I$ che soddisfa $y'(t)=f(t,y(t))$ per ogni $t\in I$. L'insieme di tutte le soluzioni, scritto con le sue costanti, si chiama **integrale generale**.

Geometricamente l'equazione assegna una pendenza $f(t,y)$ a ogni punto del piano: una soluzione è una curva che in ogni suo punto ha esattamente quella pendenza.

:::fig pendenze
Campo delle pendenze di $y'=y+t$: ogni trattino ha la pendenza $y+t$ del suo punto e le soluzioni seguono i trattini. Quella blu, $y=e^t-t-1$, è l'unica che passa per l'origine.
:::

:::def Problema di Cauchy
Trovare una soluzione dell'equazione che passi per un punto dato:

$$\begin{cases}y'=f(t,y)\\ y(t_0)=y_0.\end{cases}$$

Per un'equazione del secondo ordine si assegnano due condizioni: $y(t_0)=y_0$ e $y'(t_0)=y_1$.
:::

:::thm Esistenza e unicità locale [teoria]
Sia $f$ continua su un aperto $A\subseteq\mathbb R^2$ e localmente lipschitziana in $y$ (basta che $\frac{\partial f}{\partial y}$ sia continua su $A$), e sia $(t_0,y_0)\in A$. Allora esiste $\delta>0$ tale che il problema di Cauchy ha una e una sola soluzione definita in $[t_0-\delta,\ t_0+\delta]$.
:::

Conseguenza: due soluzioni diverse non possono incrociarsi, perché nel punto di incontro il problema di Cauchy avrebbe due soluzioni.

:::thm Esistenza e unicità globale
Se $f$ è continua sulla striscia $[a,b]\times\mathbb R$ e lipschitziana in $y$ uniformemente in $t$ (per esempio $\left|\frac{\partial f}{\partial y}\right|\le L$), la soluzione del problema di Cauchy esiste ed è unica su **tutto** $[a,b]$. In particolare le equazioni lineari $y'=a(t)y+b(t)$ con $a,b$ continue su un intervallo $I$ hanno soluzioni definite su tutto $I$.
:::

Le ipotesi servono davvero. Due controesempi da sapere:

| Equazione | Ipotesi che manca | Che cosa succede |
|---|---|---|
| $y'=\sqrt{\lvert y\rvert}$, $y(0)=0$ | $\sqrt{\lvert y\rvert}$ non è lipschitziana vicino a $y=0$ | due soluzioni: $y\equiv0$ e $y=\frac{t^2}{4}$ per $t\ge0$ (0 per $t<0$) |
| $y'=y^2$, $y(0)=1$ | $y^2$ non è lipschitziana su tutto $\mathbb R$ | la soluzione $y=\frac{1}{1-t}$ esiste solo per $t<1$: esplode in tempo finito |

## 9.2 Equazioni a variabili separabili

:::method Risolvere $y'=a(t)\,b(y)$ [teoria]
1. **Soluzioni costanti.** Ogni $\bar y$ con $b(\bar y)=0$ dà la soluzione $y\equiv\bar y$. Trovale per prime: separando le variabili si perdono.
2. **Separa.** Dove $b(y)\ne0$: $\dfrac{y'}{b(y)}=a(t)$, quindi $\displaystyle\int\frac{dy}{b(y)}=\int a(t)\,dt+C$.
3. **Ricava $y$**, se possibile, in funzione di $t$ e di $C$.
4. **Condizione iniziale.** Imponi $y(t_0)=y_0$ per trovare $C$; se $y_0$ è uno zero di $b$, la soluzione è la costante.
5. **Intervallo.** La soluzione vale sul più grande intervallo che contiene $t_0$ su cui la formula ha senso.
:::

Se $b\in C^1$ vale l'unicità: le soluzioni non costanti non toccano mai quelle costanti, quindi hanno segno fisso rispetto a esse.

:::ex $y'=2t\,y^2$, $\ y(0)=1$
+ Costanti: $y^2=0$ dà $y\equiv0$, che però non soddisfa $y(0)=1$.
+ Separa: $\displaystyle\int\frac{dy}{y^2}=\int2t\,dt$, cioè $-\dfrac1y=t^2+C$.
+ Ricava: $y=-\dfrac{1}{t^2+C}$. Con $y(0)=1$: $-\frac1C=1$, quindi $C=-1$.
+ Intervallo: $y=\frac{1}{1-t^2}$ non è definita in $t=\pm1$; l'intervallo che contiene $0$ è $(-1,1)$.
= $y(t)=\dfrac{1}{1-t^2}$ per $t\in(-1,1)$.
:::

## 9.3 Lineari del primo ordine

:::thm Formula risolutiva [teoria]
Sia $y'+a(t)\,y=b(t)$ con $a,b$ continue su un intervallo $I$, e sia $A(t)$ una primitiva di $a(t)$. L'integrale generale è

$$y(t)=e^{-A(t)}\left(\int b(t)\,e^{A(t)}\,dt+C\right),\qquad C\in\mathbb R,$$

e ogni soluzione è definita su tutto $I$.
:::

Da dove viene: si moltiplica l'equazione per $e^{A(t)}$. Il membro di sinistra diventa $y'e^{A}+a\,y\,e^{A}=\big(y\,e^{A}\big)'$, quindi $\big(y\,e^{A}\big)'=b\,e^{A}$; si integra e si divide per $e^{A}$.

La struttura è sempre la stessa: $y=C\,e^{-A(t)}+y_p(t)$, cioè **integrale generale dell'omogenea** ($b=0$) **più una soluzione particolare**.

:::method Risolvere una lineare del primo ordine
1. Porta l'equazione nella forma $y'+a(t)\,y=b(t)$: attenzione al segno di $a$.
2. Calcola una primitiva $A(t)$ di $a(t)$ (senza costante).
3. Calcola $\int b\,e^{A}\,dt$ e aggiungi $+C$ **prima** di moltiplicare per $e^{-A}$.
4. Imponi la condizione iniziale per trovare $C$.
:::

:::ex $y'=y+t$, $\ y(0)=0$
+ Forma giusta: $y'-y=t$, quindi $a=-1$, $A=-t$, $e^{A}=e^{-t}$.
+ Integrale (per parti): $\int t\,e^{-t}\,dt=-t\,e^{-t}-e^{-t}$.
+ Formula: $y=e^{t}\big(-t\,e^{-t}-e^{-t}+C\big)=C\,e^t-t-1$.
+ Condizione: $y(0)=C-1=0$, quindi $C=1$.
= $y(t)=e^t-t-1$, definita su tutto $\mathbb R$. È la curva blu della figura in 9.1.
:::

:::note Equazione di Bernoulli
$y'+a(t)\,y=b(t)\,y^\alpha$ con $\alpha\ne0,1$ diventa lineare nella nuova incognita $z=y^{1-\alpha}$.
:::

## 9.4 Lineari del secondo ordine omogenee

Si studia $y''+a\,y'+b\,y=0$ con $a,b$ costanti reali (se c'è un coefficiente davanti a $y''$, si divide per esso).

:::thm Struttura dell'insieme delle soluzioni [teoria]
Le soluzioni dell'equazione omogenea formano uno **spazio vettoriale di dimensione 2**: se $y_1$ e $y_2$ sono due soluzioni linearmente indipendenti, tutte le soluzioni sono $c_1y_1+c_2y_2$. Il problema di Cauchy con $y(t_0)$ e $y'(t_0)$ assegnati ha una e una sola soluzione, definita su tutto $\mathbb R$.
:::

Per trovare $y_1$ e $y_2$ si prova $y=e^{\lambda t}$: sostituendo si ottiene $e^{\lambda t}(\lambda^2+a\lambda+b)=0$, quindi $\lambda$ deve risolvere l'**equazione caratteristica**

$$\lambda^2+a\lambda+b=0.$$

| Radici dell'equazione caratteristica | Integrale generale | Esempio |
|---|---|---|
| reali distinte $\lambda_1\ne\lambda_2$ | $c_1e^{\lambda_1t}+c_2e^{\lambda_2t}$ | $y''-3y'+2y=0$: $\lambda=1,2$, $\ y=c_1e^t+c_2e^{2t}$ |
| reale doppia $\lambda$ | $(c_1+c_2t)\,e^{\lambda t}$ | $y''+2y'+y=0$: $\lambda=-1$, $\ y=(c_1+c_2t)e^{-t}$ |
| complesse $\alpha\pm i\beta$ | $e^{\alpha t}\big(c_1\cos\beta t+c_2\sin\beta t\big)$ | $y''+4y=0$: $\lambda=\pm2i$, $\ y=c_1\cos2t+c_2\sin2t$ |

Nel caso della radice doppia la seconda soluzione $t\,e^{\lambda t}$ serve perché $e^{\lambda t}$ da sola dà uno spazio di dimensione 1.

## 9.5 Non omogenee: metodo di somiglianza

:::thm Struttura delle soluzioni della non omogenea [teoria]
Le soluzioni di $y''+a\,y'+b\,y=g(t)$ sono tutte e sole

$$y=\underbrace{c_1y_1+c_2y_2}_{\text{integrale generale dell'omogenea}}+\underbrace{y_p}_{\text{una soluzione particolare}}.$$

Infatti la differenza di due soluzioni della non omogenea risolve l'omogenea. Se $g=g_1+g_2$, una soluzione particolare è $y_{p,1}+y_{p,2}$ (**sovrapposizione**).
:::

Quando $g$ è un polinomio, un esponenziale, un seno o un coseno (o un loro prodotto), si cerca $y_p$ **della stessa forma**, con coefficienti incogniti.

| Termine noto $g(t)$ | Si cerca $y_p$ della forma | Risonanza |
|---|---|---|
| polinomio di grado $m$ | polinomio completo di grado $m$ | moltiplica per $t^k$ se $0$ è radice di molteplicità $k$ |
| $P_m(t)\,e^{\mu t}$ | $Q_m(t)\,e^{\mu t}$ | moltiplica per $t^k$ se $\mu$ è radice di molteplicità $k$ |
| $e^{\alpha t}\big(P\cos\beta t+Q\sin\beta t\big)$ | $e^{\alpha t}\big(R\cos\beta t+S\sin\beta t\big)$, con seno **e** coseno | moltiplica per $t$ se $\alpha+i\beta$ è radice |

:::method Risolvere una non omogenea
1. Risolvi l'omogenea associata (sezione 9.4) e annota le radici.
2. Scegli la forma di $y_p$ dalla tabella. Confronta l'esponente del termine noto con le radici: se coincide, c'è **risonanza** e si moltiplica per $t$ (o $t^2$ se la radice è doppia).
3. Calcola $y_p'$ e $y_p''$, sostituisci nell'equazione e trova i coefficienti confrontando i termini simili.
4. Scrivi l'integrale generale $y=c_1y_1+c_2y_2+y_p$.
5. Solo ora imponi le condizioni iniziali, sull'integrale generale completo.
:::

:::ex $y''-y=e^t$
+ Omogenea: $\lambda^2-1=0$, $\lambda=\pm1$, quindi $c_1e^t+c_2e^{-t}$.
+ Forma: il termine noto è $e^{1\cdot t}$ e $1$ è radice semplice: risonanza, si cerca $y_p=A\,t\,e^t$.
+ Derivate: $y_p'=A(1+t)e^t$, $\ y_p''=A(2+t)e^t$.
+ Sostituzione: $y_p''-y_p=A(2+t)e^t-At\,e^t=2A\,e^t=e^t$, quindi $A=\frac12$.
= $y=c_1e^t+c_2e^{-t}+\tfrac12\,t\,e^t$.
:::

:::warn
Due errori classici: cercare $y_p=Ae^t$ in risonanza (sostituendo si ottiene $0=e^t$, impossibile); imporre le condizioni iniziali sulla sola parte omogenea, dimenticando $y_p$.
:::
