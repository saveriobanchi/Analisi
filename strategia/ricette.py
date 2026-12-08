"""Testi delle ricette: come riconoscere il quesito, i passi, la trappola, cosa fare se sei bloccato.

Le formule sono in Unicode dentro <span class="m">; il testo è HTML scritto a mano (nessun dato esterno).
"""
import re


def m(s):
    s = re.sub(r"\^\{([^}]*)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\^(\w)", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^}]*)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_(\w)", r"<sub>\1</sub>", s)
    return f'<span class="m">{s}</span>'


TEXT = {
    "potenze": {
        "seg": f"Una somma con {m('(x − x₀)ⁿ')}, o con un'espressione in {m('x')} elevata alla {m('n')}, e la domanda «per quali {m('x')} converge».",
        "passi": [
            f"Trova il centro e la variabile: se alla {m('n')} c'è un'espressione {m('u(x)')} diversa da {m('x − x₀')}, poni {m('t = u(x)')}.",
            f"Raggio con rapporto o radice sui coefficienti: {m('R = lim |aₙ / aₙ₊₁|')}. Con somme di potenze conta la base più grande; ricorda {m('(1 + 1/n)ⁿ → e')}.",
            "Sostituisci i due estremi: escono due serie numeriche. Di solito da una parte c'è un'armonica, dall'altra Leibniz.",
            f"Torna a {m('x')} risolvendo le disuguaglianze, e controlla quali estremi in {m('t')} vengono davvero raggiunti.",
        ],
        "trap": f"Decidere gli estremi a occhio, oppure fermarsi all'insieme in {m('t')} senza tornare a {m('x')}.",
        "sblocco": "Le opzioni di solito differiscono solo negli estremi: calcola R, studia un estremo solo, ed elimini metà delle opzioni.",
    },
    "potenziale": {
        "seg": f"Un campo {m('F')} e una curva, spesso scomoda da parametrizzare, oppure la richiesta di un potenziale o dei parametri che rendono {m('F')} conservativo.",
        "passi": [
            f"Controlla le derivate incrociate: {m('∂F₁/∂y = ∂F₂/∂x')}, e nello spazio le altre due coppie. Se una fallisce, il campo non è conservativo.",
            f"Ricostruisci {m('U')}: integra {m('F₁')} in {m('x')}, poi deriva in {m('y')} e confronta con {m('F₂')} per trovare il pezzo che manca.",
            f"Il lavoro è {m('U(fine) − U(inizio)')}: della curva servono solo gli estremi. Su una curva chiusa è zero.",
            f"Fissa la costante solo se il testo dà un valore di {m('U')} in un punto.",
        ],
        "trap": "Parametrizzare una curva complicata quando bastano gli estremi, oppure usare il potenziale su un campo che non è conservativo.",
        "sblocco": f"Deriva le opzioni: il potenziale giusto ha gradiente uguale a {m('F')}. Per un lavoro, valuta {m('U')} solo nei due estremi.",
    },
    "somiglianza": {
        "seg": f"{m('y″ + a y′ + b y = g(t)')}, con la domanda sulla forma della soluzione particolare, sull'integrale generale o su un problema di Cauchy.",
        "passi": [
            f"Equazione caratteristica {m('λ² + aλ + b = 0')}: radici reali distinte, doppia o complesse danno l'integrale dell'omogenea.",
            f"Leggi il termine noto: polinomio, {m('e^{αt}')}, {m('cos βt')} o {m('sin βt')}, o un prodotto. La soluzione di prova ha la stessa forma con coefficienti incogniti; con un seno o un coseno servono entrambi.",
            f"Risonanza: se {m('α')} (o {m('α ± iβ')}) è radice, moltiplica la prova per {m('t')}, per {m('t²')} se è radice doppia.",
            "Sostituisci e trova i coefficienti; le condizioni iniziali vanno imposte sulla somma omogenea più particolare.",
        ],
        "trap": "Dimenticare la risonanza, o imporre le condizioni iniziali sull'omogenea prima di aggiungere la particolare.",
        "sblocco": "Sostituisci l'opzione nell'equazione: due derivate, e vedi subito quale funziona.",
    },
    "hessiana": {
        "seg": f"Una {m('f(x, y)')} polinomiale o con esponenziali e logaritmi: trovare i punti critici e dire se sono massimi, minimi o selle.",
        "passi": [
            f"Risolvi {m('∇f = 0')}: fattorizza le equazioni e studia un fattore nullo alla volta, incrociando i casi.",
            f"Hessiana nel punto: {m('det > 0')} e {m('fₓₓ > 0')} minimo, {m('det > 0')} e {m('fₓₓ < 0')} massimo, {m('det < 0')} sella.",
            f"Con {m('det = 0')} il test tace: studia il segno di {m('f − f(P)')} vicino al punto, lungo rette e curve.",
            f"Per {m('e^{g}')} o {m('ln g')} i punti critici e la loro natura sono quelli di {m('g')}: la funzione esterna è crescente.",
        ],
        "trap": "Perdere soluzioni del sistema dividendo per un'espressione che può annullarsi.",
        "sblocco": "Conta i punti critici prima di classificarli: molte opzioni cadono già sul numero.",
    },
    "irrot": {
        "seg": f"Un campo con parametri da scegliere perché sia conservativo, o un Vero/Falso «{m('F')} irrotazionale su {m('D')} è conservativo».",
        "passi": [
            f"Scrivi le condizioni sulle derivate incrociate: sono identità in {m('x, y')}. Uguaglia i coefficienti e trovi i parametri.",
            "Guarda il dominio: nel piano senza buchi, o nello spazio senza tunnel, irrotazionale basta.",
            "Con un buco nel piano o un tunnel nello spazio serve la circuitazione attorno al buco: il campo vortice è il controesempio.",
            f"Nello spazio affetta con {m('z = costante')}: se tutti gli strati sono corone c'è un tunnel; se da qualche parte sono dischi pieni è una cavità.",
        ],
        "trap": "Concludere «conservativo» da rotore nullo su un dominio con un buco.",
        "sblocco": "Per i parametri valuta le derivate incrociate in due o tre punti comodi: ottieni equazioni numeriche semplici.",
    },
    "normali": {
        "seg": "Un dominio dato da disuguaglianze o da vertici: è normale rispetto a un asse? Scambiare l'ordine, calcolare un integrale.",
        "passi": [
            "Disegna il dominio: interseca le curve di bordo e segna i punti d'incontro.",
            f"Normale rispetto all'asse {m('x')}: ogni retta verticale lo taglia in un solo segmento, {m('g₁(x) ≤ y ≤ g₂(x)')}.",
            "Scegli l'ordine in cui ogni bordo resta una sola formula; se serve, spezza il dominio.",
            "Integra dall'interno all'esterno: gli estremi interni dipendono dalla variabile esterna.",
        ],
        "trap": "Scrivere gli estremi senza disegno: una curva fa da bordo solo per metà del dominio.",
        "sblocco": "Per «è normale?» cerca una retta verticale, o orizzontale, che tagli il dominio in due pezzi.",
    },
    "polari": {
        "seg": f"Dischi, corone, settori, semipiani, o {m('x² + y²')} dentro l'integranda.",
        "passi": [
            f"{m('x = ρ cos θ')}, {m('y = ρ sin θ')}, e lo Jacobiano {m('ρ')}.",
            f"Traduci ogni disuguaglianza: le circonferenze danno gli estremi in {m('ρ')}, le rette per l'origine quelli in {m('θ')} (la bisettrice {m('y = x')} è {m('θ = π/4')}).",
            f"Se l'integranda è {m('f(ρ)·g(θ)')} e gli estremi sono costanti, l'integrale è il prodotto di due integrali semplici.",
            f"Domini tra iperboli o curve non circolari: prova il cambio {m('u = xy')}, con il suo Jacobiano.",
        ],
        "trap": f"Dimenticare {m('ρ')}, o sbagliare l'intervallo di {m('θ')} per un settore nel secondo o quarto quadrante.",
        "sblocco": "Stima: valore massimo dell'integranda per l'area del dominio è un tetto. Scarta le opzioni sopra.",
    },
    "implicazioni": {
        "seg": "Vero/Falso del tipo «se f è … allora …», o una funzione con un modulo o una radice.",
        "passi": [
            f"La mappa: {m('C¹ ⇒')} differenziabile {m('⇒')} continua e con tutte le derivate direzionali. Nessuna freccia al contrario.",
            f"Derivabile, cioè con le derivate parziali, non implica continua: {m('xy / (x² + y²)')} con {m('f(0, 0) = 0')}.",
            f"{m('|g|·h')} è differenziabile dove {m('g = 0')} se anche {m('h = 0')} lì; altrimenti di solito no.",
            f"Radiale {m('f = φ(√(x² + y²))')}: è differenziabile nell'origine se {m('φ′(0) = 0')}.",
        ],
        "trap": f"Invertire una freccia: «differenziabile {m('⇒ C¹')}» è falso.",
        "sblocco": "Per un Falso basta un controesempio: prendilo dal kit più in basso.",
    },
    "tratti": {
        "seg": f"{m('f = g(x, y)')} fuori dall'origine e un valore in {m('(0, 0)')}: continua? derivabile? differenziabile? quanto vale il gradiente?",
        "passi": [
            "Continuità: limite di g con i gradi, o in polari con una stima; deve valere proprio il valore dato.",
            f"Derivate parziali con la definizione: {m('[f(h, 0) − f(0, 0)] / h')}, e lo stesso in {m('y')}.",
            f"Differenziabilità: {m('[f(h, k) − f(0) − ∇f·(h, k)] / √(h² + k²) → 0')}. Grado sopra 1 sì; grado 1 di solito no.",
            "Con un parametro: imponi una condizione alla volta e incrocia.",
        ],
        "trap": f"Derivare la formula di {m('g')} e poi valutare in {m('(0, 0)')}, dove {m('g')} non è definita.",
        "sblocco": "Leggi il grado di omogeneità: minore o uguale a 0 di solito non continua; tra 0 e 1 continua non differenziabile; sopra 1 differenziabile.",
    },
    "direzionali": {
        "seg": "Un punto e una direzione o un versore, oppure il piano tangente a un grafico.",
        "passi": [
            f"Se {m('f')} è {m('C¹')} vicino al punto: {m('∂f/∂v = ∇f · v')}, con {m('v')} di norma 1.",
            f"Normalizza la direzione: {m('(3, 4)')} diventa {m('(3/5, 4/5)')}.",
            f"Piano tangente: {m('z = f(P) + fₓ(P)(x − x₀) + f_y(P)(y − y₀)')}.",
            f"La pendenza massima vale {m('‖∇f‖')} nella direzione di {m('∇f')}; è nulla nelle direzioni ortogonali.",
        ],
        "trap": "Usare il vettore senza normalizzarlo, o la formula del gradiente su una funzione non differenziabile.",
        "sblocco": "Con opzioni che sono versori: gradiente una volta, poi prodotto scalare con ciascuna. Scarta subito i vettori di norma diversa da 1.",
    },
    "curve": {
        "seg": f"Una curva {m('γ(t)')} data o da costruire (segmento, arco, cicloide, spirale), con {m('∫ f ds')}, una lunghezza o il baricentro di un filo.",
        "passi": [
            f"Parametrizza: segmento {m('P + t(Q − P)')}, circonferenza {m('(R cos t, R sin t)')}, grafico {m('(x, g(x))')}.",
            f"Calcola {m('‖γ′(t)‖')} e semplificalo prima di integrare: spesso è costante o un quadrato perfetto sotto radice.",
            f"{m('∫ f ds = ∫ f(γ(t)) ‖γ′(t)‖ dt')}. La lunghezza è il caso {m('f = 1')}; il baricentro è {m('∫ x ds')} diviso la lunghezza.",
            "Un filo simmetrico rispetto all'asse y ha la coordinata x del baricentro nulla.",
        ],
        "trap": f"Dimenticare {m('‖γ′(t)‖')}. Per la prima specie il verso di percorrenza non conta.",
        "sblocco": "Il baricentro sta sull'asse di simmetria e dentro la regione che il filo avvolge: elimina le opzioni fuori.",
    },
    "primo": {
        "seg": f"{m('y′ = f(t, y)')} con un dato iniziale: risolvere, dire dove vive la soluzione, o dire qualcosa senza risolvere.",
        "passi": [
            f"Riconosci il tipo: separabile {m('y′ = a(t) b(y)')}, lineare {m('y′ + a(t) y = b(t)')}.",
            f"Separabile: prima le soluzioni costanti, dove {m('b(y) = 0')}; poi {m('∫ dy / b(y) = ∫ a(t) dt')} e la costante dal dato.",
            f"Lineare: {m('y = e^{−A}(∫ b e^{A} dt + C)')}. Vive su tutto l'intervallo che contiene {m('t₀')} dove {m('a')} e {m('b')} sono continue.",
            f"Senza risolvere: le soluzioni costanti non si attraversano, e il segno di {m('f')} dice dove la soluzione cresce.",
        ],
        "trap": f"Perdere le soluzioni costanti dividendo per {m('b(y)')}, o indicare un intervallo che non contiene {m('t₀')}.",
        "sblocco": "Sostituisci l'opzione nell'equazione e nel dato iniziale: la verifica è sempre più corta della soluzione.",
    },
    "fermat": {
        "seg": "Vero/Falso su massimi e minimi relativi e su Fermat, o una funzione in cui il gradiente non esiste.",
        "passi": [
            f"Fermat: estremo interno e {m('f')} differenziabile {m('⇒ ∇f = 0')}. Il contrario è falso.",
            "Relativo vuol dire su una palla attorno al punto, non su ogni palla.",
            f"Composte con una funzione crescente ({m('e^{g}')}, {m('√g')}, {m('ln g')}) hanno gli stessi punti di estremo di {m('g')}.",
            "Dove il gradiente non esiste (moduli, radici) il punto va studiato a mano: può essere un minimo.",
        ],
        "trap": f"Pensare che {m('∇f = 0')} garantisca un estremo: ci sono le selle.",
        "sblocco": f"Controesempi pronti: {m('x² − y²')} ha gradiente nullo senza estremo; {m('√(x² + y²)')} ha un minimo senza gradiente.",
    },
    "limiti": {
        "seg": f"Un limite per {m('(x, y) → (0, 0)')} o verso un altro punto, o la continuità di una funzione a tratti.",
        "passi": [
            f"Se il punto non è l'origine, trasla. Usa gli equivalenti: {m('sin u ∼ u')}, {m('e^u − 1 ∼ u')}, {m('1 − cos u ∼ u²/2')}.",
            f"Confronta il grado del numeratore con quello del denominatore, pesando le variabili se il denominatore è del tipo {m('x⁴ + y²')}.",
            f"Numeratore di grado più alto: il limite è 0, con una stima come {m('|x| ≤ √(x² + y²)')} o in polari con una stima che non dipende da {m('θ')}.",
            f"Grado uguale o più basso: cerca due rette, o parabole {m('y = kx²')}, che diano valori diversi.",
        ],
        "trap": "Dire che il limite esiste perché vale lo stesso lungo tutte le rette.",
        "sblocco": f"Prova {m('y = 0')}, {m('y = x')} e {m('y = x²')}: se due danno valori diversi, il limite non esiste.",
    },
    "numeriche": {
        "seg": f"Una serie {m('∑ aₙ')}: converge, diverge, converge assolutamente? Anche con un parametro, o una geometrica di funzioni.",
        "passi": [
            f"Condizione necessaria: se {m('aₙ')} non tende a 0, la serie non converge.",
            f"Termini positivi: confronto asintotico con {m('1/nᵖ')}; rapporto o radice con fattoriali ed esponenziali; con i logaritmi, il confronto con un integrale.",
            f"Segni alterni: prima la serie dei moduli (convergenza assoluta), poi Leibniz ({m('|aₙ|')} decrescente a 0).",
            f"Geometrica {m('∑ qⁿ')}: converge se e solo se {m('|q| < 1')}.",
        ],
        "trap": "Usare la condizione necessaria al contrario, o applicare Leibniz senza controllare che il termine decresca.",
        "sblocco": f"Riscrivi il termine come {m('c / nᵖ')} per n grande: quasi sempre decide {m('p')}.",
    },
    "dubbi": {
        "seg": "Hessiana con determinante nullo, funzioni con un valore assoluto, o massimo e minimo su un triangolo, un rettangolo o un disco.",
        "passi": [
            f"Determinante nullo: studia il segno di {m('f(P + h) − f(P)')} lungo rette e curve. Un cambio di segno è una sella.",
            f"Valori assoluti: se {m('f ≥ 0')} e si annulla in un punto, lì c'è un minimo; altrimenti spezza nelle regioni dove il modulo ha segno fisso.",
            "Estremi assoluti su un compatto: punti critici interni, poi ogni lato parametrizzato, poi i vertici. Confronta i valori.",
            f"Sul disco parametrizza il bordo con {m('(R cos t, R sin t)')}.",
        ],
        "trap": "Dimenticare i vertici o i punti critici sul bordo.",
        "sblocco": "Valuta f nei vertici e in un punto interno comodo: spesso basta per escludere opzioni.",
    },
    "superfici": {
        "seg": "Una porzione di sfera, cilindro, cono, paraboloide o piano, con un'area, un integrale di superficie o un flusso.",
        "passi": [
            f"Grafico {m('z = g(x, y)')}: {m('dσ = √(1 + gₓ² + g_y²) dx dy')}. Sfera e cilindro: parametrizza con gli angoli.",
            "Integrale di superficie: la funzione valutata sulla parametrizzazione per dσ, poi un integrale doppio sui parametri.",
            f"Flusso attraverso una superficie chiusa: teorema della divergenza, {m('∭ div F')}. Se non è chiusa, chiudila con un coperchio e sottrai.",
            "Flusso di un rotore attraverso una superficie con bordo: Stokes, cioè la circuitazione sul bordo.",
        ],
        "trap": "Sbagliare l'orientazione della normale, o dimenticare di sottrarre il coperchio.",
        "sblocco": f"Sulla sfera di raggio R: {m('dσ = R² sin φ dφ dθ')} e l'area è {m('4πR²')}. Confronta l'ordine di grandezza con le opzioni.",
    },
    "composte": {
        "seg": f"{m('f(γ(t))')} o {m('f(g(x, y))')}, Schwarz, jacobiane, gradiente, divergenza e rotore.",
        "passi": [
            f"{m('d/dt f(γ(t)) = ∇f(γ(t)) · γ′(t)')}: il gradiente va valutato nel punto {m('γ(t₀)')}.",
            f"Jacobiana di una composizione: {m('J(f∘g)(P) = Jf(g(P)) · Jg(P)')}.",
            f"Schwarz: se {m('f ∈ C²')}, le derivate miste coincidono e l'Hessiana è simmetrica.",
            f"Tipi: il gradiente di uno scalare è un vettore, la divergenza di un vettore è uno scalare; {m('rot ∇f = 0')} e {m('div rot F = 0')}.",
        ],
        "trap": "Valutare la jacobiana esterna nel punto di partenza invece che nel punto immagine.",
        "sblocco": "Controlla i tipi: un'opzione che dà uno scalare dove serve un vettore è sbagliata.",
    },
    "simmetrie": {
        "seg": "Domini simmetrici con integrande dispari, baricentri di lamine, integrali su palle, cilindri e solidi tra due superfici.",
        "passi": [
            f"Dominio simmetrico rispetto all'asse y e integranda dispari in {m('x')}: l'integrale è zero.",
            "Baricentro: momento diviso area, o volume; sull'asse di simmetria la coordinata si sa già.",
            f"Integrali tripli per fili ({m('z')} tra due superfici, poi un doppio) o per strati (la sezione a {m('z')} fissato).",
            f"Coordinate sferiche: Jacobiano {m('ρ² sin φ')}; cilindriche: {m('r')}.",
        ],
        "trap": f"Usare la simmetria con un'integranda che non è dispari, come {m('|x|')} o {m('x²')}.",
        "sblocco": "Il baricentro di una figura simmetrica sta sull'asse: le opzioni fuori dall'asse sono sbagliate.",
    },
    "green": {
        "seg": "Una curva chiusa nel piano, con un lavoro (circuitazione) o un flusso uscente.",
        "passi": [
            f"Circuitazione in senso antiorario: {m('∮ P dx + Q dy = ∬ (Qₓ − P_y) dx dy')}.",
            f"Flusso uscente: {m('∮ F · n ds = ∬ (Pₓ + Q_y) dx dy')}.",
            "Verso orario: cambia segno. Il campo deve essere C¹ su tutto il dominio racchiuso.",
            "Curva non chiusa: chiudila con un segmento, applica Green e sottrai il segmento.",
        ],
        "trap": "Confondere rotore e divergenza, o applicare Green quando dentro c'è un buco, come per il vortice.",
        "sblocco": f"Se {m('Qₓ − P_y')} è costante, la circuitazione è quella costante per l'area: un calcolo di un secondo.",
    },
}

KIT = [
    ("Derivabile in un punto implica continua.", m("xy / (x² + y²)") + ", con " + m("f(0, 0) = 0") + ": ha le derivate parziali nulle nell'origine ma non è continua."),
    ("Continua implica derivabile.", m("√(x² + y²)") + ": continua, senza derivate parziali nell'origine."),
    ("Gradiente nullo implica estremo.", m("x² − y²") + " nell'origine: gradiente nullo, ed è una sella."),
    ("Hessiana nulla: non si può dire niente, quindi è una sella.", m("x⁴ + y⁴") + " ha un minimo, " + m("x⁴ − y⁴") + " una sella: entrambe con Hessiana nulla."),
    ("Irrotazionale implica conservativo.", "Il vortice " + m("(−y, x) / (x² + y²)") + ": irrotazionale fuori dall'origine, circuitazione " + m("2π") + " sulla circonferenza."),
    ("Se il termine tende a 0, la serie converge.", m("∑ 1/n") + " e " + m("∑ 1/(n ln n)") + " divergono."),
    ("Se una serie converge, converge assolutamente.", m("∑ (−1)ⁿ / n") + " converge per Leibniz, ma la serie dei moduli è l'armonica."),
    ("Una funzione continua su un insieme limitato ha massimo.", m("f = x") + " sul disco aperto: i valori riempiono " + m("(−1, 1)") + ", senza massimo."),
    ("Le soluzioni di un problema di Cauchy esistono per ogni t.", m("y′ = y²") + ", " + m("y(0) = 1") + ": la soluzione " + m("1/(1 − t)") + " esplode in " + m("t = 1") + "."),
    ("Il problema di Cauchy ha sempre una sola soluzione.", m("y′ = 2√|y|") + ", " + m("y(0) = 0") + ": vanno bene " + m("y = 0") + " e " + m("y = t²") + " per " + m("t ≥ 0") + "."),
    ("Una funzione C∞ coincide con la sua serie di Taylor.", m("e^{−1/x²}") + ", con valore 0 in 0: tutte le derivate nell'origine sono nulle, la funzione no."),
    ("Se i limiti lungo tutte le rette valgono L, il limite è L.", m("x²y / (x⁴ + y²)") + ": 0 lungo ogni retta, " + m("1/2") + " lungo " + m("y = x²") + "."),
]
