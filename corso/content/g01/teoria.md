titolo: Integrali doppi in coordinate polari
sezioni: 5.3
minuti: 20
dopo: Sai riconoscere quando usare le polari, scrivere il dominio in $\rho$ e $\theta$ e chiudere i conti senza dimenticare il fattore $\rho$.
parte: Domanda 11 del 16 dicembre: hai scelto $e^2-1$, la risposta giusta era $2-2\sqrt2$.

## Quando servono le polari
Una regola sola: **cerchi e raggi**. Conviene passare alle polari quando succede una di queste due cose.
- Il dominio è un disco, una corona, un settore o un semipiano tagliato da rette che passano per l'origine.
- L'integranda contiene $x^2+y^2$, anche con un esponente frazionario come $(x^2+y^2)^{3/2}$.

In cartesiane questi domini hanno estremi con radici e arcoseni, difficili da integrare. In polari un settore di corona diventa un rettangolo.
:::figura polari
Il dominio della domanda 11 (a sinistra, non in scala) e la sua immagine nel piano $(\rho,\theta)$ (a destra): un rettangolo.
:::
:::perche
Un rettangolo ha estremi costanti. L'integrale doppio diventa il prodotto di due integrali semplici: uno in $\rho$ e uno in $\theta$.
:::

## La formula e il perché del $\rho$
Si passa da $(x,y)$ a $(\rho,\theta)$ con
$$x=\rho\cos\theta,\qquad y=\rho\sin\theta,\qquad \rho\ge0.$$
La formula da sapere a memoria è
$$\iint_D f(x,y)\,dx\,dy=\iint_{D'}f(\rho\cos\theta,\ \rho\sin\theta)\;\rho\;d\rho\,d\theta.$$
:::perche
Un rettangolino $d\rho\times d\theta$ diventa un pezzetto di corona. Il lato radiale è lungo $d\rho$. Il lato ad arco, a distanza $\rho$ dall'origine, è lungo $\rho\,d\theta$. L'area è quindi $\rho\,d\rho\,d\theta$: lontano dall'origine lo stesso angolo copre più area, e il fattore $\rho$ lo conta.
:::
Il fattore è lo Jacobiano della trasformazione:
$$\det\begin{pmatrix}\cos\theta&-\rho\sin\theta\\ \sin\theta&\rho\cos\theta\end{pmatrix}=\rho\cos^2\theta+\rho\sin^2\theta=\rho.$$
:::ricorda
Dopo aver sostituito $x$ e $y$, **moltiplica sempre per $\rho$**. È la dimenticanza più frequente.
:::

## Il dominio in $\rho$ e $\theta$
Qui si decide tutto. Si traduce ogni condizione del dominio.
| Il dominio dice | In polari |
| $x^2+y^2\le R^2$ | $0\le\rho\le R$ |
| $r^2\le x^2+y^2\le R^2$ | $r\le\rho\le R$ |
| $x\ge0$ | $-\frac\pi2\le\theta\le\frac\pi2$ |
| $y\ge0$ | $0\le\theta\le\pi$ |
| $x\ge0,\ y\ge0$ | $0\le\theta\le\frac\pi2$ |
| $y\ge x$ | $\frac\pi4\le\theta\le\frac{5\pi}4$ |
| $y\ge\lvert x\rvert$ | $\frac\pi4\le\theta\le\frac{3\pi}4$ |

Le condizioni su $x^2+y^2$ fissano $\rho$. Le condizioni su rette per l'origine fissano $\theta$. Se le condizioni sull'angolo sono due, si **intersecano** gli intervalli. Esempio: $0\le x\le y$.
+ $x\ge0$ vuol dire $\theta\in[-\frac\pi2,\frac\pi2]$, il semipiano di destra.
+ $y\ge x$ vuol dire $\theta\in[\frac\pi4,\frac{5\pi}4]$, la parte sopra la bisettrice.
= L'intersezione è $\theta\in[\frac\pi4,\frac\pi2]$.
:::controllo
Prendi un punto del dominio, per esempio $(1,2)$, che soddisfa $0\le x\le y$. Il suo angolo è $\arctan2\approx63^\circ$, che sta fra $45^\circ$ e $90^\circ$. Se il punto di prova esce dall'intervallo, c'è un errore.
:::

## Un esempio completo: la domanda 11
Il quesito del 16 dicembre. Calcolare $I=\displaystyle\iint_D\frac{x-y}{(x^2+y^2)^{3/2}}\,dx\,dy$, con $D=\{1\le x^2+y^2\le e^4,\ 0\le x\le y\}$. Le opzioni erano $1-\sqrt2$, $e^2-1$, $2-2\sqrt2$ e «Nessuna delle precedenti».
+ **Riconosci.** C'è una potenza di $x^2+y^2$ nell'integranda e il dominio è una corona tagliata da rette per l'origine: polari.
+ **Dominio.** $1\le x^2+y^2\le e^4$ dà $1\le\rho\le e^2$. Poi $0\le x\le y$ dà $\frac\pi4\le\theta\le\frac\pi2$, come nel passo precedente.
+ **Integranda.** $\dfrac{x-y}{(x^2+y^2)^{3/2}}=\dfrac{\rho(\cos\theta-\sin\theta)}{\rho^3}=\dfrac{\cos\theta-\sin\theta}{\rho^2}$. Qui $(\rho^2)^{3/2}=\rho^3$, perché $\rho\ge0$.
+ **Il fattore $\rho$.** $\dfrac{\cos\theta-\sin\theta}{\rho^2}\cdot\rho=\dfrac{\cos\theta-\sin\theta}{\rho}$.
+ **Due integrali separati.** $I=\displaystyle\int_1^{e^2}\frac{d\rho}{\rho}\cdot\int_{\pi/4}^{\pi/2}(\cos\theta-\sin\theta)\,d\theta$.
+ **Parte radiale.** $\big[\ln\rho\big]_1^{e^2}=\ln e^2-\ln1=2$.
+ **Parte angolare.** $\big[\sin\theta+\cos\theta\big]_{\pi/4}^{\pi/2}=(1+0)-\big(\tfrac{\sqrt2}2+\tfrac{\sqrt2}2\big)=1-\sqrt2$.
= $I=2\,(1-\sqrt2)=2-2\sqrt2$: opzione 3.
:::attenzione
Senza il fattore $\rho$ l'integrale radiale sarebbe $\int_1^{e^2}\rho^{-2}\,d\rho=1-e^{-2}$, un risultato che non è fra le opzioni. Con il $\rho$ diventa $\int\rho^{-1}\,d\rho=\ln\rho$. Controlla sempre la potenza di $\rho$ prima di integrare.
:::

## Il disco che non è centrato nell'origine
Il disco $x^2+y^2\le2x$ ha centro $(1,0)$ e raggio $1$: completando il quadrato, $(x-1)^2+y^2\le1$. Passa per l'origine. In polari la condizione diventa $\rho^2\le2\rho\cos\theta$, cioè $0\le\rho\le2\cos\theta$, con $\theta\in[-\frac\pi2,\frac\pi2]$ (dove $\cos\theta\ge0$). Gli estremi di $\rho$ dipendono da $\theta$: va bene, si integra prima in $\rho$.

Esempio: $\displaystyle\iint_{x^2+y^2\le2x}(x^2+y^2)\,dx\,dy$.
+ Dominio: $-\frac\pi2\le\theta\le\frac\pi2$ e $0\le\rho\le2\cos\theta$.
+ Integranda per $\rho$: $\rho^2\cdot\rho=\rho^3$.
+ Integrale interno: $\displaystyle\int_0^{2\cos\theta}\rho^3\,d\rho=\frac{(2\cos\theta)^4}{4}=4\cos^4\theta$.
+ Integrale esterno: $\displaystyle4\int_{-\pi/2}^{\pi/2}\cos^4\theta\,d\theta=4\cdot\frac{3\pi}{8}$, perché $\cos^4\theta=\dfrac{3+4\cos2\theta+\cos4\theta}{8}$ e i due coseni si annullano su un intervallo lungo $\pi$.
= Il risultato è $\dfrac{3\pi}{2}$.
:::perche
Si può anche spostare il centro: con $x=1+\rho\cos\theta$, $y=\rho\sin\theta$ gli estremi tornano costanti ($0\le\rho\le1$), ma l'integranda si complica. Conviene quando la funzione dipende da $(x-1)^2+y^2$.
:::

## Se il dominio è un'ellisse
Per $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}\le1$ si usano le **polari ellittiche**:
$$x=a\rho\cos\theta,\qquad y=b\rho\sin\theta,\qquad dx\,dy=ab\,\rho\,d\rho\,d\theta,$$
con $0\le\rho\le1$ e $0\le\theta\le2\pi$. Lo Jacobiano è $ab\rho$, e l'area dell'ellisse viene in una riga: $\displaystyle\int_0^{2\pi}\!\!\int_0^1ab\,\rho\,d\rho\,d\theta=\pi ab$. Una mezza ellisse è comparsa in un appello del 2024. Il fattore da ricordare è $ab\rho$, non solo $\rho$.

## Come si presenta all'esame
Nei fogli reali le polari escono come multipla del capitolo 5: un settore di corona, un semipiano tagliato da una retta, una funzione di $x^2+y^2$. Sono 17 delle 231 multiple dei fogli. Ecco una dell'appello del 15 luglio 2026: prova a svolgerla a mente, poi apri lo svolgimento.
:::quesito p260715x07
:::

## Le quattro trappole
1. **Dimenticare il $\rho$.** Dopo aver sostituito, moltiplica per $\rho$.
2. **L'angolo di un semipiano.** $y\ge x$ è $[\frac\pi4,\frac{5\pi}4]$, non $[0,\frac\pi4]$. Controlla con un punto del dominio.
3. **La potenza.** $(x^2+y^2)^{3/2}=\rho^3$. Non $\rho^{3/2}$, non $\rho^2$.
4. **Il logaritmo.** $\int_a^b\frac{d\rho}{\rho}=\ln\frac ba$. Con $a=1$ e $b=e^2$ vale $2$: se esce un altro numero, guarda gli estremi.

## Prova tu
Due esercizi brevi, senza punteggio. Scrivi il dominio in $\rho$ e $\theta$ prima di aprire la risposta.
:::prova
**Prima prova.** $D=\{1\le x^2+y^2\le9,\ x\ge0,\ y\ge0\}$. Calcola $\displaystyle\iint_D\frac{1}{x^2+y^2}\,dx\,dy$.
:::
:::risposta
Dominio: $1\le\rho\le3$ e $0\le\theta\le\frac\pi2$. L'integranda per $\rho$ è $\frac1{\rho^2}\cdot\rho=\frac1\rho$, quindi $I=\displaystyle\int_1^3\frac{d\rho}{\rho}\cdot\int_0^{\pi/2}d\theta=\ln3\cdot\frac\pi2$.

Risultato: $\dfrac\pi2\ln3$.
:::
:::prova
**Seconda prova.** $D=\{x^2+y^2\le1,\ y\ge|x|\}$. Calcola $\displaystyle\iint_Dy\,dx\,dy$. Prima chiediti: in quali $\theta$ vive $D$?
:::
:::risposta
$y\ge|x|$ è il settore sopra le due bisettrici: $\frac\pi4\le\theta\le\frac{3\pi}4$, con $0\le\rho\le1$. L'integranda per $\rho$ è $\rho\sin\theta\cdot\rho=\rho^2\sin\theta$, quindi $I=\displaystyle\int_0^1\rho^2\,d\rho\cdot\int_{\pi/4}^{3\pi/4}\sin\theta\,d\theta=\frac13\cdot\sqrt2$.

Risultato: $\dfrac{\sqrt2}{3}$.
:::

## In cinque righe
1. Cerchi, raggi o $x^2+y^2$: **polari**.
2. $x=\rho\cos\theta$, $y=\rho\sin\theta$, $dx\,dy=\rho\,d\rho\,d\theta$. **Il $\rho$ si moltiplica sempre.**
3. $x^2+y^2$ fissa $\rho$. Le rette per l'origine fissano $\theta$. Più condizioni sull'angolo si intersecano.
4. Se l'integranda si separa, l'integrale è un prodotto di due integrali semplici. Il $\ln$ viene da $\int d\rho/\rho$.
5. Il disco $x^2+y^2\le2x$ ha $0\le\rho\le2\cos\theta$. L'ellisse ha lo Jacobiano $ab\rho$.
