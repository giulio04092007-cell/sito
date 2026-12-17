---
title: "Statistica per il machine learning"
publish: true
description: "Le basi di statistica che tornano nei modelli di machine learning: varianza, regola 68-95-99,7, punteggio z, probabilità condizionata e MSE."
tags: [statistica-ml]
---
Qui raccolgo le idee fondamentali di statistica che tornano dentro i modelli di machine learning.

- **Varianza e deviazione standard**: la varianza è la media degli scarti al quadrato, $\sigma^2 = \frac{1}{n} \sum (x_i - \bar{x})^2$, e la deviazione standard è la sua radice, espressa nella stessa unità dei dati.
  Attenzione a una differenza pratica: NumPy (`x.std()`) divide per **n**, mentre Pandas (`df["c"].std()`) divide per **n − 1**, come la varianza campionaria corretta. In NumPy si può ottenere lo stesso risultato con `x.std(ddof=1)`.
- **Regola 68-95-99,7**: in una distribuzione normale il 68% dei valori sta entro 1 deviazione standard **dalla media**, il 95% entro 2 e il 99,7% entro 3. Nel machine learning serve a due cose: riconoscere un valore **anomalo** (oltre 3 deviazioni standard potrebbe essere un errore) e **inizializzare** le reti neurali, che partono da pesi casuali distribuiti «a campana».
- **Lo z**: $z = \frac{\text{valore} - \text{media}}{\text{deviazione standard}}$ indica **a quante deviazioni standard ci si trova dalla media**. È la stessa formula della normalizzazione vista con gli array.
- **Probabilità condizionata**: $P(A \mid B)$ è la probabilità di $A$ **sapendo che** è successo $B$. Ciò che sta dopo la barra decide il denominatore. Scambiare $P(A \mid B)$ con $P(B \mid A)$ è l'errore più comune. Un classificatore restituisce proprio una probabilità condizionata.
- **MSE** (errore quadratico medio): $\text{MSE} = \frac{1}{n} \sum (y_i - \hat{y}_i)^2$. Il quadrato impedisce agli errori di segno opposto di cancellarsi a vicenda e fa pesare di più quelli grossi.

In sintesi, gran parte del machine learning supervisionato si riduce a questo: trovare i parametri che rendono l'errore più piccolo possibile.

## Collegamenti
- Come si trovano quei parametri: [[discesa-del-gradiente|discesa del gradiente]].
- Precisione e richiamo come probabilità condizionate: [[metriche-dei-modelli|metriche: come si misura un modello]].
- La normalizzazione in pratica: [[numpy-array-e-vettorizzazione|numPy: array e calcoli senza cicli]].
